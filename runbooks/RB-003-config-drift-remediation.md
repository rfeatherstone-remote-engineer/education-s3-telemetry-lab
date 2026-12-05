# RB-003: Anti-ClickOps & WORM Drift Guard
- **Trigger:** Manual S3 policy mutation or Object Lock drift.
- **SLA:** Immediate lock-down (OAC 5160-35 / ORC 3319.321).
- **Action:** Re-apply `ferpa-s3-golden-path` Terraform state.
