import asyncio
import os
import tempfile
import chainlit as cl
from pipeline.orchestrator import STEPS, PipelineResult
from demo_data import (
    DEMO_INPUT, DEMO_PROBLEM_STATEMENT, DEMO_REQUIREMENTS, DEMO_STAKEHOLDERS,
    DEMO_ARCHITECTURE, DEMO_DB_SCHEMA, DEMO_ROADMAP, DEMO_TASKS, DEMO_DELIVERY_PLAN
)
from exporters.markdown_exporter import export
from exporters.docx_exporter import export_docx
from generators.diagram_generator import generate_mermaid, generate_svg_diagram
from generators.code_scaffolder import generate_scaffold
from generators.github_creator import create_github_repo
import agents.step1_problem_analyzer as step1
import agents.step2_requirements_extractor as step2
import agents.step3_stakeholder_mapper as step3
import agents.step4_architecture_designer as step4
import agents.step5_db_schema_designer as step5
import agents.step6_roadmap_generator as step6
import agents.step7_task_generator as step7
import agents.step8_delivery_planner as step8

STEP_ICONS = ["🔍", "📋", "👥", "🏗️", "🗄️", "🗺️", "✅", "🚀"]


@cl.on_chat_start
async def on_chat_start():
    await cl.Message(
        content=(
            "# 🏗️ Agent Architect\n"
            "**Powered by Azure AI Foundry · Phi-4 Reasoning Model**\n\n"
            "---\n\n"
            "Paste any business idea, meeting notes, or requirements.\n"
            "I run it through **8 specialist AI agents** — each building on the last — and deliver:\n\n"
            "- ✅ Problem statement, requirements, stakeholder map\n"
            "- ✅ System architecture + **live visual diagram**\n"
            "- ✅ Database schema, roadmap, sprint tasks, delivery plan\n"
            "- ✅ **Downloadable starter code** (real files, ready to run)\n"
            "- ✅ **One-click GitHub repo** creation\n"
            "- ✅ Word document + Markdown export\n\n"
            "---\n"
            "💡 **Try this:**\n"
            "> *We want to build an app for restaurants. Customers book a table online, "
            "get a confirmation email, and can cancel. The owner sees all bookings in a dashboard. "
            "2 developers, 8 weeks to launch.*"
        )
    ).send()


