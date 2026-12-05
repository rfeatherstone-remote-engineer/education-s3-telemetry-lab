# Education S3 Telemetry & Compliance Lab
[![Telemetry & PII Guard CI](https://github.com/rfeatherstone-remote-engineer/education-s3-telemetry-lab/actions/workflows/ci.yml/actions/workflows/ci.yml/badge.svg)](https://github.com/rfeatherstone-remote-engineer/education-s3-telemetry-lab/actions/workflows/ci.yml/actions/workflows/ci.yml)

**Ohio-first (`us-east-2`) SRE telemetry, PII leak containment, and 72-hour breach SLA automation** aligned with FERPA, IDEA, Ohio SB 29, ORC § 1347.12, and SDPC NDPA v1.0.

## Architecture & Runbooks
- `core/`: 99.95% uptime & p95 < 2.0s SLO evaluator (`RB-002`).
- `detections/`: Zero-PII/SSID/DOB regex & drift guard (`RB-001`, `RB-003`).
- `compliance/`: Automated 72h postmortem & NDPA evidence builder.
- `tests/`: 500-case synthetic PII validation suite.
