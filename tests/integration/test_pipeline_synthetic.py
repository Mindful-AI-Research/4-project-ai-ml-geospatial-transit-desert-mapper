"""End-to-end pipeline on a SYNTHETIC repository built in a temporary folder.

No real data is read. Parameter values written here (500 m, inclusive, a Monday window) are
inputs for the test only; they are NOT project decisions and are never written to
config/parameters.yaml.
"""
from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path

import pandas as pd
import pytest
import yaml
from pyproj import Transformer

from conftest import ROOT, center
from transit_deserts.cli import main

pytestmark = pytest.mark.integration

TIE = {
    "accessibility": [{"column": "v0001", "ascending": False}, {"column": "CD_SETOR", "ascending": True}],
    "people_affected": [{"column": "dist_nearest_eligible_stop_m", "ascending": False},
                        {"column": "CD_SETOR", "ascending": True}],
}


def entry(value):
    return {"value": value, "status": "approved", "approved_on": "2000-01-01", "description": "synthetic test value"}


def pending():
    return {"value": None, "status": "pending", "approved_on": None, "description": "pending"}


def write_params(path: Path, hypothesis_approved: bool) -> Path:
    data = {"schema_version": 1, "parameters": {
        "served_threshold_m": entry(500),
        "distance_boundary": entry("inclusive"),
        "service_window": entry({"service_date": "2026-11-23", "start": "06:00:00", "end": "09:00:00"}),
        "frequency_role": entry({"min_departures_per_stop": 1}),
        "walking_speed_kmh": pending(),
        "uniform_distribution_hypothesis": entry(True) if hypothesis_approved else pending(),
        "ranking_distance_basis": entry("radial"),
        "ranking_tie_breakers": entry(TIE),
    }}
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def lonlat(x: float, y: float) -> tuple[float, float]:
    return Transformer.from_crs(31983, 4326, always_xy=True).transform(x, y)


def build_repo(root: Path, sectors) -> None:
    processed = root / "data" / "processed"
    processed.mkdir(parents=True)
    sectors.to_file(processed / "ibge_sectors_sao_paulo_epsg31983.gpkg", layer="sectors_sao_paulo", driver="GPKG")

    ax, ay = center(sectors, "SYN_A")
    bx, by = center(sectors, "SYN_B")
    ex, ey = center(sectors, "SYN_E")
    stops = []
    for stop_id, (x, y) in {"P_A": (ax + 120.0, ay + 160.0), "P_B": (bx + 50.0, by), "P_E": (ex + 10.0, ey)}.items():
        lon, lat = lonlat(x, y)
        stops.append({"stop_id": stop_id, "stop_lat": f"{lat:.8f}", "stop_lon": f"{lon:.8f}"})
    tables = {
        "stops.txt": pd.DataFrame(stops),
        "trips.txt": pd.DataFrame({
            "trip_id": ["T1", "FQ", "TE", "TB_WEEKEND"], "service_id": ["WK", "WK", "WK", "WE"],
        }),
        "stop_times.txt": pd.DataFrame({
            "trip_id": ["T1", "FQ", "TE", "TB_WEEKEND"],
            "stop_id": ["P_A", "P_A", "P_E", "P_B"],
            "arrival_time": ["07:00:00", "00:00:00", "12:00:00", "07:00:00"],
            "departure_time": ["07:00:00", "00:00:00", "12:00:00", "07:00:00"],
            "stop_sequence": [1, 1, 1, 1],
        }),
        "calendar.txt": pd.DataFrame({
            "service_id": ["WK", "WE"], "monday": [1, 0], "tuesday": [1, 0], "wednesday": [1, 0],
            "thursday": [1, 0], "friday": [1, 0], "saturday": [0, 1], "sunday": [0, 1],
            "start_date": ["20260101"] * 2, "end_date": ["20261231"] * 2,
        }),
        "frequencies.txt": pd.DataFrame({
            "trip_id": ["FQ"], "start_time": ["06:00:00"], "end_time": ["07:00:00"], "headway_secs": [1800],
        }),
    }
    gtfs_dir = root / "data" / "raw" / "SPTrans"
    gtfs_dir.mkdir(parents=True)
    with zipfile.ZipFile(gtfs_dir / "sptrans_gtfs.zip", "w") as archive:
        for name, table in tables.items():
            archive.writestr(name, table.to_csv(index=False))
    shutil.copytree(ROOT / "vendor", root / "vendor")


