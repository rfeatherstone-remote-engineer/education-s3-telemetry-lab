# RB-001: PII/SSID/DOB Leak Containment
- **Trigger:** PII regex hit in S3 staging or telemetry logs.
- **SLA:** <= 72h breach notice (ORC 1347.12 / Ohio SB 29).
- **Action:** Quarantine object to `0600`, scrub via `pii_sanitizer.py`, generate postmortem.
