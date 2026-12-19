"""Configuration loading and the approval gate for methodological parameters.

Rules (from the approved decisions):
- No threshold, speed, service window, tie-break rule, frequency role or population hypothesis
  has a default value. A parameter is usable only when ``status: approved``, ``value`` is not
  null and ``approved_on`` is filled in ``config/parameters.yaml``.
- Exploratory scenarios live in ``config/scenarios_exploratory.yaml`` and never feed the
  main configuration.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from .errors import ParameterNotApproved

ROOT = Path(__file__).resolve().parents[2]
PARAMETER_NAMES = (
    "served_threshold_m",
    "distance_boundary",
    "service_window",
    "frequency_role",
    "walking_speed_kmh",
    "uniform_distribution_hypothesis",
    "ranking_distance_basis",
    "ranking_tie_breakers",
)


def load_yaml(path: str | Path) -> dict[str, Any]:
    with open(path, encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"YAML root must be a mapping: {path}")
    return data


def default_path(name: str) -> Path:
    return ROOT / "config" / name


def load_parameters(path: str | Path | None = None) -> dict[str, Any]:
    params = load_yaml(path or default_path("parameters.yaml"))
    if "parameters" not in params or not isinstance(params["parameters"], dict):
        raise ValueError("parameters.yaml needs a 'parameters' mapping")
    return params


def load_paths(path: str | Path | None = None) -> dict[str, Any]:
    return load_yaml(path or default_path("paths.yaml"))


def load_scenarios(path: str | Path | None = None) -> dict[str, Any]:
    return load_yaml(path or default_path("scenarios_exploratory.yaml"))


def is_approved(entry: dict[str, Any] | None) -> bool:
    if not entry:
        return False
    return (
        entry.get("status") == "approved"
        and entry.get("value") is not None
        and bool(entry.get("approved_on"))
    )


def require_parameter(params: dict[str, Any], name: str) -> Any:
    """Return the approved value or raise ``ParameterNotApproved``."""
    entry = params.get("parameters", {}).get(name)
    if entry is None:
        raise ParameterNotApproved(name, "The parameter is not declared in the configuration.")
    if not is_approved(entry):
        raise ParameterNotApproved(name, str(entry.get("description", "")))
    return validate_value(name, entry["value"])


def parameter_status(params: dict[str, Any]) -> dict[str, str]:
    """Map parameter name -> 'approved' or 'pending' (for reports and the app)."""
    return {
        name: ("approved" if is_approved(entry) else "pending")
        for name, entry in params.get("parameters", {}).items()
    }


def validate_value(name: str, value: Any) -> Any:
    """Shape checks for approved values. They do not choose any value."""
    if name == "served_threshold_m":
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("served_threshold_m must be a positive number (meters)")
    elif name == "distance_boundary":
        if value not in ("inclusive", "exclusive"):
            raise ValueError("distance_boundary must be 'inclusive' or 'exclusive'")
    elif name == "service_window":
        needed = {"service_date", "start", "end"}
        if not isinstance(value, dict) or not needed <= set(value):
            raise ValueError("service_window needs service_date (YYYY-MM-DD), start and end (HH:MM:SS)")
    elif name == "frequency_role":
        if not isinstance(value, dict) or "min_departures_per_stop" not in value:
            raise ValueError("frequency_role needs min_departures_per_stop (integer >= 1)")
        minimum = value["min_departures_per_stop"]
        if not isinstance(minimum, int) or isinstance(minimum, bool) or minimum < 1:
            raise ValueError("min_departures_per_stop must be an integer >= 1")
    elif name == "parallel_served_thresholds_m":
        ok = isinstance(value, list) and value and all(
            isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 for v in value
        )
        if not ok or len(set(value)) != len(value):
            raise ValueError("parallel_served_thresholds_m must be a list of distinct positive numbers (meters)")
    elif name == "walking_speed_kmh":
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("walking_speed_kmh must be a positive number (km/h)")
    elif name == "uniform_distribution_hypothesis":
        if not isinstance(value, bool):
            raise ValueError("uniform_distribution_hypothesis must be true or false")
    elif name == "ranking_distance_basis":
        if value != "radial":
            raise ValueError("ranking_distance_basis currently supports only 'radial'")
    elif name == "ranking_tie_breakers":
        if not isinstance(value, dict) or not {"accessibility", "people_affected"} <= set(value):
            raise ValueError("ranking_tie_breakers needs 'accessibility' and 'people_affected' lists")
    return value
