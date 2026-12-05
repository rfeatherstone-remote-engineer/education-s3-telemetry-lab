import re

PII_RE = re.compile(r"\b(\d{3}-\d{2}-\d{4}|[A-Z]{2}\d{7}|\d{2}/\d{2}/\d{4})\b")


def scan_payload(text: str) -> dict:
    hits = PII_RE.findall(text)
    return {"clean": not hits, "hits": len(hits), "runbook": "RB-001" if hits else None}
