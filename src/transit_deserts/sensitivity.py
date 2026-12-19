"""Sensitivity to the served threshold. A scenario is labelled approved only when its threshold is
approved in ``config/parameters.yaml``; every other threshold stays exploratory and not approved.

Nothing here selects a threshold. Candidate thresholds come from
``config/scenarios_exploratory.yaml``. Minutes are never computed here.
"""
from __future__ import annotations

from typing import Any

import pandas as pd

from .spatial import is_served

STATUS_LABEL = "exploratory_not_approved"
APPROVED_LABEL = "approved"


def scenario_status(threshold_m: float, params: dict[str, Any]) -> tuple[str, str | None]:
    """Return (status, approved_on) of a scenario threshold.

    A threshold is ``approved`` only when it equals the approved ``served_threshold_m`` or is in
    the approved ``parallel_served_thresholds_m``. Any other value stays exploratory.
    """
    entries = params.get("parameters", {})
    for name in ("served_threshold_m", "parallel_served_thresholds_m"):
        entry = entries.get(name)
        if not entry or entry.get("status") != "approved" or entry.get("value") is None or not entry.get("approved_on"):
            continue
        value = entry["value"]
        values = value if isinstance(value, list) else [value]
        if float(threshold_m) in [float(v) for v in values]:
            return APPROVED_LABEL, str(entry["approved_on"])
    return STATUS_LABEL, None


def served_share_by_threshold(
    frame: pd.DataFrame,
    thresholds_m: list[float],
    inclusive: bool,
    distance_column: str = "dist_nearest_eligible_stop_m",
) -> pd.DataFrame:
    """Binary service (result A) of sectors with v0001 > 0 under candidate thresholds."""
    eligible = frame[frame["v0001"] > 0]
    rows: list[dict[str, Any]] = []
    for threshold in thresholds_m:
        served = is_served(eligible[distance_column].to_numpy(), threshold, inclusive)
        flag = pd.Series(served.array, index=eligible.index)
        yes = flag.fillna(False).astype(bool)
        no = ~flag.fillna(True).astype(bool)
        unknown = flag.isna()
        pop_yes = float(eligible.loc[yes, "v0001"].sum())
        pop_no = float(eligible.loc[no, "v0001"].sum())
        decided = pop_yes + pop_no
        rows.append({
            "status": STATUS_LABEL,
            "threshold_m": float(threshold),
            "boundary": "inclusive" if inclusive else "exclusive",
            "sectors_evaluated": int(len(eligible)),
            "sectors_served": int(yes.sum()),
            "sectors_unserved": int(no.sum()),
            "sectors_undetermined": int(unknown.sum()),
            "population_in_served_sectors": pop_yes,
            "population_in_unserved_sectors": pop_no,
            "share_population_in_served_sectors": (pop_yes / decided) if decided > 0 else None,
        })
    return pd.DataFrame(rows)


def rank_overlap(top_a: list[str], top_b: list[str]) -> dict[str, Any]:
    """Overlap of two top lists (sector ids): shared count and Jaccard index."""
    a, b = set(map(str, top_a)), set(map(str, top_b))
    union = a | b
    return {
        "status": STATUS_LABEL,
        "size_a": len(a),
        "size_b": len(b),
        "shared": len(a & b),
        "jaccard": (len(a & b) / len(union)) if union else None,
    }