@pytest.fixture
def repo(tmp_path, synthetic_sectors) -> Path:
    build_repo(tmp_path, synthetic_sectors)
    return tmp_path


def run(*args: str) -> int:
    return main(list(args))


def test_status_lists_parameters_and_files(repo, capsys):
    params = write_params(repo / "p.yaml", hypothesis_approved=False)
    assert run("status", "--root", str(repo), "--params", str(params)) == 0
    report = json.loads(capsys.readouterr().out)
    assert report["parameters"]["walking_speed_kmh"] == "pending"
    assert report["parameters"]["served_threshold_m"] == "approved"
    assert report["files_present"]["processed.sectors_gpkg"] is True


def test_audit_runs_without_any_approved_parameter(repo):
    assert run("audit", "--root", str(repo)) == 0
    report = json.loads((repo / "reports" / "audit" / "sector_audit.json").read_text(encoding="utf-8"))
    assert report["population"]["v0001_missing"] == 1
    assert report["population"]["zero_categories"]["A"] == 1  # SYN_C: v0001 = 0 and v0002 = 0
    assert report["geometry"]["invalid_cd_setor"] == ["SYN_F"]
    assert report["geometry"]["geometry_repaired"] is False
    zero_rows = pd.read_csv(repo / "reports" / "audit" / "zero_population_sectors.csv")
    assert zero_rows["CD_SETOR"].tolist() == ["SYN_C"]


def test_outputs_are_not_overwritten_without_flag(repo):
    assert run("audit", "--root", str(repo)) == 0
    assert run("audit", "--root", str(repo)) == 1
    assert run("audit", "--root", str(repo), "--overwrite") == 0


def write_pending_params(path: Path) -> Path:
    names = ["served_threshold_m", "distance_boundary", "service_window", "frequency_role",
             "walking_speed_kmh", "uniform_distribution_hypothesis",
             "ranking_distance_basis", "ranking_tie_breakers"]
    data = {"schema_version": 1, "parameters": {n: pending() for n in names}}
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def test_metrics_is_blocked_when_parameters_are_pending(repo, capsys):
    params = write_pending_params(repo / "p.yaml")
    assert run("metrics", "--root", str(repo), "--params", str(params)) == 2
    error = capsys.readouterr().err
    assert "BLOCKED" in error and "served_threshold_m" in error
    assert not (repo / "data" / "processed" / "sector_metrics.csv").exists()


def test_exploratory_stage_is_blocked_until_common_settings_are_filled(repo):
    import pytest
    from transit_deserts import pipeline

    empty = repo / "scenarios_empty.yaml"
    empty.write_text("common: {}\nscenarios: []\n", encoding="utf-8")
    with pytest.raises(pipeline.StageBlocked) as info:
        pipeline.stage_exploratory(repo, False, empty)
    assert "service_window" in str(info.value)


def test_rankings_and_map_need_metrics_first(repo):
    params = write_params(repo / "p.yaml", hypothesis_approved=True)
    assert run("rankings", "--root", str(repo), "--params", str(params)) == 2
    assert run("map", "--root", str(repo)) == 2


def computed_repo(repo: Path, hypothesis_approved: bool) -> Path:
    params = write_params(repo / "p.yaml", hypothesis_approved)
    assert run("metrics", "--root", str(repo), "--params", str(params)) == 0
    return params


