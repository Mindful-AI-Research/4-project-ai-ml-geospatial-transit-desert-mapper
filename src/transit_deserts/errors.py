"""Exceptions used to stop an operation with a clear message."""
from __future__ import annotations

# Exact sentence required by the approved decision about minutes (Portuguese, on purpose).
MINUTES_BLOCK_MESSAGE = (
    "Conversão em minutos não realizada: velocidade de caminhada pendente de aprovação."
)


class SchemaError(ValueError):
    """Input data does not have the expected columns, CRS, units or identifiers."""


class ParameterNotApproved(RuntimeError):
    """A required parameter has not been approved by the project author.

    Only the operation that needs the parameter must raise this. Independent operations
    keep working.
    """

    def __init__(self, name: str, detail: str = "") -> None:
        self.name = name
        self.detail = detail
        message = (
            f"Required parameter not approved: '{name}' (parâmetro obrigatório não aprovado). "
            f"{detail} Approve it in config/parameters.yaml (status: approved, value, "
            f"approved_on) before running this operation. No default value is used."
        ).strip()
        super().__init__(message)


class StageBlocked(RuntimeError):
    """A pipeline stage cannot run (missing input or unapproved parameter)."""