async def run_demo():
    demo_steps = [
        (STEP_ICONS[0], "Problem Analyzer", DEMO_PROBLEM_STATEMENT),
        (STEP_ICONS[1], "Requirements Extractor", DEMO_REQUIREMENTS),
        (STEP_ICONS[2], "Stakeholder Mapper", DEMO_STAKEHOLDERS),
        (STEP_ICONS[3], "Architecture Designer", DEMO_ARCHITECTURE),
        (STEP_ICONS[4], "DB Schema Designer", DEMO_DB_SCHEMA),
        (STEP_ICONS[5], "Roadmap Generator", DEMO_ROADMAP),
        (STEP_ICONS[6], "Task Generator", DEMO_TASKS),
        (STEP_ICONS[7], "Delivery Planner", DEMO_DELIVERY_PLAN),
    ]

    await cl.Message(
        content="**Demo mode — running all 8 agents with restaurant booking example.**\n\n_(Showing pre-generated output so you can see the full pipeline instantly)_"
    ).send()

    result = PipelineResult(
        problem_statement=DEMO_PROBLEM_STATEMENT,
        requirements=DEMO_REQUIREMENTS,
        stakeholders=DEMO_STAKEHOLDERS,
        architecture=DEMO_ARCHITECTURE,
        db_schema=DEMO_DB_SCHEMA,
        roadmap=DEMO_ROADMAP,
        tasks=DEMO_TASKS,
        delivery_plan=DEMO_DELIVERY_PLAN,
    )

    for icon, name, output in demo_steps:
        async with cl.Step(name=f"{icon} {name}") as step:
            step.output = "_Reasoning..._"
            await asyncio.sleep(1.5)
            step.output = output
        if name == "Architecture Designer":
            svg_path = generate_svg_diagram(DEMO_ARCHITECTURE, "Restaurant Booking App")
            await cl.Message(
                content="### 📊 System Architecture Diagram",
                elements=[cl.Image(name="architecture_diagram.svg", path=svg_path, display="inline")]
            ).send()
        await asyncio.sleep(0.5)

    # Generate exports
    async with cl.Step(name="📦 Generating starter code & exports") as step:
        step.output = "Building files..."
        await asyncio.sleep(1)
        docx_path = await asyncio.to_thread(export_docx, result, DEMO_INPUT)
        md_content = export(result, DEMO_INPUT)
        md_tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".md", mode="w", encoding="utf-8")
        md_tmp.write(md_content)
        md_tmp.close()
        zip_path = await asyncio.to_thread(generate_scaffold, DEMO_ARCHITECTURE, DEMO_REQUIREMENTS, "Restaurant Booking App")
        svg_dl_path = generate_svg_diagram(DEMO_ARCHITECTURE, "Restaurant Booking App")
        step.output = "All exports ready."

    elements = [
        cl.File(name="blueprint.docx", path=docx_path, mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
        cl.File(name="blueprint.md", path=md_tmp.name, mime="text/markdown"),
        cl.File(name="starter-code.zip", path=zip_path, mime="application/zip"),
        cl.File(name="architecture-diagram.svg", path=svg_dl_path, mime="image/svg+xml"),
    ]

    await cl.Message(
        content=(
            "---\n"
            "## ✅ Blueprint Complete\n\n"
            "All 8 specialist agents finished. Here's everything you need to start building:\n\n"
            "| | |\n"
            "|---|---|\n"
            "| **Agents run** | 8 specialist reasoning agents |\n"
            "| **Powered by** | Azure AI Foundry · Phi-4-mini-instruct |\n"
            "| **Outputs** | Blueprint · Architecture Diagram · Starter Code · Word Doc |\n\n"
            "📥 **Download your files:**"
        ),
        elements=elements,
    ).send()


@cl.on_message
async def on_message(message: cl.Message):
    raw_input = message.content.strip()

    if not raw_input:
        await cl.Message(content="Please describe your idea or paste your requirements.").send()
        return

    if raw_input.lower() == "demo" or "restaurant" in raw_input.lower() and "book" in raw_input.lower():
        await run_demo()
        return

    # Extract a project name from first few words
    words = raw_input.split()
    project_name = " ".join(words[:6]).rstrip(".,") if len(words) >= 3 else "My Project"

    await cl.Message(
        content=(
            "**Pipeline started.** Running 8 specialist reasoning agents.\n\n"
            "_(Takes 8–10 minutes due to Azure rate limits — each agent thinks deeply and passes results to the next)_"
        )
    ).send()

    result = PipelineResult()

    async def run_step(icon, index, name, coro):
        async with cl.Step(name=f"{icon} {name}") as step:
            step.output = f"_Agent {index+1} of 8 is reasoning..._"
            output = await coro
            step.output = output
        return output

    try:
        result.problem_statement = await run_step(
            STEP_ICONS[0], 0, "Problem Analyzer",
            asyncio.to_thread(step1.run, raw_input)
        )

        await asyncio.sleep(62)
        result.requirements = await run_step(
            STEP_ICONS[1], 1, "Requirements Extractor",
            asyncio.to_thread(step2.run, raw_input, result.problem_statement)
        )

        await asyncio.sleep(62)
        result.stakeholders = await run_step(
            STEP_ICONS[2], 2, "Stakeholder Mapper",
            asyncio.to_thread(step3.run, result.problem_statement, result.requirements)
        )

        await asyncio.sleep(62)
        result.architecture = await run_step(
            STEP_ICONS[3], 3, "Architecture Designer",
            asyncio.to_thread(step4.run, result.problem_statement, result.requirements, result.stakeholders)
        )

        # Visual architecture diagram — no extra API call needed
        svg_path = generate_svg_diagram(result.architecture, project_name)
        await cl.Message(
            content="### 📊 System Architecture Diagram",
            elements=[cl.Image(name="architecture_diagram.svg", path=svg_path, display="inline")]
        ).send()

        await asyncio.sleep(62)
        result.db_schema = await run_step(
            STEP_ICONS[4], 4, "DB Schema Designer",
            asyncio.to_thread(step5.run, result.requirements, result.architecture)
        )

        await asyncio.sleep(62)
        result.roadmap = await run_step(
            STEP_ICONS[5], 5, "Roadmap Generator",
            asyncio.to_thread(step6.run, result.requirements, result.architecture, result.problem_statement)
        )

        await asyncio.sleep(62)
        result.tasks = await run_step(
            STEP_ICONS[6], 6, "Task Generator",
            asyncio.to_thread(step7.run, result.roadmap, result.architecture, result.requirements)
        )

        await asyncio.sleep(62)
        result.delivery_plan = await run_step(
            STEP_ICONS[7], 7, "Delivery Planner",
            asyncio.to_thread(step8.run, result.problem_statement, result.requirements, result.roadmap, result.tasks)
        )

    except Exception as e:
        await cl.Message(
            content=f"❌ **Pipeline error:** {str(e)}\n\nCheck your Azure credentials in `.env`."
        ).send()
        return

    # Generate all exports
    async with cl.Step(name="📦 Generating starter code & exports") as step:
        step.output = "Building scaffold, Word doc, and Markdown..."

        # Word doc
        docx_path = await asyncio.to_thread(export_docx, result, raw_input)

        # Markdown
        md_content = export(result, raw_input)
        md_tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".md", mode="w", encoding="utf-8")
        md_tmp.write(md_content)
        md_tmp.close()

        # Starter code zip
        zip_path = await asyncio.to_thread(generate_scaffold, result.architecture, result.requirements, project_name)

        # Architecture diagram as downloadable file
        svg_dl_path = generate_svg_diagram(result.architecture, project_name)

        step.output = "All exports ready."

    elements = [
        cl.File(name="blueprint.docx", path=docx_path, mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
        cl.File(name="blueprint.md", path=md_tmp.name, mime="text/markdown"),
        cl.File(name="starter-code.zip", path=zip_path, mime="application/zip"),
        cl.File(name="architecture-diagram.svg", path=svg_dl_path, mime="image/svg+xml"),
    ]

    await cl.Message(
        content=(
            "---\n"
            "## ✅ Blueprint Complete\n\n"
            "All 8 agents finished. Here's everything you need to start building:\n\n"
            "| | |\n"
            "|---|---|\n"
            "| **Agents run** | 8 specialist reasoning agents |\n"
            "| **Powered by** | Azure AI Foundry · Phi-4-mini-instruct |\n"
            "| **Outputs** | Blueprint · Diagram · Code · Word doc |\n\n"
            "📥 **Download your files:**"
        ),
        elements=elements,
    ).send()

    # GitHub repo creation (optional — only if GITHUB_TOKEN is set)
    github_token = os.getenv("GITHUB_TOKEN")
    if github_token:
        async with cl.Step(name="🐙 Creating GitHub Repository") as step:
            step.output = "Pushing starter code to GitHub..."
            try:
                repo_url = await asyncio.to_thread(create_github_repo, zip_path, project_name)
                step.output = f"Repository created: {repo_url}"
                await cl.Message(
                    content=f"🐙 **GitHub repo created!**\n\n[{repo_url}]({repo_url})\n\nYour starter code is live and ready to clone."
                ).send()
            except Exception as e:
                step.output = f"GitHub push skipped: {str(e)}"
    else:
        await cl.Message(
            content=(
                "💡 **Want a GitHub repo auto-created?**\n\n"
                "Add your GitHub personal access token to `.env`:\n"
                "```\nGITHUB_TOKEN=ghp_your_token_here\n```\n"
                "Then re-run — Agent Architect will create and push the repo automatically."
            )
        ).send()
