# Example tasks (copy/paste)

## 1) Governance-first refactor
Use **delsa-governance** and:
1) Produce a plan and a file change list.
2) Identify invariants and risks.
3) Propose tests to run.
4) Only then implement.

## 2) Time-aware RAG
Question: "What is the policy for X?"
Requirements:
- Use bounded_context filter
- Require effective_from/effective_to
- Cite retrieved sources

## 3) Ops workflow with veto gates
Task: "Run a migration and deploy."
Requirements:
- D4 veto gate must pass
- produce rollback plan
- redact logs before sharing
