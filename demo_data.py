DEMO_INPUT = """We want to build an app for restaurants. Customers book a table online, get a confirmation email, and can cancel. The owner sees all bookings in a dashboard. 2 developers, 8 weeks to launch."""

DEMO_PROBLEM_STATEMENT = """## Problem Statement
Restaurants currently manage table bookings manually via phone calls, leading to missed reservations, double-bookings, and no way for customers to self-serve. There is no digital record of bookings and owners have zero visibility into upcoming occupancy.

## Core Goal
**Build a web app that lets customers book, confirm, and cancel restaurant tables online — and gives owners a real-time dashboard of all bookings.**

## Key Constraints
| Constraint | Detail |
|---|---|
| Team | 2 developers |
| Deadline | 8 weeks to launch |
| Budget | Not specified |
| Tech | Web-based, must send emails |

## Risks & Ambiguities
- No payment flow specified — assume booking is free at point of reservation
- Table capacity management not mentioned — MVP will not enforce table limits
- Authentication scope unclear — owner login required, customer login optional

## Confidence Score
**91% confident** — Clear problem, goal, team size and deadline all stated explicitly"""

DEMO_REQUIREMENTS = """## Functional Requirements
| # | Requirement | Priority |
|---|---|---|
| FR-01 | Customer selects date, time, and party size and submits a booking | Must Have |
| FR-02 | System sends a confirmation email immediately after booking | Must Have |
| FR-03 | Customer can cancel booking via a link in the confirmation email | Must Have |
| FR-04 | Owner can log in and view all bookings in a dashboard | Must Have |
| FR-05 | Dashboard shows booking name, date, time, party size, and status | Must Have |
| FR-06 | Owner can filter bookings by date or status | Should Have |
| FR-07 | Customer receives a cancellation confirmation email | Should Have |
| FR-08 | System prevents double-booking the same time slot | Should Have |

## Non-Functional Requirements
| # | Requirement | Category |
|---|---|---|
| NFR-01 | Confirmation email delivered within 30 seconds of booking | Performance |
| NFR-02 | Booking form accessible on mobile and desktop | Usability |
| NFR-03 | Owner dashboard protected by authentication | Security |
| NFR-04 | All customer data stored securely | Security |

## Out of Scope
- Payment processing at time of booking
- Table capacity / floor plan management
- Customer accounts or booking history

## Open Questions
- Should customers be able to modify (not just cancel) a booking?
- What happens when all tables are full — waitlist or hard block?"""

DEMO_STAKEHOLDERS = """## Stakeholder Map
| Stakeholder | Role | Primary Goal | Pain Point | Influence |
|---|---|---|---|---|
| Customer | End User | Book a table quickly without calling | Having to phone during busy hours | High |
| Restaurant Owner | Admin / Operator | See all bookings in one place | No visibility, manual phone management | High |
| Developer 1 | Backend Engineer | Deliver reliable API on time | Limited time, 8-week deadline | Med |
| Developer 2 | Frontend Engineer | Build clean, responsive UI | Coordinating with backend timeline | Med |
| SendGrid / Email Provider | External Service | Deliver emails reliably | None — external dependency | Low |

## User Journey (Primary Flow)
1. **Customer** — visits the restaurant website and clicks "Book a Table"
2. **Customer** — fills in name, email, date, time, party size and submits
3. **System** — saves booking to database and triggers email
4. **SendGrid** — delivers confirmation email with cancel link within 30 seconds
5. **Customer** — receives email, clicks cancel link if needed
6. **System** — marks booking as cancelled, sends cancellation email
7. **Owner** — logs into dashboard, sees all bookings filtered by date

## How to Keep Each Stakeholder Happy
| Stakeholder | What they need from this product |
|---|---|
| Customer | Fast, mobile-friendly booking form + instant email confirmation |
| Owner | Secure dashboard with clear booking list and easy filtering |"""

