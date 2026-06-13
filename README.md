# 🏗️ Agent Architect

> **From idea to developer-ready blueprint in 8 reasoning steps.**
> Built on Azure AI Foundry for the Microsoft Agents League Hackathon 2026 — Reasoning Agents Track.

## Demo

[![Watch the demo](https://img.youtube.com/vi/nX0OF46prGs/maxresdefault.jpg)](https://youtu.be/nX0OF46prGs)

---

## For Judges: Quickest Way to Test

**Option A — No Azure account needed (30 seconds)**

```bash
git clone https://github.com/BaisilG/agent-architect
cd agent-architect
python -m venv venv
venv\Scripts\activate        # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
chainlit run app.py
```

Open `http://localhost:8000` and type **`demo`** in the chat.
The full 8-agent pipeline runs instantly with pre-loaded output — no API key required.

**Option B — Live run with your own Azure AI Foundry credentials**

Same steps above, but also:
1. Copy `.env.example` to `.env`
2. Fill in your `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_API_KEY`
3. Type any business idea into the chat and watch it run live

---

## What It Does

Paste any business idea, meeting notes, or requirements.
Agent Architect runs it through an **8-step multi-agent reasoning pipeline** — each agent builds on the previous one's output — and delivers:

- ✅ Problem statement, requirements, stakeholder map
- ✅ System architecture + **visual architecture diagram**
- ✅ Database schema, roadmap, sprint tasks, delivery plan
- ✅ **Downloadable starter code** (real working files, ready to run)
- ✅ Word document + Markdown export
- ✅ Optional one-click GitHub repo creation

**Input:** Raw idea, meeting notes, or requirements (one paragraph)
**Output:** Complete developer-ready blueprint + working starter project

## System Architecture

![Agent Architect System Architecture](architecture.svg)

> **Want to explore or edit the diagram?**
> [![Open in draw.io](https://img.shields.io/badge/Open%20in-draw.io-orange?logo=diagramsdotnet&logoColor=white)](https://app.diagrams.net/#Uhttps://raw.githubusercontent.com/BaisilG/agent-architect/main/architecture.drawio)
>
> Click the badge above to open `architecture.drawio` directly in [draw.io](https://app.diagrams.net/) — fully editable, no account required.

---

## The 8-Agent Pipeline

| Step | Agent | What It Produces |
|------|-------|-----------------|
| 1 | Problem Analyzer | Problem statement, constraints, confidence score |
| 2 | Requirements Extractor | Functional + non-functional requirements table |
| 3 | Stakeholder Mapper | Stakeholder map, user journey, success metrics |
| 4 | Architecture Designer | Tech stack, system components, data flow + visual diagram |
| 5 | DB Schema Designer | Tables, columns, types, indexes, relationships |
| 6 | Roadmap Generator | Phased delivery plan with milestones |
| 7 | Task Generator | Sprint-ready tasks with story points and owners |
| 8 | Delivery Planner | Risk register, critical path, go-live confidence score |

---

## Tech Stack

| Service | Role |
|---------|------|
| **Azure AI Foundry** | Agent orchestration platform |
| **Phi-4-mini-instruct** | Microsoft reasoning model powering all 8 agents |
| **Chainlit** | Streaming UI with collapsible agent step panels |
| **Python** | Pipeline, agents, diagram generator, code scaffolder |

---

## Setup Guide

Follow these steps in order and you will have Agent Architect running on your machine.

---

### Step 1: Make sure Python is installed

You need **Python 3.10 or higher**.

Check by running:
```bash
python --version
```

If you do not have Python, download it from [https://www.python.org/downloads](https://www.python.org/downloads) and install it. Make sure to check **"Add Python to PATH"** during installation.

---

### Step 2: Clone the repository

```bash
git clone https://github.com/BaisilG/agent-architect
cd agent-architect
```

If you want your own copy to modify, click **Fork** on GitHub first, then replace `BaisilG` with your own username in the command above.

---

### Step 3: Create a virtual environment

This keeps the project dependencies separate from the rest of your system.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` appear at the start of your terminal line. That means it is working.

---

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

This installs everything the project needs. It may take a minute.

---

### Step 5: Get your Azure AI Foundry credentials

This is the only part that requires an account. Azure AI Foundry has a **free tier** so you will not be charged for light use.

1. Go to [https://ai.azure.com](https://ai.azure.com) and sign in with a Microsoft account
2. Click **Create project** and give it any name
3. Once inside your project, go to **Deployments** and click **Deploy model**
4. Search for **Phi-4-mini-instruct** and deploy it
5. After deploying, click on the model and copy:
   - The **Target URI** (this is your endpoint)
   - The **Key** (this is your API key)

---

### Step 6: Create your environment file

**Windows:**
```bash
copy .env.example .env
```

**Mac / Linux:**
```bash
cp .env.example .env
```

Now open the `.env` file in any text editor and fill in your values:

```env
AZURE_OPENAI_ENDPOINT=https://YOUR_PROJECT.services.ai.azure.com/
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_DEPLOYMENT=Phi-4-mini-instruct
```

Save the file. Your key stays on your machine and is never shared.

**Optional:** If you want Agent Architect to automatically create a GitHub repo for your generated project at the end of the pipeline, also add your GitHub personal access token:
```env
GITHUB_TOKEN=ghp_your_github_token_here
```
You can generate one at [https://github.com/settings/tokens](https://github.com/settings/tokens). Select the **repo** scope. This is completely optional.

---

### Step 7: Run the app

```bash
chainlit run app.py
```

Open your browser and go to `http://localhost:8000`

---

## How to Use

1. Type your business idea, meeting notes, or requirements into the chat box
2. Hit Enter and watch the 8 agents work through your idea step by step in real time
3. When the pipeline finishes, click the download buttons to get your files:
   - `blueprint.docx` — full formatted Word document
   - `blueprint.md` — Markdown version
   - `starter-code.zip` — working project scaffold ready to run
   - `architecture.svg` — visual system architecture diagram

---

## No Azure Account? Try Demo Mode

Type **`demo`** in the chat to run the full pipeline with pre-loaded example output instantly. No API key needed. Great for trying it out before setting up Azure.

---

## Example Input

Not sure what to type? Paste something like this:

```
We want to build an app for restaurants. Customers book a table online,
get a confirmation email, and can cancel. The owner sees all bookings
in a dashboard. 2 developers, 8 weeks to launch.
```

---

## Downloads After Pipeline

| File | Contents |
|------|----------|
| `blueprint.docx` | Formatted Word document — all 8 sections |
| `blueprint.md` | Markdown version of the full blueprint |
| `starter-code.zip` | Working project scaffold (Express API, React, PostgreSQL, Docker) |
| `architecture-diagram.svg` | Visual system architecture diagram |

---

## License

MIT License — © 2026 Baisil Geevarghese

---

*Built by [Baisil Geevarghese](https://github.com/BaisilG) for the Microsoft Agents League Hackathon 2026 — Reasoning Agents Track*
