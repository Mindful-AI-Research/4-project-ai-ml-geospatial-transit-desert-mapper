"""Checks against the REAL prepared IBGE layer. Skipped when the layer is absent.

These tests only compare the layer with the figures recorded in docs/data-validation.md
(report of the earlier run of src/data/prepare_ibge.py reported by Claude, not yet reproduced
on the author's Mac). A failure means the local layer differs from that report; it does not
by itself say which one is wrong.

Run explicitly:  python -m pytest -m real_data tests/real_data
"""
from __future__ import annotations

from pathlib import Path

import pytest

from conftest import ROOT
from transit_deserts.audit import audit_geometry, audit_population
from transit_deserts.config import load_paths
from transit_deserts.io import read_prepared_sectors

pytestmark = pytest.mark.real_data

PATHS = load_paths()
LAYER_PATH = Path(ROOT) / PATHS["processed"]["sectors_gpkg"]

EXPECTED_SECTORS = 27301
EXPECTED_V0001_SUM = 11451999
EXPECTED_ZERO_CATEGORIES = {"A": 373, "B": 1, "C": 32, "D": 6}
EXPECTED_INVALID = {"355030842000772", "355030857000168", "355030858000491"}


@pytest.fixture(scope="module")
def sectors():
    if not LAYER_PATH.exists():
        pytest.skip(f"Prepared layer not found: {LAYER_PATH}. Run src/data/prepare_ibge.py first.")
    return read_prepared_sectors(LAYER_PATH, PATHS["processed"]["sectors_layer"])


def test_sector_count(sectors):
    assert len(sectors) == EXPECTED_SECTORS


def test_population_total_matches_the_recorded_sum(sectors):
    assert sectors["v0001"].sum(skipna=True) == EXPECTED_V0001_SUM


def test_zeros_are_preserved_with_the_recorded_categories(sectors):
    report = audit_population(sectors)
    assert report["v0001_registered_zero"] == sum(EXPECTED_ZERO_CATEGORIES.values()) == 412
    assert {k: report["zero_categories"][k] for k in "ABCD"} == EXPECTED_ZERO_CATEGORIES
    assert report["zero_categories"]["unclassified"] == 0


def test_invalid_geometries_are_the_recorded_three_and_unrepaired(sectors):
    report = audit_geometry(sectors)
    assert set(report["invalid_cd_setor"]) == EXPECTED_INVALID
    assert report["geometry_repaired"] is False


def test_layer_is_in_the_metric_crs(sectors):
    assert sectors.crs.to_epsg() == 31983
