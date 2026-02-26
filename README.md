# DELSA Governance Skill (Codex)

Public, generic governance skill for agentic work:
- Artifact-first workflow
- Veto gates (D4/I3/O3)
- Time-aware RAG policy
- Privacy redaction helpers

## Repo layout
- `skills/delsa-governance/` – the skill bundle
- `skills/delsa-governance/SKILL.md` – skill manifest (entrypoint)

## Install / Use (Codex CLI)
1) Install Codex CLI (see OpenAI docs).
2) Clone this repo.
3) Configure Codex to discover skills from the `skills/` directory.
   - If your Codex supports an env var: set it to the absolute path of this repo's `skills/`
   - Otherwise copy `skills/delsa-governance` into your global Codex skills directory.

## Recommended workflow
- Run `python skills/delsa-governance/scripts/validate_contract.py` to validate policy YAML.
- Run `python skills/delsa-governance/scripts/redact_context.py < input.txt > redacted.txt` before pasting logs.

## Versioning
- Tag releases as `vX.Y.Z`
- Update `SKILL.md` `version:` accordingly.

## Contributing
PRs welcome. Keep it generic (no org-specific data, no secrets, no internal system details).
