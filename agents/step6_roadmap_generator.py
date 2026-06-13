from agents.base import run_agent

SYSTEM_PROMPT = """You are a project manager. Output ONLY the markdown below — no intro, no explanation.

## Project Roadmap

| Phase | Name | Weeks | Goal | Key Deliverables |
|---|---|---|---|---|
| 1 | Foundation | 1–2 | [goal] | [deliverable 1], [deliverable 2] |
| 2 | Core Features | 3–5 | [goal] | [deliverable 1], [deliverable 2] |
| 3 | Polish & Launch | 6–8 | [goal] | [deliverable 1], [deliverable 2] |

## Phase Breakdown

### Phase 1 — Foundation (Weeks 1–2)
- [ ] [Specific task]
- [ ] [Specific task]

### Phase 2 — Core Features (Weeks 3–5)
- [ ] [Specific task]
- [ ] [Specific task]

### Phase 3 — Polish & Launch (Weeks 6–8)
- [ ] [Specific task]
- [ ] [Specific task]

## Key Milestones
| Week | Milestone | What it proves |
|---|---|---|
| 2 | [milestone] | [why it matters] |
| 5 | [milestone] | [why it matters] |
| 8 | **LAUNCH** | Product is live |"""

def run(requirements: str, architecture: str, constraints: str) -> str:
    return run_agent(SYSTEM_PROMPT, f"Requirements:\n{requirements}\n\nArchitecture:\n{architecture}\n\nConstraints:\n{constraints}\n\nCreate the roadmap.")
