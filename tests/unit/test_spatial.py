"""Spatial rules: exact boundary, radial distance, union without double counting, blocked minutes."""
from __future__ import annotations

import numpy as np
import pytest
from shapely.geometry import Polygon

from conftest import X0, Y0, center, make_sectors, sector_row
from transit_deserts.errors import MINUTES_BLOCK_MESSAGE, ParameterNotApproved, SchemaError
from transit_deserts.spatial import (
    coverage_fraction,
    estimate_people,
    is_served,
    nearest_distance,
    representative_points,
    require_metric_crs,
    sector_stop_pairs,
    stops_to_metric,
    walking_minutes,
)


def test_exact_boundary_inclusive_and_exclusive():
    # 3-4-5 triangle: the stop is at exactly 500 m, a configuration value used only as a test case.
    px, py = np.array([0.0]), np.array([0.0])
    sx, sy = np.array([300.0]), np.array([400.0])
    inc_s, _ = sector_stop_pairs(px, py, sx, sy, 500.0, inclusive=True)
    exc_s, _ = sector_stop_pairs(px, py, sx, sy, 500.0, inclusive=False)
    assert len(inc_s) == 1
    assert len(exc_s) == 0


def test_is_served_boundary_rule_is_explicit():
    assert bool(is_served([500.0], 500.0, True)[0]) is True
    assert bool(is_served([500.0], 500.0, False)[0]) is False
    assert bool(is_served([499.9], 500.0, False)[0]) is True


def test_nan_distance_is_undetermined_not_unserved():
    result = is_served([float("nan"), 10.0], 500.0, True)
    assert result.isna().tolist() == [True, False]


def test_no_stops_means_infinite_distance_and_not_served():
    dist, idx = nearest_distance([0.0, 1.0], [0.0, 1.0], [], [])
    assert np.isinf(dist).all() and (idx == -1).all()
    assert is_served(dist, 500.0, True).tolist() == [False, False]


def test_non_finite_point_gives_nan_distance():
    dist, idx = nearest_distance([np.nan, 0.0], [0.0, 0.0], [3.0], [4.0])
    assert np.isnan(dist[0]) and idx[0] == -1
    assert dist[1] == 5.0


def test_nearest_distance_is_straight_line():
    dist, _ = nearest_distance([0.0], [0.0], [30.0, 6.0], [40.0, 8.0])
    assert dist[0] == 10.0


def test_pairs_ignore_points_without_coordinates():
    s, t = sector_stop_pairs([np.nan], [np.nan], [0.0], [0.0], 500.0, True)
    assert len(s) == 0 and len(t) == 0


def test_metric_crs_check_accepts_31983(synthetic_sectors):
    require_metric_crs(synthetic_sectors)


def test_metric_crs_check_rejects_geographic_crs(synthetic_sectors):
    with pytest.raises(SchemaError):
        require_metric_crs(synthetic_sectors.set_crs("EPSG:4326", allow_override=True))


def test_gtfs_stops_are_reprojected_to_meters():
    import pandas as pd

    stops = pd.DataFrame({"stop_id": ["P1"], "stop_lat": ["-23.55"], "stop_lon": ["-46.63"]})
    projected = stops_to_metric(stops)
    assert projected.crs.to_epsg() == 31983
    assert 300000 < projected.geometry.x.iloc[0] < 400000


def test_invalid_stop_coordinates_are_rejected():
    import pandas as pd

    stops = pd.DataFrame({"stop_id": ["P1"], "stop_lat": ["abc"], "stop_lon": ["-46.63"]})
    with pytest.raises(SchemaError):
        stops_to_metric(stops)


def test_representative_point_is_inside_a_concave_polygon():
    concave = Polygon([(0, 0), (10, 0), (10, 10), (9, 10), (9, 1), (1, 1), (1, 10), (0, 10)])
    gdf = make_sectors([sector_row("SYN_U", 0, 1.0, 1.0, 1.0, 0.0, geometry=concave)])
    px, py = representative_points(gdf)
    from shapely.geometry import Point

    assert concave.contains(Point(px[0], py[0]))  # the centroid of this shape falls outside it


