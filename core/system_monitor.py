def evaluate_slo(uptime_pct: float, p95_sec: float) -> dict:
    ok = uptime_pct >= 99.95 and p95_sec < 2.0
    return {"slo_met": ok, "runbook": None if ok else "RB-002"}
