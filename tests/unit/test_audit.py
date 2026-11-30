"""Audit of zeros and geometries. Read-only: nothing is repaired, dropped or imputed."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from transit_deserts.audit import (
    ZERO_CATEGORY_RULES,
    audit_geometry,
    audit_population,
    write_json,
    zero_category,
)


def zeros_frame() -> pd.DataFrame:
    # (v0002, v0003, v0004) for sectors whose v0001 is zero; the last row is not a zero sector.
    return pd.DataFrame({
        "CD_SETOR": ["SYN_A", "SYN_B", "SYN_C", "SYN_D", "SYN_X", "SYN_P", "SYN_N"],
        "v0001": [0.0, 0.0, 0.0, 0.0, 0.0, 10.0, np.nan],
        "v0002": [0.0, 2.0, 2.0, 2.0, 2.0, 4.0, np.nan],
        "v0003": [0.0, 1.0, 2.0, 0.0, 0.0, 3.0, np.nan],
        "v0004": [0.0, 1.0, 0.0, 2.0, 0.0, 1.0, np.nan],
    })


def test_zero_categories_follow_the_documented_rules():
    result = zero_category(zeros_frame()).tolist()
    assert result == ["A", "B", "C", "D", "unclassified", "", ""]


def test_positive_and_missing_sectors_have_no_zero_category():
    result = zero_category(zeros_frame())
    assert result.iloc[5] == "" and result.iloc[6] == ""


def test_rules_are_exposed_for_documentation():
    assert set(ZERO_CATEGORY_RULES) == {"A", "B", "C", "D"}


def test_population_audit_counts_and_does_not_interpret_zeros():
    frame = zeros_frame().assign(CD_SIT="1")
    report = audit_population(frame)
    assert report["v0001_registered_zero"] == 5 and report["v0001_missing"] == 1 and report["v0001_positive"] == 1
    assert report["zero_categories"] == {"A": 1, "B": 1, "C": 1, "D": 1, "unclassified": 1}
    assert report["v0001_sum"] == 10.0  # missing is skipped, not counted as zero
    assert "not documented and is not assumed" in report["interpretation_note"]
    assert report["zero_by_CD_SIT"] == {"1": 5}


def test_geometry_audit_reports_invalid_without_repair(synthetic_sectors):
    report = audit_geometry(synthetic_sectors)
    assert report["invalid"] == 1
    assert report["invalid_cd_setor"] == ["SYN_F"]
    assert report["geometry_repaired"] is False
    assert not synthetic_sectors.geometry.iloc[-1].is_valid  # input untouched


def test_write_json_refuses_to_overwrite(tmp_path):
    target = tmp_path / "audit.json"
    write_json({"a": 1}, target)
    with pytest.raises(FileExistsError):
        write_json({"a": 2}, target)
    write_json({"a": 3}, target, overwrite=True)
    assert '"a": 3' in target.read_text(encoding="utf-8")
