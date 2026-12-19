"""Approval gate: pending parameters block only the operation that needs them."""
from __future__ import annotations

import pytest

from transit_deserts.config import (
    PARAMETER_NAMES,
    is_approved,
    load_parameters,
    load_scenarios,
    parameter_status,
    require_parameter,
)
from transit_deserts.errors import ParameterNotApproved, StageBlocked
from transit_deserts.pipeline import require_all


def params(**entries):
    return {"parameters": entries}


def test_pending_parameter_raises_and_names_it():
    p = params(served_threshold_m={"value": None, "status": "pending", "approved_on": None})
    with pytest.raises(ParameterNotApproved) as error:
        require_parameter(p, "served_threshold_m")
    assert "served_threshold_m" in str(error.value)


def test_value_without_approval_status_is_not_usable():
    p = params(served_threshold_m={"value": 500, "status": "pending", "approved_on": None})
    assert not is_approved(p["parameters"]["served_threshold_m"])
    with pytest.raises(ParameterNotApproved):
        require_parameter(p, "served_threshold_m")


def test_approved_without_date_is_not_usable():
    p = params(served_threshold_m={"value": 500, "status": "approved", "approved_on": None})
    with pytest.raises(ParameterNotApproved):
        require_parameter(p, "served_threshold_m")


def test_approved_value_is_returned():
    p = params(served_threshold_m={"value": 500, "status": "approved", "approved_on": "2000-01-01"})
    assert require_parameter(p, "served_threshold_m") == 500  # SYNTHETIC value for the test only


def test_undeclared_parameter_is_blocked():
    with pytest.raises(ParameterNotApproved):
        require_parameter(params(), "served_threshold_m")


def test_bad_shape_of_approved_value_is_rejected():
    p = params(distance_boundary={"value": "maybe", "status": "approved", "approved_on": "2000-01-01"})
    with pytest.raises(ValueError):
        require_parameter(p, "distance_boundary")


def test_require_all_lists_every_pending_parameter():
    p = params(
        served_threshold_m={"value": 500, "status": "approved", "approved_on": "2000-01-01"},
        distance_boundary={"value": None, "status": "pending", "approved_on": None},
        service_window={"value": None, "status": "pending", "approved_on": None},
    )
    with pytest.raises(StageBlocked) as error:
        require_all(p, ("served_threshold_m", "distance_boundary", "service_window"))
    message = str(error.value)
    assert "distance_boundary" in message and "service_window" in message
    assert "served_threshold_m" not in message


def test_repository_parameters_file_is_consistent():
    declared = load_parameters()["parameters"]
    assert set(PARAMETER_NAMES) <= set(declared)
    for name, entry in declared.items():
        if entry["status"] != "approved":
            assert entry["value"] is None, f"{name} has a value but is not approved"
    assert set(parameter_status(load_parameters()).values()) <= {"approved", "pending"}


def test_exploratory_scenarios_are_separate_from_main_configuration():
    scenarios = load_scenarios()
    assert scenarios["status"] == "exploratory_not_approved"
    assert "scenarios" not in load_parameters()
    assert "scenarios" in scenarios


def test_parallel_thresholds_shape_is_validated():
    from transit_deserts.config import validate_value

    assert validate_value("parallel_served_thresholds_m", [500, 800, 1000]) == [500, 800, 1000]
    for bad in ([], [500, 500], [0], ["500"], 500):
        with pytest.raises(ValueError):
            validate_value("parallel_served_thresholds_m", bad)
