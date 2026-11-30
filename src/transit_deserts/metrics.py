"""Sector-level access metrics (results A, B, supply and summaries).

No score is produced here. Missing population stays missing; zeros stay zeros.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd
import shapely

from .gtfs import passes_in_window, sector_departures, stop_departure_counts
from .spatial import (
    coverage_fraction,
    is_served,
    nearest_distance,
    representative_points,
    sector_stop_pairs,
)

DESCRIPTOR_COLUMNS = ("CD_SIT", "CD_TIPO", "SITUACAO", "NM_DIST")


@dataclass(frozen=True)
class AccessParams:
    """Approved parameters needed to compute access. There are no default values."""

    threshold_m: float
    inclusive: bool
    min_stop_departures: int
    window_start_s: float
    window_end_s: float


def population_status(v0001: pd.Series) -> np.ndarray:
    """'missing', 'registered_zero' or 'positive'. Missing is never turned into zero."""
    values = v0001.to_numpy(dtype="float64")
    return np.where(np.isnan(values), "missing", np.where(values == 0, "registered_zero", "positive"))


def compute_sector_metrics(sectors, stops, passes: pd.DataFrame, params: AccessParams) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Metrics per sector.

    ``sectors``: prepared layer in EPSG:31983. ``stops``: GeoDataFrame in EPSG:31983 with
    ``stop_id``. ``passes``: output of ``gtfs.build_passes``.
    Returns ``(frame, info)``; every sector stays in the frame.
    """
    window = passes_in_window(passes, params.window_start_s, params.window_end_s)
    counts = stop_departure_counts(window)
    eligible_ids = set(counts[counts >= params.min_stop_departures].index)
    eligible = stops[stops["stop_id"].isin(eligible_ids)].reset_index(drop=True)
    stop_x = eligible.geometry.x.to_numpy(dtype="float64")
    stop_y = eligible.geometry.y.to_numpy(dtype="float64")

    px, py = representative_points(sectors)
    distance, _ = nearest_distance(px, py, stop_x, stop_y)
    served = is_served(distance, params.threshold_m, params.inclusive)

    ids = sectors["CD_SETOR"].astype(str).to_numpy()
    sector_pos, stop_pos = sector_stop_pairs(px, py, stop_x, stop_y, params.threshold_m, params.inclusive)
    pairs = pd.DataFrame({
        "sector_id": ids[sector_pos],
        "stop_id": eligible["stop_id"].to_numpy()[stop_pos],
    })
    n_stops = pairs.groupby("sector_id").size().reindex(ids).fillna(0).astype(int).to_numpy()
    departures = sector_departures(window, pairs).reindex(ids).fillna(0).astype(int).to_numpy()

    fraction, geometry_ok = coverage_fraction(sectors, stop_x, stop_y, params.threshold_m)

    out = pd.DataFrame({"CD_SETOR": ids, "v0001": sectors["v0001"].to_numpy(dtype="float64")})
    out["population_status"] = population_status(sectors["v0001"])
    for col in DESCRIPTOR_COLUMNS:
        if col in sectors.columns:
            out[col] = sectors[col].to_numpy()
    out["area_m2"] = shapely.area(sectors.geometry.to_numpy())
    out["representative_point_ok"] = np.isfinite(px) & np.isfinite(py)
    out["dist_nearest_eligible_stop_m"] = distance
    out["served_representative_point"] = served.array
    out["n_eligible_stops_radius"] = n_stops
    out["departures_unique_radius"] = departures
    out["coverage_fraction"] = fraction
    out["geometry_valid_for_coverage"] = geometry_ok

    info = {
        "eligible_stops": int(len(eligible)),
        "stops_total": int(len(stops)),
        "stops_with_service_in_window": int(len(counts)),
        "window_passes": int(len(window)),
        "sectors": int(len(out)),
        "sectors_representative_point_failed": int((~out["representative_point_ok"]).sum()),
        "sectors_geometry_not_usable_for_coverage": int((~out["geometry_valid_for_coverage"]).sum()),
    }
    return out, info


def population_summary(frame: pd.DataFrame) -> dict[str, Any]:
    """Population summary based on binary service of the representative point (result A).

    It counts the registered population (v0001 > 0) of served and unserved sectors. It is not
    a count of people who are within walking distance of a stop.
    """
    v = frame["v0001"]
    positive = v > 0
    served = frame["served_representative_point"]
    is_true = served.fillna(False).astype(bool)
    is_false = (~served.fillna(True).astype(bool))
    undetermined = served.isna()
    in_served = float(v[positive & is_true].sum())
    in_unserved = float(v[positive & is_false].sum())
    determined = in_served + in_unserved
    return {
        "basis": "binary service of the representative point (result A); not people-level coverage",
        "sectors": int(len(frame)),
        "sectors_missing_population": int(v.isna().sum()),
        "sectors_registered_zero": int((v == 0).sum()),
        "sectors_positive_population": int(positive.sum()),
        "population_registered_total": float(v.sum(skipna=True)),
        "population_in_served_sectors": in_served,
        "population_in_unserved_sectors": in_unserved,
        "population_with_undetermined_service": float(v[positive & undetermined].sum()),
        "share_population_in_served_sectors": (in_served / determined) if determined > 0 else None,
    }


def territorial_summary(frame: pd.DataFrame) -> dict[str, Any]:
    """Area-weighted territorial coverage (result B). Not population-weighted."""
    usable = frame[frame["geometry_valid_for_coverage"] & frame["coverage_fraction"].notna()]
    total_area = float(usable["area_m2"].sum())
    covered = float((usable["area_m2"] * usable["coverage_fraction"]).sum())
    return {
        "basis": "union of influence areas (result B); area-weighted, no population weighting; "
                 "does not represent population inequality",
        "sectors_used": int(len(usable)),
        "sectors_excluded_geometry": int((~frame["geometry_valid_for_coverage"]).sum()),
        "area_total_m2": total_area,
        "area_covered_m2": covered,
        "coverage_fraction_area_weighted": (covered / total_area) if total_area > 0 else None,
    }
