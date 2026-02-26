#!/usr/bin/env python3
"""Validate governance contract YAML.

This is intentionally lightweight and dependency-minimal.
If you prefer strict schema validation, add pydantic/pyyaml and a JSON schema.
"""

import sys
from pathlib import Path

try:
    import yaml  # type: ignore
except Exception:
    print("Missing dependency: pyyaml. Install with: pip install pyyaml", file=sys.stderr)
    sys.exit(2)

REQUIRED_TOP_KEYS = ["sla"]
RECOMMENDED_KEYS = [
    "runtime_enforcement",
    "temporal_guard",
    "financial_guard",
    "rag_policy",
    "privacy",
]

def main() -> int:
    if len(sys.argv) < 2:
        path = Path(__file__).resolve().parents[1] / "policies" / "GOVERNANCE_CONTRACT.yaml"
    else:
        path = Path(sys.argv[1])

    if not path.exists():
        print(f"Contract not found: {path}", file=sys.stderr)
        return 2

    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}

    ok = True
    for k in REQUIRED_TOP_KEYS:
        if k not in data:
            print(f"[ERROR] Missing required top-level key: {k}")
            ok = False

    for k in RECOMMENDED_KEYS:
        if k not in data:
            print(f"[WARN] Missing recommended key: {k}")

    # Basic sanity checks for SLA keys
    sla = data.get("sla", {})
    for sk in ["performance_score", "trust_level", "strict_mode"]:
        if sk not in sla:
            print(f"[WARN] sla.{sk} not set")

    if ok:
        print("[OK] Governance contract looks valid (basic checks).")
        return 0
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
