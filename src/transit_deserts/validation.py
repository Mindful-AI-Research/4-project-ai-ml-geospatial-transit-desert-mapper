"""Schema and consistency checks. Nothing here repairs, imputes or drops data."""
from __future__ import annotations

from typing import Any

import pandas as pd

from .errors import SchemaError
from .spatial import require_metric_crs

MUNICIPALITY_CODE = "3550308"
REQUIRED_SECTOR_COLUMNS = ("CD_SETOR", "CD_MUN", "v0001", "v0002", "v0003", "v0004")
OPTIONAL_SECTOR_COLUMNS = ("v0007", "CD_SIT", "CD_TIPO", "SITUACAO", "AREA_KM2", "NM_DIST")
POPULATION_COLUMNS = ("v0001", "v0002", "v0003", "v0004", "v0007")

GTFS_REQUIRED_COLUMNS = {
    "stops": ("stop_id", "stop_lat", "stop_lon"),
    "trips": ("trip_id", "service_id"),
    "stop_times": ("trip_id", "stop_id"),
}
GTFS_OPTIONAL_COLUMNS = {
    "calendar": ("service_id", "start_date", "end_date",
                 "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"),
    "calendar_dates": ("service_id", "date", "exception_type"),
    "frequencies": ("trip_id", "start_time", "end_time", "headway_secs"),
}


def validate_sector_columns(columns) -> None:
    missing = [c for c in REQUIRED_SECTOR_COLUMNS if c not in columns]
    if missing:
        raise SchemaError(f"Sector layer is missing columns: {missing}")


def coerce_population_columns(frame: pd.DataFrame) -> pd.DataFrame:
    """Numeric ``v000x`` columns. Missing stays NaN (missing is not zero); zeros stay zeros."""
    out = frame.copy()
    for col in POPULATION_COLUMNS:
        if col in out.columns:
            numeric = pd.to_numeric(out[col], errors="coerce")
            original_missing = out[col].isna()
            newly_missing = numeric.isna() & ~original_missing
            if newly_missing.any():
                raise SchemaError(f"Column {col} has {int(newly_missing.sum())} non-numeric values")
            out[col] = numeric.astype("float64")
    return out


def validate_sectors(gdf, municipality_code: str = MUNICIPALITY_CODE) -> None:
    """Hard schema checks for the prepared sector layer (EPSG:31983, meters)."""
    validate_sector_columns(gdf.columns)
    require_metric_crs(gdf)
    if not gdf["CD_SETOR"].is_unique:
        raise SchemaError("CD_SETOR is not unique")
    if gdf["CD_SETOR"].isna().any():
        raise SchemaError("CD_SETOR has missing values")
    other = gdf["CD_MUN"].astype(str) != municipality_code
    if other.any():
        raise SchemaError(f"{int(other.sum())} sectors outside municipality {municipality_code}")


def household_consistency(frame: pd.DataFrame) -> dict[str, int]:
    """Violations of the household identities documented in docs/data-validation.md."""
    f = frame
    both = f["v0002"].notna() & f["v0003"].notna() & f["v0004"].notna()
    result = {"v0002_ne_v0003_plus_v0004": int(((f["v0002"] != f["v0003"] + f["v0004"]) & both).sum())}
    if "v0007" in f.columns:
        a = f["v0007"].notna() & f["v0003"].notna()
        b = f["v0001"].notna() & f["v0007"].notna()
        result["v0007_gt_v0003"] = int(((f["v0007"] > f["v0003"]) & a).sum())
        result["v0001_lt_v0007"] = int(((f["v0001"] < f["v0007"]) & b).sum())
    return result


def validate_gtfs_tables(tables: dict[str, pd.DataFrame]) -> list[str]:
    """Raise ``SchemaError`` on missing required tables or columns; return notes."""
    notes: list[str] = []
    for name, columns in GTFS_REQUIRED_COLUMNS.items():
        if name not in tables:
            raise SchemaError(f"GTFS table missing: {name}.txt")
        missing = [c for c in columns if c not in tables[name].columns]
        if missing:
            raise SchemaError(f"GTFS {name}.txt is missing columns: {missing}")
    if "calendar" not in tables and "calendar_dates" not in tables:
        raise SchemaError("GTFS needs calendar.txt or calendar_dates.txt")
    for name, columns in GTFS_OPTIONAL_COLUMNS.items():
        if name in tables:
            missing = [c for c in columns if c not in tables[name].columns]
            if missing:
                raise SchemaError(f"GTFS {name}.txt is missing columns: {missing}")
        else:
            notes.append(f"{name}.txt not present")
    if tables["stops"]["stop_id"].duplicated().any():
        raise SchemaError("GTFS stops.txt has duplicated stop_id")
    return notes


def describe(frame: pd.DataFrame) -> dict[str, Any]:
    return {"rows": int(len(frame)), "columns": list(map(str, frame.columns))}
