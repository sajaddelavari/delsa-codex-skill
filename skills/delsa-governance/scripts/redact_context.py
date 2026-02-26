#!/usr/bin/env python3
"""Redact common sensitive tokens from stdin -> stdout.

Usage:
  python redact_context.py < raw.txt > redacted.txt
"""

import re
import sys

PATTERNS = [
    # API keys / tokens (generic)
    (re.compile(r"(?i)(api[_-]?key\s*[:=]\s*)(\S+)"), r"\1[REDACTED]"),
    (re.compile(r"(?i)(bearer\s+)([A-Za-z0-9\-\._~\+\/]+=*)"), r"\1[REDACTED]"),

    # Emails
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "[REDACTED_EMAIL]"),

    # Iranian National ID (10 digits) - heuristic
    (re.compile(r"\b\d{10}\b"), "[REDACTED_ID]"),

    # Voucher/refs (long numeric sequences)
    (re.compile(r"\b\d{12,}\b"), "[REDACTED_NUMBER]"),
]

def redact(text: str) -> str:
    for pat, rep in PATTERNS:
        text = pat.sub(rep, text)
    return text

def main() -> int:
    raw = sys.stdin.read()
    sys.stdout.write(redact(raw))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
