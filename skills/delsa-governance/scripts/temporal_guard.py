#!/usr/bin/env python3
"""Temporal guard helper.

Given metadata (effective_from/effective_to) and a target date, decide if doc is valid.
This is a reference utility you can integrate into your retriever.

Usage:
  python temporal_guard.py 2026-02-24 2025-01-01 2026-12-31
"""

from __future__ import annotations
import sys
from datetime import date

def parse(d: str) -> date:
    y, m, dd = d.split("-")
    return date(int(y), int(m), int(dd))

def main() -> int:
    if len(sys.argv) != 4:
        print("Usage: temporal_guard.py <target_date> <effective_from> <effective_to>", file=sys.stderr)
        return 2

    target = parse(sys.argv[1])
    eff_from = parse(sys.argv[2])
    eff_to = parse(sys.argv[3])

    ok = eff_from <= target <= eff_to
    print("VALID" if ok else "INVALID")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
