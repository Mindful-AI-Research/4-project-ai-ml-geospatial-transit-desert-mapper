"""Readers for the prepared IBGE sectors and GTFS feeds. Inputs are never modified."""
from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pandas as pd

from .errors import SchemaError
from .validation import coerce_population_columns, validate_gtfs_tables, validate_sectors

GTFS_TABLES = ("stops", "trips", "stop_times", "calendar", "calendar_dates", "frequencies")
SECTORS_LAYER = "sectors_sao_paulo"  # layer written by src/data/prepare_ibge.py


def read_gtfs(path: str | Path) -> dict[str, pd.DataFrame]:
    """Read the GTFS tables from a ZIP file or a folder, all columns as text."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"GTFS not found: {path}")
    tables: dict[str, pd.DataFrame] = {}
    if path.is_dir():
        for name in GTFS_TABLES:
            file = path / f"{name}.txt"
            if file.exists():
                tables[name] = pd.read_csv(file, dtype=str, encoding="utf-8-sig")
    else:
        with zipfile.ZipFile(path) as archive:
            names = set(archive.namelist())
            for name in GTFS_TABLES:
                member = f"{name}.txt"
                if member in names:
                    with archive.open(member) as handle:
                        tables[name] = pd.read_csv(
                            io.TextIOWrapper(handle, encoding="utf-8-sig"), dtype=str
                        )
    validate_gtfs_tables(tables)
    return tables


def read_prepared_sectors(path: str | Path, layer: str = SECTORS_LAYER):
    """Prepared sector layer (EPSG:31983). Missing population stays NaN; zeros are kept."""
    import geopandas as gpd

    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Prepared sectors not found: {path}. Run src/data/prepare_ibge.py first."
        )
    gdf = gpd.read_file(path, layer=layer)
    if "geometry" not in gdf:
        raise SchemaError("The layer has no geometry")
    gdf = coerce_population_columns(gdf)
    gdf["CD_SETOR"] = gdf["CD_SETOR"].astype(str)
    validate_sectors(gdf)
    return gdf
