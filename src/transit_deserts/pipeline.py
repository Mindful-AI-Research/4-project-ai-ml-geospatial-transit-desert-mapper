"""Pipeline stages. Each stage reads its inputs, checks its approvals and writes outputs.

Stages and what blocks them:
- ``audit``: needs the prepared IBGE layer only. Independent of any method parameter.
- ``metrics``: needs served_threshold_m, distance_boundary, service_window, frequency_role.
- ``rankings``: needs metrics output; accessibility needs ranking_distance_basis and
  ranking_tie_breakers; the people ranking also needs uniform_distribution_hypothesis.
- ``exploratory``: needs filled scenarios in config/scenarios_exploratory.yaml.
- ``map``: needs metrics output.
Outputs are never overwritten unless ``overwrite`` is True.
"""
from __future__ import annotations

import datetime as dt
import json
import shutil
from pathlib import Path
from typing import Any

import pandas as pd

from .audit import audit_geometry, audit_population, write_json, zero_category
from .config import (
    ROOT,
    load_parameters,
    load_paths,
    load_scenarios,
    parameter_status,
    require_parameter,
)
from .errors import ParameterNotApproved, StageBlocked
from .gtfs import active_service_ids, build_passes, parse_time
from .io import read_gtfs, read_prepared_sectors
from .metrics import AccessParams, compute_sector_metrics, population_summary, territorial_summary
from .provenance import run_metadata
from .rankings import build_rankings
from .sensitivity import scenario_status
from .spatial import stops_to_metric


def _path(root: Path, relative: str) -> Path:
    return Path(root) / relative


def _guard(path: Path, overwrite: bool) -> None:
    if path.exists() and not overwrite:
        raise FileExistsError(f"Refusing to overwrite {path}; pass --overwrite to replace it")


def require_all(params: dict[str, Any], names: tuple[str, ...]) -> dict[str, Any]:
    """Approved values for all ``names`` or ``StageBlocked`` listing every pending one."""
    values: dict[str, Any] = {}
    pending: list[str] = []
    for name in names:
        try:
            values[name] = require_parameter(params, name)
        except ParameterNotApproved:
            pending.append(name)
    if pending:
        raise StageBlocked(
            "Stage blocked: required parameters not approved: " + ", ".join(pending)
            + ". Approve them in config/parameters.yaml. No default value is used."
        )
    return values


def _access_params(threshold: float, boundary: str, window: dict[str, Any], role: dict[str, Any]) -> tuple[AccessParams, dt.date]:
    service_date = dt.date.fromisoformat(str(window["service_date"]))
    params = AccessParams(
        threshold_m=float(threshold),
        inclusive=(boundary == "inclusive"),
        min_stop_departures=int(role["min_departures_per_stop"]),
        window_start_s=float(parse_time(str(window["start"]))),
        window_end_s=float(parse_time(str(window["end"]))),
    )
    return params, service_date


def _file_frame(frame: pd.DataFrame) -> pd.DataFrame:
    """Output copy: nullable boolean becomes text so GeoPackage and CSV can store it."""
    out = frame.copy()
    served = out["served_representative_point"]
    out["served_representative_point"] = [
        "undetermined" if pd.isna(v) else ("true" if bool(v) else "false") for v in served
    ]
    return out


def stage_status(root: Path = ROOT, params_path: str | Path | None = None) -> dict[str, Any]:
    params = load_parameters(params_path)
    paths = load_paths()
    files = {
        f"{section}.{key}": _path(root, rel).exists()
        for section in ("raw", "processed")
        for key, rel in paths[section].items()
        if not key.endswith("_layer")
    }
    return {"parameters": parameter_status(params), "files_present": files}


def stage_audit(root: Path = ROOT, overwrite: bool = False) -> list[Path]:
    paths = load_paths()
    sectors_path = _path(root, paths["processed"]["sectors_gpkg"])
    sectors = read_prepared_sectors(sectors_path, paths["processed"]["sectors_layer"])
    out_dir = _path(root, paths["reports"]["audit_dir"])
    report_path = out_dir / "sector_audit.json"
    zero_path = out_dir / "zero_population_sectors.csv"
    _guard(report_path, overwrite)
    _guard(zero_path, overwrite)
    report = {
        "population": audit_population(sectors),
        "geometry": audit_geometry(sectors),
        "provenance": run_metadata("audit", Path(root), [sectors_path]),
    }
    write_json(report, report_path, overwrite=True)
    zero_frame = sectors.assign(zero_category=zero_category(sectors))
    zero_frame = zero_frame[zero_frame["zero_category"] != ""]
    columns = [c for c in ("CD_SETOR", "v0001", "v0002", "v0003", "v0004", "v0007", "CD_SIT", "CD_TIPO", "zero_category") if c in zero_frame.columns]
    zero_frame[columns].to_csv(zero_path, index=False)
    return [report_path, zero_path]


