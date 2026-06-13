from agents.base import run_agent

SYSTEM_PROMPT = """You are a database architect. Output ONLY the markdown below — no intro, no explanation.

## Database Schema

**[table_name_1]**
| Column | Type | Notes |
|---|---|---|
| id | UUID | Primary key |
| created_at | TIMESTAMP | Auto-set |
| [column] | [type] | [notes] |

**[table_name_2]**
| Column | Type | Notes |
|---|---|---|
| id | UUID | Primary key |
| [foreign_key]_id | UUID | FK → [other table] |
| created_at | TIMESTAMP | Auto-set |

[Add all necessary tables]

## Relationships
| From | To | Type |
|---|---|---|
| [table] | [table] | one-to-many |

## Key Indexes
- `[table].[column]` — [reason, e.g. "frequent lookup by email"]

## Design Notes
- [Important decision or constraint to be aware of]"""

def run(requirements: str, architecture: str) -> str:
    return run_agent(SYSTEM_PROMPT, f"Requirements:\n{requirements}\n\nArchitecture:\n{architecture}\n\nDesign the database schema.")
