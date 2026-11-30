"""Audit of population fields and geometries. Read-only: nothing is repaired or dropped.

Zero categories (documented in docs/data-validation.md, section 1.5) classify sectors with
``v0001`` = 0 ("população registrada igual a zero") using the household fields:
A: v0002 = 0; B: v0002 > 0, v0003 > 0, v0004 > 0; C: v0002 > 0, v0003 > 0, v0004 = 0;
D: v0002 > 0, v0003 = 0, v0004 > 0. Letters A to D here are unrelated to results A and B.
The sources do not say whether a zero means no residents, not collected or suppressed.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import shapely
from shapely.validation import explain_validity

from .validation import household_consistency

ZERO_CATEGORY_RULES = {
    "A": "v0002 == 0",
    "B": "v0002 > 0, v0003 > 0, v0004 > 0",
    "C": "v0002 > 0, v0003 > 0, v0004 == 0",
    "D": "v0002 > 0, v0003 == 0, v0004 > 0",
}


def zero_category(frame: pd.DataFrame) -> pd.Series:
    """Category A-D for sectors with v0001 == 0; 'unclassified' for other zeros; '' otherwise."""
    zero = (frame["v0001"] == 0).to_numpy()
    v2, v3, v4 = (frame[c].to_numpy(dtype="float64") for c in ("v0002", "v0003", "v0004"))
    conditions = [
        zero & (v2 == 0),
        zero & (v2 > 0) & (v3 > 0) & (v4 > 0),
        zero & (v2 > 0) & (v3 > 0) & (v4 == 0),
        zero & (v2 > 0) & (v3 == 0) & (v4 > 0),
    ]
    category = np.select(conditions, ["A", "B", "C", "D"], default="")
    category = np.where(zero & (category == ""), "unclassified", category)
    return pd.Series(category, index=frame.index, name="zero_category")


def audit_population(frame: pd.DataFrame) -> dict[str, Any]:
    v = frame["v0001"]
    categories = zero_category(frame)
    zeros = categories[categories != ""]
    report: dict[str, Any] = {
        "sectors": int(len(frame)),
        "cd_setor_unique": bool(frame["CD_SETOR"].is_unique),
        "v0001_sum": float(v.sum(skipna=True)),
        "v0001_missing": int(v.isna().sum()),
        "v0001_registered_zero": int((v == 0).sum()),
        "v0001_positive": int((v > 0).sum()),
        "zero_categories": {k: int((zeros == k).sum()) for k in ("A", "B", "C", "D", "unclassified")},
        "zero_category_rules": ZERO_CATEGORY_RULES,
        "household_consistency_violations": household_consistency(frame),
        "interpretation_note": (
            "A registered zero is preserved without imputation. Whether it means no residents, "
            "not collected or suppressed is not documented and is not assumed."
        ),
    }
    zero_rows = frame[v == 0]
    for column in ("CD_SIT", "CD_TIPO"):
        if column in frame.columns:
            report[f"zero_by_{column}"] = {str(k): int(n) for k, n in zero_rows[column].value_counts().items()}
    return report


def audit_geometry(gdf) -> dict[str, Any]:
    """Validity and emptiness of the source geometries. No repair is attempted."""
    geoms = gdf.geometry.to_numpy()
    empty = shapely.is_empty(geoms) | shapely.is_missing(geoms)
    valid = shapely.is_valid(geoms)
    invalid_positions = np.flatnonzero(~valid & ~empty)
    reasons: dict[str, int] = {}
    invalid_ids = []
    for pos in invalid_positions:
        reason = explain_validity(geoms[pos]).split("[")[0].strip()
        reasons[reason] = reasons.get(reason, 0) + 1
        invalid_ids.append(str(gdf["CD_SETOR"].iloc[pos]))
    return {
        "sectors": int(len(geoms)),
        "empty_or_missing": int(empty.sum()),
        "invalid": int(len(invalid_positions)),
        "invalid_reasons": reasons,
        "invalid_cd_setor": invalid_ids,
        "geometry_repaired": False,
    }


def write_json(data: dict[str, Any], path: str | Path, overwrite: bool = False) -> Path:
    path = Path(path)
    if path.exists() and not overwrite:
        raise FileExistsError(f"Refusing to overwrite {path}; use --overwrite")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    return path
