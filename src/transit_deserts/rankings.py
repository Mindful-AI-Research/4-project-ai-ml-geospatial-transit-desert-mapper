"""Two separate rankings. There is no combined score and no weights.

Approved: eligibility is ``v0001 > 0`` with no additional cutoff. Sectors with registered
zero or missing population stay out of the rankings (and stay in audit and territorial
analysis).
Pending (parameters): distance basis, tie-breakers and, for the people ranking, the
uniform-distribution hypothesis. A missing approval blocks only the affected ranking.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd

from .config import require_parameter
from .errors import ParameterNotApproved
from .spatial import estimate_people

FORBIDDEN_COLUMNS = ("score", "combined_score", "priority_score", "weighted_score", "index_value")
DISTANCE_COLUMN = "dist_nearest_eligible_stop_m"


@dataclass
class RankingOutcome:
    name: str
    status: str  # "computed" or "blocked"
    frame: pd.DataFrame | None = None
    message: str = ""
    notes: dict[str, Any] = field(default_factory=dict)


def eligible_for_rankings(frame: pd.DataFrame) -> pd.DataFrame:
    """Approved eligibility: ``v0001`` > 0, no additional cutoff. NaN and 0 are excluded."""
    return frame[frame["v0001"] > 0].copy()


def _validated_tie_breakers(frame: pd.DataFrame, tie_breakers: list[dict[str, Any]]) -> tuple[list[str], list[bool]]:
    if not tie_breakers:
        raise ParameterNotApproved("ranking_tie_breakers", "At least one tie-breaker is required.")
    columns, ascending = [], []
    for item in tie_breakers:
        column = item["column"]
        if column not in frame.columns:
            raise ValueError(f"Tie-breaker column not found: {column}")
        columns.append(column)
        ascending.append(bool(item["ascending"]))
    return columns, ascending


def _sorted_ranking(frame: pd.DataFrame, primary: str, primary_ascending: bool, tie_breakers) -> tuple[pd.DataFrame, dict[str, Any]]:
    columns, ascending = _validated_tie_breakers(frame, tie_breakers)
    usable = frame.dropna(subset=[primary])
    ordered = usable.sort_values(
        [primary] + columns, ascending=[primary_ascending] + ascending,
        kind="mergesort", na_position="last",
    ).reset_index(drop=True)
    ordered.insert(0, "rank", np.arange(1, len(ordered) + 1))
    changed = ordered[primary].ne(ordered[primary].shift())
    ordered["tie_group"] = changed.cumsum().astype(int)
    group_size = ordered.groupby("tie_group")["tie_group"].transform("size")
    ordered["tied_on_primary_value"] = group_size > 1
    notes = {
        "rows_ranked": int(len(ordered)),
        "rows_without_primary_value_excluded": int(len(frame) - len(usable)),
        "tie_breakers": [{"column": c, "ascending": a} for c, a in zip(columns, ascending)],
        "deterministic_order": "CD_SETOR" in columns,
    }
    return ordered, notes


def rank_accessibility(frame: pd.DataFrame, tie_breakers: list[dict[str, Any]]) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Worst accessibility first: largest radial distance to the nearest eligible stop."""
    eligible = eligible_for_rankings(frame)
    ranked, notes = _sorted_ranking(eligible, DISTANCE_COLUMN, False, tie_breakers)
    notes["eligibility"] = "v0001 > 0, no additional cutoff"
    notes["eligible_sectors"] = int(len(eligible))
    return ranked, notes


def rank_people_affected(frame: pd.DataFrame, tie_breakers: list[dict[str, Any]], hypothesis_approved: bool) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Most estimated people in the uncovered part of the sector (needs the hypothesis)."""
    eligible = eligible_for_rankings(frame)
    eligible = eligible[eligible["coverage_fraction"].notna()].copy()
    eligible["estimated_people_unserved"] = estimate_people(
        eligible["v0001"], 1.0 - eligible["coverage_fraction"], hypothesis_approved
    )
    ranked, notes = _sorted_ranking(eligible, "estimated_people_unserved", False, tie_breakers)
    notes["eligibility"] = "v0001 > 0, no additional cutoff; coverage fraction available"
    notes["hypothesis"] = "uniform distribution of people inside each sector (approved)"
    notes["note"] = "aggregate estimate, never an exact count"
    return ranked, notes


def build_rankings(frame: pd.DataFrame, params: dict[str, Any]) -> dict[str, RankingOutcome]:
    """Both rankings. Each one is blocked independently when its parameters are pending."""
    outcomes: dict[str, RankingOutcome] = {}
    try:
        require_parameter(params, "ranking_distance_basis")
        tie = require_parameter(params, "ranking_tie_breakers")
        ranked, notes = rank_accessibility(frame, tie["accessibility"])
        outcomes["accessibility"] = RankingOutcome("accessibility", "computed", ranked, notes=notes)
    except ParameterNotApproved as error:
        outcomes["accessibility"] = RankingOutcome("accessibility", "blocked", message=str(error))
    try:
        hypothesis = require_parameter(params, "uniform_distribution_hypothesis")
        tie = require_parameter(params, "ranking_tie_breakers")
        ranked, notes = rank_people_affected(frame, tie["people_affected"], hypothesis)
        outcomes["people_affected"] = RankingOutcome("people_affected", "computed", ranked, notes=notes)
    except ParameterNotApproved as error:
        outcomes["people_affected"] = RankingOutcome("people_affected", "blocked", message=str(error))
    return outcomes


def top_with_boundary_ties(ranked: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """First ``n`` rows plus any rows tied with the n-th row on the primary value."""
    if len(ranked) <= n:
        return ranked
    last_group = ranked["tie_group"].iloc[n - 1]
    return ranked[ranked["tie_group"] <= last_group]
