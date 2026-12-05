# RB-002: 99.95% SLO & p95 < 2.0s Guard
- **Trigger:** S3/Bedrock p95 latency >= 2.0s or error rate > 0.05%.
- **Action:** Check `us-east-2` endpoint health, throttle batch jobs.
