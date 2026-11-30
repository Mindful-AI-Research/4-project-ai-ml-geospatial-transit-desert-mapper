"""Two separate rankings. Eligibility v0001 > 0; no combined score; independent blocking."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from transit_deserts.errors import ParameterNotApproved
from transit_deserts.rankings import (
    FORBIDDEN_COLUMNS,
    build_rankings,
    eligible_for_rankings,
    rank_accessibility,
    rank_people_affected,
    top_with_boundary_ties,
)

TIE_A = [{"column": "v0001", "ascending": False}, {"column": "CD_SETOR", "ascending": True}]
TIE_P = [{"column": "dist_nearest_eligible_stop_m", "ascending": False}, {"column": "CD_SETOR", "ascending": True}]


def frame() -> pd.DataFrame:
    return pd.DataFrame({
        "CD_SETOR": ["SYN_1", "SYN_2", "SYN_3", "SYN_4", "SYN_5", "SYN_6"],
        "v0001": [100.0, 200.0, 0.0, np.nan, 300.0, 50.0],
        "dist_nearest_eligible_stop_m": [900.0, 900.0, 5000.0, 4000.0, 100.0, np.inf],
        "coverage_fraction": [0.25, 0.0, 0.0, 0.0, 1.0, 0.5],
    })


def approved(value):
    return {"value": value, "status": "approved", "approved_on": "2000-01-01"}


def pending():
    return {"value": None, "status": "pending", "approved_on": None}


def test_eligibility_excludes_zero_and_missing_and_has_no_other_cutoff():
    eligible = eligible_for_rankings(frame())
    assert set(eligible["CD_SETOR"]) == {"SYN_1", "SYN_2", "SYN_5", "SYN_6"}
    assert (eligible["v0001"] > 0).all()
    assert 50.0 in eligible["v0001"].tolist()  # small positive populations are kept


def test_accessibility_orders_by_largest_distance_then_tie_breakers():
    ranked, notes = rank_accessibility(frame(), TIE_A)
    assert ranked["CD_SETOR"].tolist() == ["SYN_6", "SYN_2", "SYN_1", "SYN_5"]
    assert ranked["rank"].tolist() == [1, 2, 3, 4]
    assert notes["eligible_sectors"] == 4 and notes["deterministic_order"] is True


def test_tied_rows_are_flagged():
    ranked, _ = rank_accessibility(frame(), TIE_A)
    tied = ranked.set_index("CD_SETOR")["tied_on_primary_value"]
    assert bool(tied["SYN_1"]) and bool(tied["SYN_2"])
    assert not bool(tied["SYN_5"])


def test_rankings_are_deterministic_under_row_shuffling():
    original, _ = rank_accessibility(frame(), TIE_A)
    shuffled, _ = rank_accessibility(frame().sample(frac=1.0, random_state=3), TIE_A)
    assert original["CD_SETOR"].tolist() == shuffled["CD_SETOR"].tolist()


def test_tie_breakers_are_required():
    with pytest.raises(ParameterNotApproved):
        rank_accessibility(frame(), [])


def test_unknown_tie_breaker_column_is_rejected():
    with pytest.raises(ValueError):
        rank_accessibility(frame(), [{"column": "does_not_exist", "ascending": True}])


def test_people_ranking_needs_the_hypothesis():
    with pytest.raises(ParameterNotApproved):
        rank_people_affected(frame(), TIE_P, hypothesis_approved=False)


def test_people_ranking_estimates_uncovered_part_under_the_hypothesis():
    ranked, notes = rank_people_affected(frame(), TIE_P, hypothesis_approved=True)
    values = ranked.set_index("CD_SETOR")["estimated_people_unserved"]
    assert values["SYN_1"] == 75.0 and values["SYN_2"] == 200.0 and values["SYN_5"] == 0.0
    assert ranked["CD_SETOR"].iloc[0] == "SYN_2"
    assert "never an exact count" in notes["note"]


def test_no_ranking_contains_a_combined_score_column():
    for ranked in (rank_accessibility(frame(), TIE_A)[0], rank_people_affected(frame(), TIE_P, True)[0]):
        assert not set(FORBIDDEN_COLUMNS) & set(ranked.columns)
        assert not [c for c in ranked.columns if "score" in c.lower()]


def full_params(hypothesis):
    return {"parameters": {
        "ranking_distance_basis": approved("radial"),
        "ranking_tie_breakers": approved({"accessibility": TIE_A, "people_affected": TIE_P}),
        "uniform_distribution_hypothesis": hypothesis,
    }}


def test_people_ranking_blocks_alone_when_only_the_hypothesis_is_pending():
    outcomes = build_rankings(frame(), full_params(pending()))
    assert outcomes["accessibility"].status == "computed"
    assert outcomes["people_affected"].status == "blocked"
    assert "uniform_distribution_hypothesis" in outcomes["people_affected"].message


def test_both_rankings_compute_when_everything_is_approved():
    outcomes = build_rankings(frame(), full_params(approved(True)))
    assert {o.status for o in outcomes.values()} == {"computed"}


def test_everything_pending_blocks_both_without_crashing():
    outcomes = build_rankings(frame(), {"parameters": {
        "ranking_distance_basis": pending(), "ranking_tie_breakers": pending(),
        "uniform_distribution_hypothesis": pending(),
    }})
    assert {o.status for o in outcomes.values()} == {"blocked"}
    assert all(o.frame is None for o in outcomes.values())


def test_top_n_keeps_rows_tied_with_the_boundary_row():
    ranked, _ = rank_accessibility(frame(), TIE_A)
    top = top_with_boundary_ties(ranked, n=2)  # rank 2 is tied with rank 3, so both stay
    assert top["CD_SETOR"].tolist() == ["SYN_6", "SYN_2", "SYN_1"]
    assert len(top_with_boundary_ties(ranked, n=10)) == len(ranked)