DEMO_ARCHITECTURE = """## Recommended Tech Stack
| Layer | Technology | Reason |
|---|---|---|
| Frontend | React + Tailwind CSS | Fast component development, responsive by default |
| Backend | Node.js + Express | Same language full-stack, fast REST API development |
| Database | PostgreSQL | Relational data fits booking model perfectly |
| Auth | JWT + bcrypt | Stateless auth, simple to implement for 2 devs |
| Email | SendGrid | Reliable delivery, generous free tier, simple API |
| Hosting | Azure App Service | Managed hosting, CI/CD, scales without DevOps overhead |

## System Components
- **React Frontend** — Customer booking form, cancel page, owner login, dashboard
- **Express REST API** — Handles bookings, auth, cancellations, dashboard data
- **PostgreSQL Database** — Stores bookings, users, and audit trail
- **SendGrid** — Sends confirmation and cancellation emails
- **Azure App Service** — Hosts both frontend and backend

## Data Flow
Customer submits form → React → POST /api/bookings → PostgreSQL saved → SendGrid email sent → Customer receives confirmation

Owner logs in → React → POST /api/auth/login → JWT returned → GET /api/bookings → Dashboard renders

## Architecture Decision
**Why this stack:** Node + React + PostgreSQL is the fastest stack for a 2-developer team to deliver in 8 weeks — shared language, huge ecosystem, no infrastructure complexity.
**What NOT to use:** Microservices or separate auth servers — over-engineered for this team size and timeline."""

DEMO_DB_SCHEMA = """## Database Schema

**users**
| Column | Type | Notes |
|---|---|---|
| id | UUID | Primary key |
| email | VARCHAR(255) | Unique, owner login |
| password_hash | VARCHAR(255) | bcrypt hashed |
| role | VARCHAR(50) | 'owner' default |
| created_at | TIMESTAMP | Auto-set |

**bookings**
| Column | Type | Notes |
|---|---|---|
| id | UUID | Primary key |
| name | VARCHAR(255) | Customer name |
| email | VARCHAR(255) | Customer email |
| date | DATE | Booking date |
| time | TIME | Booking time |
| party_size | INTEGER | Number of guests |
| status | VARCHAR(50) | 'confirmed' / 'cancelled' |
| notes | TEXT | Optional customer notes |
| created_at | TIMESTAMP | Auto-set |

## Relationships
| From | To | Type |
|---|---|---|
| bookings | users | Many bookings → one owner (implicit) |

## Key Indexes
- `bookings.date` — frequent dashboard filter by date
- `bookings.email` — customer lookup for cancellation
- `bookings.status` — filter confirmed vs cancelled

## Design Notes
- No foreign key from bookings to users — customers don't have accounts in MVP
- Use UUID over auto-increment for security (cancel links won't be guessable)"""

DEMO_ROADMAP = """## Project Roadmap

| Phase | Name | Weeks | Goal | Key Deliverables |
|---|---|---|---|---|
| 1 | Foundation | 1–2 | Project infrastructure ready | Repo, DB schema, auth, CI pipeline |
| 2 | Core Features | 3–5 | Full booking flow working end-to-end | Booking API, email, cancel, owner dashboard |
| 3 | Polish & Launch | 6–8 | Production-ready product live | QA, mobile testing, Azure deploy, go-live |

## Phase Breakdown

### Phase 1 — Foundation (Weeks 1–2)
- [ ] Set up monorepo with backend (Node) and frontend (React)
- [ ] Configure PostgreSQL and run initial migration
- [ ] Implement JWT auth (owner login / logout)
- [ ] Set up CI/CD pipeline on Azure
- [ ] Configure SendGrid account and test email delivery

### Phase 2 — Core Features (Weeks 3–5)
- [ ] Build POST /api/bookings endpoint with validation
- [ ] Build GET /api/bookings endpoint (owner only, with filters)
- [ ] Build DELETE /api/bookings/:id (cancellation)
- [ ] Build customer booking form (React)
- [ ] Build owner dashboard (React)
- [ ] Wire confirmation and cancellation emails
- [ ] Prevent double-booking logic

### Phase 3 — Polish & Launch (Weeks 6–8)
- [ ] End-to-end QA on all flows
- [ ] Mobile responsiveness testing
- [ ] Security review (auth, input validation, SQL injection)
- [ ] Load test with simulated bookings
- [ ] Deploy to Azure App Service production
- [ ] DNS and domain setup

## Key Milestones
| Week | Milestone | What it proves |
|---|---|---|
| 2 | Owner can log in and see empty dashboard | Infrastructure works |
| 5 | Customer books a table and gets an email | Core product working |
| 8 | **LAUNCH** — product is live on production URL | Done |"""

