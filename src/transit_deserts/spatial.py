"""Spatial operations in EPSG:31983 (SIRGAS 2000 / UTM zone 23S, meters).

Four different results are kept apart on purpose:
- A: binary service of the representative point (``is_served``).
- B: territorial coverage by the union of influence areas (``coverage_fraction``).
- Population summary: see ``metrics.population_summary`` (uses A, not B).
- People estimate by area fraction: ``estimate_people`` (blocked without the approved
  uniform-distribution hypothesis).
Radial distance is a straight line, not a walking route.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import shapely

from .errors import MINUTES_BLOCK_MESSAGE, ParameterNotApproved, SchemaError

TARGET_CRS = "EPSG:31983"
BUFFER_QUAD_SEGS = 16  # circle approximation; area error is below 0.2 percent


def require_metric_crs(gdf, expected_epsg: int = 31983) -> None:
    """Raise ``SchemaError`` unless the CRS is the expected projected CRS in meters."""
    if gdf.crs is None:
        raise SchemaError("The layer has no CRS")
    if gdf.crs.to_epsg() != expected_epsg:
        raise SchemaError(f"Expected EPSG:{expected_epsg}, found {gdf.crs}")
    unit = gdf.crs.axis_info[0].unit_name if gdf.crs.axis_info else ""
    if unit.lower() not in ("metre", "meter"):
        raise SchemaError(f"Expected linear unit metre, found {unit!r}")


def stops_to_metric(stops: pd.DataFrame, lat_col: str = "stop_lat", lon_col: str = "stop_lon"):
    """GTFS stops (WGS84 columns) to a GeoDataFrame in EPSG:31983."""
    import geopandas as gpd

    lat = pd.to_numeric(stops[lat_col], errors="coerce")
    lon = pd.to_numeric(stops[lon_col], errors="coerce")
    bad = lat.isna() | lon.isna() | ~lat.between(-90, 90) | ~lon.between(-180, 180)
    if bad.any():
        raise SchemaError(f"{int(bad.sum())} stops have missing or invalid coordinates")
    frame = stops[["stop_id"]].astype(str).reset_index(drop=True)
    points = gpd.points_from_xy(lon.to_numpy(), lat.to_numpy())
    return gpd.GeoDataFrame(frame, geometry=points, crs="EPSG:4326").to_crs(TARGET_CRS)


def representative_points(sectors) -> tuple[np.ndarray, np.ndarray]:
    """Interior point of each polygon (not the centroid). NaN where it cannot be computed.

    Geometries are never repaired. Invalid geometries are reported by the audit.
    """
    geoms = sectors.geometry.reset_index(drop=True)
    xs = np.full(len(geoms), np.nan)
    ys = np.full(len(geoms), np.nan)
    try:
        pts = geoms.representative_point()
        xs, ys = pts.x.to_numpy(dtype="float64"), pts.y.to_numpy(dtype="float64")
    except Exception:  # fall back row by row so one bad geometry does not hide the others
        for i, geom in enumerate(geoms):
            try:
                point = geom.representative_point()
                xs[i], ys[i] = point.x, point.y
            except Exception:
                continue
    return xs, ys


def nearest_distance(px, py, stop_x, stop_y) -> tuple[np.ndarray, np.ndarray]:
    """Straight-line distance (m) to the nearest stop and its index.

    No stops at all: distance is +inf and index -1 (the sector has no service anywhere).
    Points with non-finite coordinates: NaN and -1.
    """
    from scipy.spatial import cKDTree

    px = np.asarray(px, dtype="float64")
    py = np.asarray(py, dtype="float64")
    n = len(px)
    if len(stop_x) == 0:
        return np.full(n, np.inf), np.full(n, -1, dtype=np.int64)
    tree = cKDTree(np.column_stack([np.asarray(stop_x, float), np.asarray(stop_y, float)]))
    valid = np.isfinite(px) & np.isfinite(py)
    dist = np.full(n, np.nan)
    index = np.full(n, -1, dtype=np.int64)
    if valid.any():
        d, i = tree.query(np.column_stack([px[valid], py[valid]]), k=1)
        dist[valid] = d
        index[valid] = i
    return dist, index


def sector_stop_pairs(px, py, stop_x, stop_y, radius_m: float, inclusive: bool) -> tuple[np.ndarray, np.ndarray]:
    """Pairs (sector_position, stop_position) with distance within ``radius_m``.

    The boundary rule is applied on exact distances: ``<=`` when ``inclusive`` else ``<``.
    """
    from scipy.spatial import cKDTree

    px = np.asarray(px, dtype="float64")
    py = np.asarray(py, dtype="float64")
    stop_x = np.asarray(stop_x, dtype="float64")
    stop_y = np.asarray(stop_y, dtype="float64")
    empty = (np.array([], dtype=np.int64), np.array([], dtype=np.int64))
    if len(stop_x) == 0 or len(px) == 0:
        return empty
    valid_positions = np.flatnonzero(np.isfinite(px) & np.isfinite(py))
    if len(valid_positions) == 0:
        return empty
    tree = cKDTree(np.column_stack([stop_x, stop_y]))
    points = np.column_stack([px[valid_positions], py[valid_positions]])
    neighbours = tree.query_ball_point(points, r=radius_m * (1 + 1e-9) + 1e-9)
    counts = np.fromiter((len(item) for item in neighbours), dtype=np.int64, count=len(neighbours))
    if counts.sum() == 0:
        return empty
    sector_pos = np.repeat(valid_positions, counts)
    stop_pos = np.concatenate([np.asarray(item, dtype=np.int64) for item in neighbours])
    distance = np.hypot(px[sector_pos] - stop_x[stop_pos], py[sector_pos] - stop_y[stop_pos])
    keep = distance <= radius_m if inclusive else distance < radius_m
    return sector_pos[keep], stop_pos[keep]


def is_served(distance_m, threshold_m: float, inclusive: bool) -> pd.Series:
    """Result A: binary service of the representative point. NaN distance gives <NA>."""
    d = pd.Series(np.asarray(distance_m, dtype="float64"))
    result = (d <= threshold_m) if inclusive else (d < threshold_m)
    result = result.astype("boolean")
    result[d.isna()] = pd.NA
    return result


def coverage_fraction(sectors, stop_x, stop_y, radius_m: float) -> tuple[np.ndarray, np.ndarray]:
    """Result B: fraction of each sector's area inside the union of the stops' discs.

    The union removes double counting where discs overlap. Invalid, empty or zero-area
    geometries are not repaired: they get NaN and ``ok`` False.
    Returns ``(fraction, ok)``.
    """
    geoms = sectors.geometry.to_numpy()
    n = len(geoms)
    fraction = np.full(n, np.nan)
    area = shapely.area(geoms)
    ok = shapely.is_valid(geoms) & ~shapely.is_empty(geoms) & (area > 0)
    if len(stop_x) == 0:
        fraction[ok] = 0.0
        return fraction, ok
    centres = shapely.points(np.asarray(stop_x, float), np.asarray(stop_y, float))
    union = shapely.union_all(shapely.buffer(centres, radius_m, quad_segs=BUFFER_QUAD_SEGS))
    components = shapely.get_parts(union)
    fraction[ok] = 0.0
    if len(components) == 0:
        return fraction, ok
    tree = shapely.STRtree(components)
    positions = np.flatnonzero(ok)
    sector_idx, comp_idx = tree.query(geoms[positions], predicate="intersects")
    if len(sector_idx):
        order = np.argsort(sector_idx, kind="stable")
        sector_idx, comp_idx = sector_idx[order], comp_idx[order]
        cut = np.flatnonzero(np.diff(sector_idx)) + 1
        for group_s, group_c in zip(np.split(sector_idx, cut), np.split(comp_idx, cut)):
            pos = positions[group_s[0]]
            local_union = shapely.union_all(components[group_c])
            overlap = shapely.area(shapely.intersection(geoms[pos], local_union))
            fraction[pos] = min(1.0, max(0.0, float(overlap) / float(area[pos])))
    return fraction, ok


def walking_minutes(distance_m, speed_kmh: float | None):
    """Theoretical conversion of a radial distance into minutes.

    Blocked unless an approved walking speed is passed. The result is not a route time.
    """
    if speed_kmh is None:
        raise ParameterNotApproved("walking_speed_kmh", MINUTES_BLOCK_MESSAGE)
    if speed_kmh <= 0:
        raise ValueError("speed_kmh must be positive")
    return np.asarray(distance_m, dtype="float64") / (speed_kmh * 1000.0 / 60.0)


def estimate_people(population, fraction, hypothesis_approved: bool):
    """People living in the covered part of each sector, assuming uniform distribution.

    Blocked unless the uniform-distribution hypothesis is approved. Missing population or
    fraction stays NaN. The result is an aggregate estimate, never an exact count.
    """
    if not hypothesis_approved:
        raise ParameterNotApproved(
            "uniform_distribution_hypothesis",
            "Estimates of people by area fraction depend on this hypothesis.",
        )
    return np.asarray(population, dtype="float64") * np.asarray(fraction, dtype="float64")
