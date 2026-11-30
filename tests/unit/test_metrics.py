"""Sector metrics on SYNTHETIC data. Parameter values here are test inputs, not project decisions."""
from __future__ import annotations

import geopandas as gpd
import numpy as np
import pandas as pd

from conftest import center
from transit_deserts.metrics import AccessParams, compute_sector_metrics, population_status, population_summary, territorial_summary


def make_stops(points: list[tuple[str, float, float]]) -> gpd.GeoDataFrame:
    return gpd.GeoDataFrame(
        {"stop_id": [p[0] for p in points]},
        geometry=gpd.points_from_xy([p[1] for p in points], [p[2] for p in points]),
        crs="EPSG:31983",
    )


def make_passes(rows: list[tuple[str, str, float, float]]) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=["trip_id", "stop_id", "run_start_s", "pass_s"])


def params(inclusive: bool = True, minimum: int = 1) -> AccessParams:
    return AccessParams(threshold_m=500.0, inclusive=inclusive, min_stop_departures=minimum,
                        window_start_s=6 * 3600, window_end_s=9 * 3600)


def scenario(synthetic_sectors):
    ax, ay = center(synthetic_sectors, "SYN_A")
    ex, ey = center(synthetic_sectors, "SYN_E")
    stops = make_stops([("P_A", ax + 300.0, ay + 400.0), ("P_E_OUT", ex + 10.0, ey)])
    passes = make_passes([
        ("t1", "P_A", 7 * 3600.0, 7 * 3600.0),
        ("t2", "P_A", 8 * 3600.0, 8 * 3600.0),
        ("t3", "P_E_OUT", 12 * 3600.0, 12 * 3600.0),  # outside the window
    ])
    return stops, passes


def row(frame, cd):
    return frame.loc[frame["CD_SETOR"] == cd].iloc[0]


def test_every_sector_stays_in_the_output(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    frame, info = compute_sector_metrics(synthetic_sectors, stops, passes, params())
    assert len(frame) == len(synthetic_sectors) == info["sectors"]


def test_population_status_never_turns_missing_into_zero(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    frame, _ = compute_sector_metrics(synthetic_sectors, stops, passes, params())
    assert row(frame, "SYN_D")["population_status"] == "missing"
    assert row(frame, "SYN_C")["population_status"] == "registered_zero"
    assert row(frame, "SYN_A")["population_status"] == "positive"
    assert np.isnan(row(frame, "SYN_D")["v0001"])


def test_boundary_rule_changes_result_a_at_exactly_the_threshold(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    inclusive, _ = compute_sector_metrics(synthetic_sectors, stops, passes, params(inclusive=True))
    exclusive, _ = compute_sector_metrics(synthetic_sectors, stops, passes, params(inclusive=False))
    assert row(inclusive, "SYN_A")["dist_nearest_eligible_stop_m"] == 500.0
    assert bool(row(inclusive, "SYN_A")["served_representative_point"]) is True
    assert bool(row(exclusive, "SYN_A")["served_representative_point"]) is False


def test_stop_without_service_in_window_does_not_serve_the_sector(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    frame, info = compute_sector_metrics(synthetic_sectors, stops, passes, params())
    assert bool(row(frame, "SYN_E")["served_representative_point"]) is False
    assert info["eligible_stops"] == 1 and info["stops_total"] == 2


def test_minimum_departures_threshold_is_applied(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    frame, info = compute_sector_metrics(synthetic_sectors, stops, passes, params(minimum=3))
    assert info["eligible_stops"] == 0
    assert bool(row(frame, "SYN_A")["served_representative_point"]) is False


def test_departures_are_counted_once_per_run(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    frame, _ = compute_sector_metrics(synthetic_sectors, stops, passes, params())
    assert row(frame, "SYN_A")["departures_unique_radius"] == 2
    assert row(frame, "SYN_A")["n_eligible_stops_radius"] == 1
    assert row(frame, "SYN_B")["departures_unique_radius"] == 0


def test_invalid_geometry_is_flagged_for_coverage_not_repaired(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    frame, info = compute_sector_metrics(synthetic_sectors, stops, passes, params())
    assert bool(row(frame, "SYN_F")["geometry_valid_for_coverage"]) is False
    assert np.isnan(row(frame, "SYN_F")["coverage_fraction"])
    assert info["sectors_geometry_not_usable_for_coverage"] == 1


def test_no_score_column_and_no_minutes_column(synthetic_sectors):
    stops, passes = scenario(synthetic_sectors)
    frame, _ = compute_sector_metrics(synthetic_sectors, stops, passes, params())
    assert not [c for c in frame.columns if "score" in c.lower() or "minute" in c.lower()]


def test_population_status_function_handles_all_three_states():
    assert population_status(pd.Series([np.nan, 0.0, 3.0])).tolist() == ["missing", "registered_zero", "positive"]


def test_population_summary_counts_only_positive_sectors():
    frame = pd.DataFrame({
        "v0001": [100.0, 50.0, 0.0, np.nan, 25.0],
        "served_representative_point": pd.array([True, False, True, True, pd.NA], dtype="boolean"),
    })
    summary = population_summary(frame)
    assert summary["population_in_served_sectors"] == 100.0
    assert summary["population_in_unserved_sectors"] == 50.0
    assert summary["population_with_undetermined_service"] == 25.0
    assert summary["sectors_registered_zero"] == 1 and summary["sectors_missing_population"] == 1
    assert summary["share_population_in_served_sectors"] == 100.0 / 150.0
    assert "not people-level coverage" in summary["basis"]


def test_territorial_summary_is_area_weighted_and_excludes_unusable_geometry():
    frame = pd.DataFrame({
        "area_m2": [100.0, 300.0, 50.0],
        "coverage_fraction": [1.0, 0.0, np.nan],
        "geometry_valid_for_coverage": [True, True, False],
    })
    summary = territorial_summary(frame)
    assert summary["coverage_fraction_area_weighted"] == 0.25
    assert summary["sectors_excluded_geometry"] == 1
    assert "no population weighting" in summary["basis"]
