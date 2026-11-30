"""Shared fixtures. All data here is SYNTHETIC (identifiers start with SYN) and tiny.

Nothing in this file reproduces real São Paulo data or real results.
"""
from __future__ import annotations

import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd
import pytest
from shapely.geometry import Polygon, box

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:  # also works when pytest is started elsewhere
    sys.path.insert(0, str(ROOT / "src"))

X0, Y0, SIDE = 330000.0, 7390000.0, 200.0  # synthetic location inside EPSG:31983 coordinates


def square(x: float, y: float, side: float = SIDE) -> Polygon:
    return box(x, y, x + side, y + side)


def sector_row(cd: str, x: float, v1, v2, v3, v4, geometry=None) -> dict:
    return {
        "CD_SETOR": cd, "CD_MUN": "3550308", "v0001": v1, "v0002": v2, "v0003": v3, "v0004": v4,
        "CD_SIT": "1", "CD_TIPO": "0", "geometry": geometry if geometry is not None else square(x, Y0),
    }


def make_sectors(rows: list[dict], crs: str = "EPSG:31983") -> gpd.GeoDataFrame:
    return gpd.GeoDataFrame(pd.DataFrame(rows), geometry="geometry", crs=crs)


@pytest.fixture
def synthetic_sectors() -> gpd.GeoDataFrame:
    """Six synthetic sectors: positive (large), positive minimum (1), registered zero,
    missing population, positive far from everything, and an invalid (bow-tie) geometry."""
    bowtie = Polygon([(X0 + 15000, Y0), (X0 + 15200, Y0 + 200), (X0 + 15200, Y0), (X0 + 15000, Y0 + 200)])
    rows = [
        sector_row("SYN_A", X0, 1000.0, 300.0, 250.0, 50.0),
        sector_row("SYN_B", X0 + 3000, 1.0, 1.0, 1.0, 0.0),
        sector_row("SYN_C", X0 + 6000, 0.0, 0.0, 0.0, 0.0),
        sector_row("SYN_D", X0 + 9000, float("nan"), float("nan"), float("nan"), float("nan")),
        sector_row("SYN_E", X0 + 12000, 500.0, 100.0, 60.0, 40.0),
        sector_row("SYN_F", X0 + 15000, 50.0, 20.0, 10.0, 10.0, geometry=bowtie),
    ]
    return make_sectors(rows)


def center(gdf: gpd.GeoDataFrame, cd: str) -> tuple[float, float]:
    point = gdf.loc[gdf["CD_SETOR"] == cd, "geometry"].iloc[0].representative_point()
    return point.x, point.y