def test_metrics_with_synthetic_approved_parameters(repo):
    computed_repo(repo, hypothesis_approved=False)
    frame = pd.read_csv(repo / "data" / "processed" / "sector_metrics.csv", dtype={"CD_SETOR": str})
    by_id = frame.set_index("CD_SETOR")
    assert len(frame) == 6
    assert str(by_id.loc["SYN_A", "served_representative_point"]).lower() == "true"
    assert str(by_id.loc["SYN_B", "served_representative_point"]).lower() == "false"  # its stop only runs on weekends
    assert str(by_id.loc["SYN_E", "served_representative_point"]).lower() == "false"  # its stop has no service in the window
    assert by_id.loc["SYN_A", "departures_unique_radius"] == 3  # one scheduled run + two frequency runs
    assert by_id.loc["SYN_D", "population_status"] == "missing"
    assert by_id.loc["SYN_C", "population_status"] == "registered_zero"
    assert pd.isna(by_id.loc["SYN_D", "v0001"])
    assert not [c for c in frame.columns if "score" in c.lower() or "minute" in c.lower()]


def test_metrics_summary_states_that_minutes_were_not_computed(repo):
    computed_repo(repo, hypothesis_approved=False)
    summary = json.loads((repo / "reports" / "metrics" / "metrics_summary.json").read_text(encoding="utf-8"))
    assert summary["minutes"].startswith("not computed")
    assert summary["population_summary"]["population_registered_total"] == 1551.0
    assert summary["population_summary"]["population_in_served_sectors"] == 1000.0
    assert summary["provenance"]["parameter_status"]["walking_speed_kmh"] == "pending"


def test_people_ranking_stays_blocked_while_the_hypothesis_is_pending(repo):
    params = computed_repo(repo, hypothesis_approved=False)
    assert run("rankings", "--root", str(repo), "--params", str(params)) == 0
    out = repo / "reports" / "rankings"
    assert (out / "ranking_accessibility.csv").exists()
    assert not (out / "ranking_people_affected.csv").exists()
    status = json.loads((out / "rankings_status.json").read_text(encoding="utf-8"))
    assert status["accessibility"]["status"] == "computed"
    assert status["people_affected"]["status"] == "blocked"


def test_accessibility_ranking_excludes_zero_and_missing_and_orders_by_distance(repo):
    params = computed_repo(repo, hypothesis_approved=False)
    assert run("rankings", "--root", str(repo), "--params", str(params)) == 0
    ranking = pd.read_csv(repo / "reports" / "rankings" / "ranking_accessibility.csv", dtype={"CD_SETOR": str})
    ids = ranking["CD_SETOR"].tolist()
    assert "SYN_C" not in ids and "SYN_D" not in ids  # registered zero and missing stay out
    assert [i for i in ids if i in {"SYN_A", "SYN_B", "SYN_E"}] == ["SYN_E", "SYN_B", "SYN_A"]
    assert not [c for c in ranking.columns if "score" in c.lower()]


def test_both_rankings_are_separate_files_when_everything_is_approved(repo):
    params = computed_repo(repo, hypothesis_approved=True)
    assert run("rankings", "--root", str(repo), "--params", str(params)) == 0
    out = repo / "reports" / "rankings"
    people = pd.read_csv(out / "ranking_people_affected.csv", dtype={"CD_SETOR": str})
    assert "estimated_people_unserved" in people.columns
    assert not (out / "ranking_combined.csv").exists()
    assert list(out.glob("*combined*")) == []


def test_map_is_self_contained_and_has_no_minutes(repo):
    computed_repo(repo, hypothesis_approved=False)
    assert run("map", "--root", str(repo)) == 0
    html = (repo / "data" / "processed" / "map" / "index.html").read_text(encoding="utf-8")
    assert 'src="http' not in html and 'href="http' not in html  # no external script, style or tile call
    assert (repo / "data" / "processed" / "map" / "vendor" / "maplibre-gl" / "maplibre-gl.js").exists()
    assert "No minutes are shown" in html and "Nenhum minuto é exibido" in html  # both languages state it
    assert "https://" not in html and "http://" not in html
