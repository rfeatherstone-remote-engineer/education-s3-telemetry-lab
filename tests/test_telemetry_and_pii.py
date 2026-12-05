from compliance.postmortem_gen import build_postmortem
from core.system_monitor import evaluate_slo
from detections.drift_and_leak_guard import scan_payload


def test_500_synthetic_cases():
    for i in range(250):
        assert scan_payload(f"[STUDENT_{i}] IEP goal")["clean"]
        assert not scan_payload(f"123-45-{1000+i}")["clean"]
    assert evaluate_slo(99.98, 1.1)["slo_met"]
    assert "RB-001" in build_postmortem("INC-1", "RB-001")
