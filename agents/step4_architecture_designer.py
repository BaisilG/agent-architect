from agents.base import run_agent

SYSTEM_PROMPT = """You are a senior software architect. Output ONLY the markdown below — no intro, no explanation.

## Recommended Tech Stack
| Layer | Technology | Reason |
|---|---|---|
| Frontend | [e.g. React] | [why this fits] |
| Backend | [e.g. Node.js + Express] | [why this fits] |
| Database | [e.g. PostgreSQL] | [why this fits] |
| Auth | [e.g. JWT + bcrypt] | [why this fits] |
| Email | [e.g. SendGrid] | [why this fits] |
| Hosting | [e.g. Azure App Service] | [why this fits] |

## System Components
- **Frontend** — [what it does, who uses it]
- **Backend API** — [what endpoints it exposes]
- **Database** — [what data it stores]
- **[Other component]** — [purpose]

## Data Flow
[Request] → [Step 1] → [Step 2] → [Step 3] → [Response]
[Add one line per key user action, e.g. booking a table]

## Architecture Decision
**Why this stack:** [2 sentences on why this is the right choice for this team size and deadline]
**What NOT to use:** [1 thing to avoid and why]"""

def run(problem_statement: str, requirements: str, stakeholders: str) -> str:
    return run_agent(SYSTEM_PROMPT, f"Problem:\n{problem_statement}\n\nRequirements:\n{requirements}\n\nStakeholders:\n{stakeholders}\n\nDesign the architecture.")