def _load_inputs(root: Path, paths: dict[str, Any]):
    sectors_path = _path(root, paths["processed"]["sectors_gpkg"])
    gtfs_path = _path(root, paths["raw"]["sptrans_gtfs"])
    sectors = read_prepared_sectors(sectors_path, paths["processed"]["sectors_layer"])
    tables = read_gtfs(gtfs_path)
    return sectors, tables, [sectors_path, gtfs_path]


def stage_metrics(root: Path = ROOT, overwrite: bool = False, params_path: str | Path | None = None) -> list[Path]:
    import geopandas as gpd

    params = load_parameters(params_path)
    paths = load_paths()
    values = require_all(
        params, ("served_threshold_m", "distance_boundary", "service_window", "frequency_role")
    )
    access, service_date = _access_params(
        values["served_threshold_m"], values["distance_boundary"], values["service_window"], values["frequency_role"]
    )
    out_gpkg = _path(root, paths["processed"]["metrics_gpkg"])
    out_csv = _path(root, paths["processed"]["metrics_csv"])
    summary_path = _path(root, paths["reports"]["metrics_dir"]) / "metrics_summary.json"
    for target in (out_gpkg, out_csv, summary_path):
        _guard(target, overwrite)

    sectors, tables, inputs = _load_inputs(root, paths)
    services = active_service_ids(tables.get("calendar"), tables.get("calendar_dates"), service_date)
    if not services:
        raise StageBlocked(f"No active GTFS service on {service_date}; check the feed calendar range")
    passes, gtfs_diagnostics = build_passes(tables["stop_times"], tables["trips"], services, tables.get("frequencies"))
    stops = stops_to_metric(tables["stops"])
    frame, info = compute_sector_metrics(sectors, stops, passes, access)

    summary = {
        "population_summary": population_summary(frame),
        "territorial_summary": territorial_summary(frame),
        "computation": info,
        "gtfs_diagnostics": gtfs_diagnostics,
        "active_services": len(services),
        "provenance": run_metadata(
            "metrics", Path(root), inputs, parameter_status(params),
            {"served_threshold_m": access.threshold_m, "distance_boundary": values["distance_boundary"],
             "service_window": values["service_window"], "frequency_role": values["frequency_role"]},
        ),
        "minutes": "not computed: walking speed is not part of this stage",
    }
    out_gpkg.parent.mkdir(parents=True, exist_ok=True)
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    file_frame = _file_frame(frame)
    file_frame.to_csv(out_csv, index=False)
    gpd.GeoDataFrame(file_frame, geometry=sectors.geometry.to_numpy(), crs=sectors.crs).to_file(
        out_gpkg, layer=paths["processed"]["metrics_layer"], driver="GPKG"
    )
    write_json(summary, summary_path, overwrite=True)
    return [out_gpkg, out_csv, summary_path]


def stage_rankings(root: Path = ROOT, overwrite: bool = False, params_path: str | Path | None = None) -> list[Path]:
    params = load_parameters(params_path)
    paths = load_paths()
    metrics_csv = _path(root, paths["processed"]["metrics_csv"])
    if not metrics_csv.exists():
        raise StageBlocked(f"Metrics output not found: {metrics_csv}. Run the metrics stage first.")
    out_dir = _path(root, paths["reports"]["rankings_dir"])
    status_path = out_dir / "rankings_status.json"
    _guard(status_path, overwrite)
    frame = pd.read_csv(metrics_csv, dtype={"CD_SETOR": str})
    outcomes = build_rankings(frame, params)
    written = [status_path]
    status: dict[str, Any] = {}
    for name, outcome in outcomes.items():
        status[name] = {"status": outcome.status, "message": outcome.message, "notes": outcome.notes}
        if outcome.frame is not None:
            target = out_dir / f"ranking_{name}.csv"
            _guard(target, overwrite)
            out_dir.mkdir(parents=True, exist_ok=True)
            outcome.frame.to_csv(target, index=False)
            written.append(target)
    status["provenance"] = run_metadata("rankings", Path(root), [metrics_csv], parameter_status(params))
    write_json(status, status_path, overwrite=True)
    return written


