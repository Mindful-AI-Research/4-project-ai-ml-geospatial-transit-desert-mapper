"""Exploratory sensitivity: labelled, never selects a threshold, never produces minutes."""
from __future__ import annotations

import numpy as np
import pandas as pd

from transit_deserts.sensitivity import STATUS_LABEL, rank_overlap, served_share_by_threshold


def frame() -> pd.DataFrame:
    return pd.DataFrame({
        "v0001": [100.0, 200.0, 0.0, np.nan, 50.0],
        "dist_nearest_eligible_stop_m": [300.0, 700.0, 100.0, 100.0, np.nan],
    })


def test_every_row_is_labelled_exploratory_not_approved():
    table = served_share_by_threshold(frame(), [400.0, 800.0], inclusive=True)
    assert set(table["status"]) == {STATUS_LABEL} == {"exploratory_not_approved"}


def test_only_positive_population_sectors_are_evaluated():
    table = served_share_by_threshold(frame(), [400.0], inclusive=True)
    assert table["sectors_evaluated"].iloc[0] == 3


def test_larger_threshold_never_reduces_the_served_population():
    table = served_share_by_threshold(frame(), [400.0, 800.0], inclusive=True)
    assert table["population_in_served_sectors"].is_monotonic_increasing
    assert table["population_in_served_sectors"].tolist() == [100.0, 300.0]


def test_undetermined_sectors_are_reported_not_counted_as_unserved():
    table = served_share_by_threshold(frame(), [400.0], inclusive=True)
    assert table["sectors_undetermined"].iloc[0] == 1
    assert table["sectors_unserved"].iloc[0] == 1
    assert table["share_population_in_served_sectors"].iloc[0] == 100.0 / 300.0


def test_boundary_label_follows_the_rule_used():
    assert served_share_by_threshold(frame(), [400.0], True)["boundary"].iloc[0] == "inclusive"
    assert served_share_by_threshold(frame(), [400.0], False)["boundary"].iloc[0] == "exclusive"


def test_no_minutes_columns():
    table = served_share_by_threshold(frame(), [400.0], inclusive=True)
    assert not [c for c in table.columns if "minute" in c.lower()]


def test_rank_overlap_metrics():
    result = rank_overlap(["a", "b", "c"], ["b", "c", "d"])
    assert result["shared"] == 2 and result["jaccard"] == 0.5
    assert result["status"] == STATUS_LABEL


def test_rank_overlap_of_empty_lists_is_undefined():
    assert rank_overlap([], [])["jaccard"] is None


def test_scenario_status_is_approved_only_for_approved_thresholds():
    from transit_deserts.sensitivity import APPROVED_LABEL, scenario_status

    params = {"parameters": {
        "served_threshold_m": {"value": 400, "status": "approved", "approved_on": "2026-12-01"},
        "parallel_served_thresholds_m": {"value": [500, 800], "status": "approved", "approved_on": "2026-12-18"},
    }}
    assert scenario_status(400.0, params) == (APPROVED_LABEL, "2026-12-01")
    assert scenario_status(800, params) == (APPROVED_LABEL, "2026-12-18")
    assert scenario_status(1000, params) == (STATUS_LABEL, None)


def test_scenario_status_ignores_unapproved_parallel_thresholds():
    from transit_deserts.sensitivity import scenario_status

    params = {"parameters": {
        "parallel_served_thresholds_m": {"value": [500], "status": "pending", "approved_on": None},
    }}
    assert scenario_status(500, params) == (STATUS_LABEL, None)
