"""Public data contract for the FatturaPA Price & Terms Drift workflow.

Production XML normalization, fuzzy item matching, and DuckDB drift rules
are maintained in a private repository and omitted from this preview.
"""

from dataclasses import dataclass
from datetime import date
from typing import Literal

DriftType = Literal["PRICE_UP", "DISCOUNT_DROPPED", "NEW_FEE", "VAT_SHIFT"]
ConfidenceLevel = Literal["HIGH", "MEDIUM"]


@dataclass(frozen=True)
class DriftFinding:
    supplier_name: str
    item_label: str
    drift_type: DriftType
    baseline_value: float
    current_value: float
    euro_impact: float
    confidence: ConfidenceLevel
    audit_ref: str
    detected_on: date


def run_drift_audit(archive_path: str, lookback_days: int = 90) -> list[DriftFinding]:
    """Execute the rolling baseline comparison against supplier XML invoices."""
    raise NotImplementedError(
        "Private commercial engine. Request a sample report or internal license."
    )