DEMO_TASKS = """## Sprint Plan

### Sprint 1 (Week 1–2) — Foundation
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-001 | Initialise monorepo, set up Node + Express backend | 2 | Dev 1 |
| T-002 | Create PostgreSQL schema and run migration | 3 | Dev 1 |
| T-003 | Implement POST /api/auth/login with JWT | 3 | Dev 1 |
| T-004 | Initialise React frontend with Tailwind CSS | 2 | Dev 2 |
| T-005 | Build owner login page and auth flow | 3 | Dev 2 |
| T-006 | Set up Azure App Service and CI/CD pipeline | 3 | Dev 1 |
| T-007 | Configure SendGrid and test email delivery | 2 | Dev 1 |

### Sprint 2 (Week 3–4) — Core Booking Flow
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-010 | Build POST /api/bookings with validation | 5 | Dev 1 |
| T-011 | Build customer booking form (React) | 5 | Dev 2 |
| T-012 | Wire confirmation email on booking creation | 3 | Dev 1 |
| T-013 | Build DELETE /api/bookings/:id (cancellation) | 3 | Dev 1 |
| T-014 | Build cancel page with confirmation UI | 3 | Dev 2 |
| T-015 | Wire cancellation email | 2 | Dev 1 |

### Sprint 3 (Week 5–6) — Dashboard & Integrations
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-020 | Build GET /api/bookings with date and status filters | 3 | Dev 1 |
| T-021 | Build owner dashboard — booking list with filters | 5 | Dev 2 |
| T-022 | Add double-booking prevention logic | 3 | Dev 1 |
| T-023 | Mobile responsiveness pass on all pages | 3 | Dev 2 |

### Sprint 4 (Week 7–8) — QA & Launch
| Task ID | Task | Points | Owner |
|---|---|---|---|
| T-030 | End-to-end QA — all booking flows | 3 | Both |
| T-031 | Security review — auth, input validation | 3 | Dev 1 |
| T-032 | Deploy to Azure production environment | 2 | Dev 1 |
| T-033 | DNS, domain, SSL certificate setup | 2 | Dev 1 |
| T-034 | User acceptance testing with restaurant owner | 2 | Both |

## Summary
| Metric | Value |
|---|---|
| Total tasks | 21 |
| Total story points | 61 |
| Sprints | 4 |
| Team size | 2 developers |"""

DEMO_DELIVERY_PLAN = """## Delivery Plan

### Team Allocation
| Developer | Focus Area | Key Responsibilities |
|---|---|---|
| Dev 1 | Backend | REST API, database, auth, email, Azure deployment |
| Dev 2 | Frontend | React UI, booking form, dashboard, mobile responsiveness |

### Risk Register
| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R1 | Scope creep after Week 3 | High | Med | Freeze requirements at end of Week 2 |
| R2 | Email delivery issues in production | Med | High | Test SendGrid in staging, set up delivery alerts |
| R3 | 2-dev bottleneck on shared code | Med | Med | Define clear API contract by end of Week 1 |
| R4 | Azure deployment delays | Low | High | Deploy to staging in Week 4, not Week 7 |
| R5 | Mobile responsiveness underestimated | Med | Med | Use Tailwind responsive classes from day 1 |

### Critical Path
Tasks that MUST NOT slip — if any delays, the launch date moves:
1. Database schema finalised by end of Week 1
2. POST /api/bookings working by end of Week 3
3. Email confirmation working by mid-Week 4
4. Owner dashboard working by end of Week 5
5. Azure production deploy by Week 7

### Pre-Launch Checklist
- [ ] All 8 functional requirements tested end-to-end
- [ ] Confirmation email received within 30 seconds
- [ ] Cancel link in email works correctly
- [ ] Owner dashboard shows all bookings with correct filters
- [ ] Mobile booking form tested on iOS and Android
- [ ] Security review complete — no SQL injection, auth protected
- [ ] Load test passed with 100 concurrent bookings
- [ ] SSL certificate active on production domain

### Go-Live Confidence
| Metric | Score |
|---|---|
| **Overall confidence** | **84%** |
| Schedule risk | Medium |
| Technical risk | Low |
| Team capacity risk | Medium |

**Verdict:** This is achievable in 8 weeks for a focused 2-developer team. The biggest threat is scope creep — the requirements must be locked by end of Week 2. The tech stack is well-matched to the team size and timeline."""
