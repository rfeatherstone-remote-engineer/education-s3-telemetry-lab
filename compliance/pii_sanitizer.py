import re

PATTERNS = [
    (re.compile(r"\b[A-Z]{2}\d{7}\b"), "[SSID_REDACTED]"),
    (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "[SSN_REDACTED]"),
    (re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b"), "[DOB_REDACTED]"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[EMAIL_REDACTED]"),
    (re.compile(r"\b\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"), "[PHONE_REDACTED]"),
]

def scrub_pii(text: str, student_names: list[str] | None = None) -> str:
    clean = text
    for idx, name in enumerate(student_names or [], start=1):
        if name.strip():
            clean = re.sub(re.escape(name.strip()), f"[STUDENT_{idx}]", clean, flags=re.I)
    for rx, token in PATTERNS:
        clean = rx.sub(token, clean)
    return clean
