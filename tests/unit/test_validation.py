"""Schemas, identifiers, CRS, units and the difference between missing and zero."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from conftest import X0, Y0, make_sectors, sector_row
from transit_deserts.errors import SchemaError
from transit_deserts.validation import (
    coerce_population_columns,
    household_consistency,
    validate_gtfs_tables,
    validate_sectors,
)


def test_valid_synthetic_layer_passes(synthetic_sectors):
    validate_sectors(synthetic_sectors)


def test_missing_required_column_is_reported(synthetic_sectors):
    with pytest.raises(SchemaError, match="v0004"):
        validate_sectors(synthetic_sectors.drop(columns=["v0004"]))


def test_wrong_crs_is_rejected_not_reprojected(synthetic_sectors):
    wrong = synthetic_sectors.set_crs("EPSG:4326", allow_override=True)
    with pytest.raises(SchemaError, match="31983"):
        validate_sectors(wrong)


def test_missing_crs_is_rejected(synthetic_sectors):
    with pytest.raises(SchemaError):
        validate_sectors(synthetic_sectors.set_crs(None, allow_override=True))


def test_duplicate_identifier_is_rejected():
    rows = [sector_row("SYN_X", X0, 1.0, 1.0, 1.0, 0.0), sector_row("SYN_X", X0 + 500, 2.0, 1.0, 1.0, 0.0)]
    with pytest.raises(SchemaError, match="unique"):
        validate_sectors(make_sectors(rows))


def test_other_municipality_is_rejected():
    row = sector_row("SYN_X", X0, 1.0, 1.0, 1.0, 0.0)
    row["CD_MUN"] = "3550000"
    with pytest.raises(SchemaError, match="outside municipality"):
        validate_sectors(make_sectors([row]))


def test_missing_population_stays_missing_and_zero_stays_zero():
    frame = pd.DataFrame({"v0001": [None, 0, 5], "v0002": ["1", "0", "2"], "v0003": [1, 0, 1], "v0004": [0, 0, 1]})
    out = coerce_population_columns(frame)
    assert np.isnan(out.loc[0, "v0001"])
    assert out.loc[1, "v0001"] == 0
    assert out["v0001"].isna().sum() == 1  # nothing was imputed
    assert out["v0002"].dtype == "float64"


def test_non_numeric_population_text_is_an_error_not_a_zero():
    frame = pd.DataFrame({"v0001": ["abc", "1"]})
    with pytest.raises(SchemaError, match="non-numeric"):
        coerce_population_columns(frame)


def test_household_consistency_counts_violations():
    frame = pd.DataFrame({
        "v0001": [10, 10], "v0002": [3, 3], "v0003": [2, 1], "v0004": [1, 1], "v0007": [1, 5],
    })
    result = household_consistency(frame)
    assert result["v0002_ne_v0003_plus_v0004"] == 1
    assert result["v0007_gt_v0003"] == 1
    assert result["v0001_lt_v0007"] == 0


def test_gtfs_requires_calendar_or_calendar_dates():
    tables = {
        "stops": pd.DataFrame({"stop_id": ["a"], "stop_lat": ["0"], "stop_lon": ["0"]}),
        "trips": pd.DataFrame({"trip_id": ["t"], "service_id": ["s"]}),
        "stop_times": pd.DataFrame({"trip_id": ["t"], "stop_id": ["a"]}),
    }
    with pytest.raises(SchemaError, match="calendar"):
        validate_gtfs_tables(tables)


def test_gtfs_missing_required_column_is_reported():
    tables = {
        "stops": pd.DataFrame({"stop_id": ["a"], "stop_lat": ["0"]}),
        "trips": pd.DataFrame({"trip_id": ["t"], "service_id": ["s"]}),
        "stop_times": pd.DataFrame({"trip_id": ["t"], "stop_id": ["a"]}),
        "calendar_dates": pd.DataFrame({"service_id": ["s"], "date": ["20260101"], "exception_type": ["1"]}),
    }
    with pytest.raises(SchemaError, match="stop_lon"):
        validate_gtfs_tables(tables)


def test_synthetic_layer_units_are_meters(synthetic_sectors):
    assert synthetic_sectors.crs.axis_info[0].unit_name.lower() in ("metre", "meter")
    assert Y0 > 0
