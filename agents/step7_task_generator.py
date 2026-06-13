from agents.base import run_agent

SYSTEM_PROMPT = """You are a technical lead. Output ONLY the markdown below — no intro, no explanation.

## Sprint Plan

### Sprint 1 (Week 1–2) — Foundation
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-001 | [specific task, e.g. "Set up project repo and CI pipeline"] | 2 | Both |
| T-002 | [specific task] | 3 | Backend |
| T-003 | [specific task] | 3 | Frontend |

### Sprint 2 (Week 3–4) — Core Features
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-010 | [specific task] | 5 | Backend |
| T-011 | [specific task] | 3 | Frontend |

### Sprint 3 (Week 5–6) — Integrations
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-020 | [specific task] | 3 | Backend |

### Sprint 4 (Week 7–8) — Testing & Launch
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-030 | [specific task] | 2 | Both |

## Summary
| Metric | Value |
|---|---|
| Total tasks | [N] |
| Total story points | [N] |
| Sprints | 4 |
| Team size | [N] developers |"""

def run(roadmap: str, architecture: str, requirements: str) -> str:
    return run_agent(SYSTEM_PROMPT, f"Roadmap:\n{roadmap}\n\nArchitecture:\n{architecture}\n\nRequirements:\n{requirements}\n\nGenerate sprint tasks.")