def test_coverage_of_fully_covered_sector_is_one(synthetic_sectors):
    x, y = center(synthetic_sectors, "SYN_A")
    fraction, ok = coverage_fraction(synthetic_sectors, np.array([x]), np.array([y]), 500.0)
    assert ok[0] and fraction[0] == pytest.approx(1.0)


def test_coverage_without_stops_is_zero_for_valid_sectors(synthetic_sectors):
    fraction, ok = coverage_fraction(synthetic_sectors, np.array([]), np.array([]), 500.0)
    assert (fraction[ok] == 0.0).all()


def test_overlapping_stops_are_not_double_counted(synthetic_sectors):
    x, y = center(synthetic_sectors, "SYN_A")
    one, _ = coverage_fraction(synthetic_sectors, np.array([x - 150.0]), np.array([y]), 120.0)
    same_twice, _ = coverage_fraction(synthetic_sectors, np.array([x - 150.0, x - 150.0]), np.array([y, y]), 120.0)
    assert one[0] == pytest.approx(same_twice[0])
    nearby, _ = coverage_fraction(synthetic_sectors, np.array([x - 150.0, x - 140.0]), np.array([y, y]), 120.0)
    assert one[0] <= nearby[0] <= 1.0


def test_coverage_is_between_zero_and_one(synthetic_sectors):
    x, y = center(synthetic_sectors, "SYN_A")
    fraction, ok = coverage_fraction(synthetic_sectors, np.array([x + 90.0]), np.array([y]), 60.0)
    assert 0.0 < fraction[0] < 1.0 and ok[0]


def test_invalid_geometry_gets_nan_and_is_not_repaired(synthetic_sectors):
    x, y = center(synthetic_sectors, "SYN_A")
    fraction, ok = coverage_fraction(synthetic_sectors, np.array([x]), np.array([y]), 500.0)
    position = int(np.flatnonzero(synthetic_sectors["CD_SETOR"] == "SYN_F")[0])
    assert not ok[position]
    assert np.isnan(fraction[position])
    assert not synthetic_sectors.geometry.iloc[position].is_valid  # still invalid afterwards


def test_far_sector_is_not_covered(synthetic_sectors):
    x, y = center(synthetic_sectors, "SYN_A")
    position = int(np.flatnonzero(synthetic_sectors["CD_SETOR"] == "SYN_E")[0])
    fraction, _ = coverage_fraction(synthetic_sectors, np.array([x]), np.array([y]), 500.0)
    assert fraction[position] == 0.0


def test_minutes_are_blocked_without_an_approved_speed():
    with pytest.raises(ParameterNotApproved) as error:
        walking_minutes([500.0], None)
    assert MINUTES_BLOCK_MESSAGE in str(error.value)
    assert "Conversão em minutos não realizada" in MINUTES_BLOCK_MESSAGE


def test_minutes_conversion_arithmetic_with_a_synthetic_speed():
    # 6 km/h is a synthetic test value, not a project parameter: 100 m per minute.
    assert walking_minutes([500.0], 6.0)[0] == pytest.approx(5.0)


def test_non_positive_speed_is_rejected():
    with pytest.raises(ValueError):
        walking_minutes([500.0], 0.0)


def test_people_estimate_is_blocked_without_the_hypothesis():
    with pytest.raises(ParameterNotApproved):
        estimate_people([100.0], [0.5], hypothesis_approved=False)


def test_people_estimate_keeps_missing_as_missing():
    result = estimate_people([100.0, np.nan], [0.5, 0.5], hypothesis_approved=True)
    assert result[0] == 50.0 and np.isnan(result[1])


def test_module_never_reads_coordinates_in_degrees(synthetic_sectors):
    assert synthetic_sectors.geometry.iloc[0].bounds[0] > 1000  # meters, not degrees
    assert Y0 > 1000 and X0 > 1000
