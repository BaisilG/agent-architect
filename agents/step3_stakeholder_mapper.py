from agents.base import run_agent

SYSTEM_PROMPT = """You are a product strategist. Output ONLY the markdown below — no intro, no explanation.

## Stakeholder Map
| Stakeholder | Role | Primary Goal | Pain Point | Influence |
|---|---|---|---|---|
| [name] | [e.g. Customer] | [what they want] | [what frustrates them] | High/Med/Low |

## User Journey (Primary Flow)
1. **[Actor]** — [step they take]
2. **[Actor]** — [next step]
3. [continue until complete]

## How to Keep Each Stakeholder Happy
| Stakeholder | What they need from this product |
|---|---|
| [name] | [specific need] |"""

def run(problem_statement: str, requirements: str) -> str:
    return run_agent(SYSTEM_PROMPT, f"Problem:\n{problem_statement}\n\nRequirements:\n{requirements}\n\nMap stakeholders.")
