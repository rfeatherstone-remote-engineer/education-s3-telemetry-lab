import json, os, pathlib, time

STATE_DIR = pathlib.Path(".state")
COOLDOWN_SEC = 300

def remediate(alert_id: str, runbook: str, payload: dict, execute: bool = False) -> dict:
    STATE_DIR.mkdir(mode=0o700, exist_ok=True)
    cd_file = STATE_DIR / f"{alert_id}.cooldown"
    now = time.time()
    if cd_file.exists() and (now - float(cd_file.read_text())) < COOLDOWN_SEC:
        return {"status": "SKIPPED_COOLDOWN", "alert_id": alert_id, "runbook": runbook}
    if not execute:
        return {"status": "DRY_RUN_READY", "alert_id": alert_id, "runbook": runbook}
    q_file = STATE_DIR / f"quarantine_{alert_id}_{int(now)}.json"
    q_file.write_text(json.dumps({"alert_id": alert_id, "runbook": runbook, "ts": now}))
    os.chmod(q_file, 0o600)
    cd_file.write_text(str(now))
    return {"status": "CONTAINED", "alert_id": alert_id, "runbook": runbook, "evidence": str(q_file)}