def stage_exploratory(root: Path = ROOT, overwrite: bool = False, scenarios_path: str | Path | None = None) -> list[Path]:
    scenarios = load_scenarios(scenarios_path)
    paths = load_paths()
    common = scenarios.get("common", {})
    missing = [k for k in ("service_window", "frequency_role") if not common.get(k)]
    if missing:
        raise StageBlocked(
            "Exploratory stage blocked: fill 'common' in config/scenarios_exploratory.yaml: " + ", ".join(missing)
        )
    out_dir = _path(root, paths["reports"]["exploratory_dir"])
    table_path = out_dir / "exploratory_scenarios.csv"
    json_path = out_dir / "exploratory_scenarios.json"
    _guard(table_path, overwrite)
    _guard(json_path, overwrite)

    sectors, tables, inputs = _load_inputs(root, paths)
    stops = stops_to_metric(tables["stops"])
    rows, details = [], []
    cache: dict[tuple, tuple] = {}
    main_params = load_parameters()
    for item in scenarios.get("scenarios", []):
        access, service_date = _access_params(
            item["served_threshold_m"], item.get("distance_boundary", "inclusive"),
            common["service_window"], common["frequency_role"],
        )
        key = (service_date, access.window_start_s, access.window_end_s)
        if key not in cache:
            services = active_service_ids(tables.get("calendar"), tables.get("calendar_dates"), service_date)
            if not services:
                raise StageBlocked(f"No active GTFS service on {service_date}")
            cache[key] = build_passes(tables["stop_times"], tables["trips"], services, tables.get("frequencies"))
        passes, _ = cache[key]
        frame, info = compute_sector_metrics(sectors, stops, passes, access)
        pop = population_summary(frame)
        ter = territorial_summary(frame)
        rows.append({
            "status": scenario_status(access.threshold_m, main_params)[0],
            "approved_on": scenario_status(access.threshold_m, main_params)[1],
            "scenario_id": item["id"], "threshold_m": access.threshold_m,
            "boundary": item.get("distance_boundary", "inclusive"),
            "population_in_served_sectors": pop["population_in_served_sectors"],
            "population_in_unserved_sectors": pop["population_in_unserved_sectors"],
            "share_population_in_served_sectors": pop["share_population_in_served_sectors"],
            "coverage_fraction_area_weighted": ter["coverage_fraction_area_weighted"],
            "eligible_stops": info["eligible_stops"],
        })
        details.append({"scenario": item, "population_summary": pop, "territorial_summary": ter, "computation": info})
    out_dir.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(table_path, index=False)
    write_json({"status": "per_scenario", "scenario_status": {r["scenario_id"]: r["status"] for r in rows}, "details": details,
                "provenance": run_metadata("exploratory", Path(root), inputs)}, json_path, overwrite=True)
    return [table_path, json_path]


def stage_map(root: Path = ROOT, overwrite: bool = False, lang: str = "en", simplify_m: float = 20.0) -> list[Path]:
    from .map_export import build_map

    paths = load_paths()
    metrics_gpkg = _path(root, paths["processed"]["metrics_gpkg"])
    if not metrics_gpkg.exists():
        raise StageBlocked(f"Metrics output not found: {metrics_gpkg}. Run the metrics stage first.")
    out_html = _path(root, paths["processed"]["map_html"])
    _guard(out_html, overwrite)
    vendor_src = Path(root) / "vendor" / "maplibre-gl"
    vendor_dst = out_html.parent / "vendor" / "maplibre-gl"
    vendor_dst.mkdir(parents=True, exist_ok=True)
    for name in ("maplibre-gl.js", "maplibre-gl.css", "LICENSE.txt"):
        shutil.copyfile(vendor_src / name, vendor_dst / name)
    parameters_used = None
    summary_path = _path(root, paths["reports"]["metrics_dir"]) / "metrics_summary.json"
    if summary_path.exists():
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        parameters_used = summary.get("provenance", {}).get("parameters_used")
    build_map(
        metrics_gpkg, paths["processed"]["metrics_layer"], out_html,
        default_lang=lang, simplify_m=simplify_m, parameters_used=parameters_used,
    )
    return [out_html]
