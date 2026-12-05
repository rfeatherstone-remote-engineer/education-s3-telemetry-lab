import json
from pathlib import Path


def build_postmortem(incident_id: str, runbook: str) -> str:
    ev = json.loads(Path("templates/district_ndpa_evidence.json").read_text())
    return json.dumps({"incident": incident_id, "runbook": runbook, "sla_hours": ev["breach_sla_hours"], "pii_at_rest": ev["pii_at_rest"]})
