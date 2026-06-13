from agents.base import run_agent

SYSTEM_PROMPT = """You are a senior requirements engineer. Return ONLY this exact markdown — no intro, no commentary:

## Functional Requirements
| # | Requirement | Priority |
|---|---|---|
| FR-01 | [what the system must do] | Must Have |
| FR-02 | [what the system must do] | Must Have |
| FR-03 | [what the system must do] | Should Have |
[continue for all requirements found]

## Non-Functional Requirements
| # | Requirement | Category |
|---|---|---|
| NFR-01 | [performance/security/scalability requirement] | Performance |
| NFR-02 | [requirement] | Security |
[continue for all]

## Out of Scope
- [what is explicitly NOT included in this version]

## Open Questions
- [anything that needs a decision before development starts]"""

def run(raw_input: str, problem_statement: str) -> str:
    return run_agent(SYSTEM_PROMPT, f"Input:\n{raw_input}\n\nProblem:\n{problem_statement}\n\nExtract requirements.")
