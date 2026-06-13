from dataclasses import dataclass, field
from typing import Callable
import agents.step1_problem_analyzer as step1
import agents.step2_requirements_extractor as step2
import agents.step3_stakeholder_mapper as step3
import agents.step4_architecture_designer as step4
import agents.step5_db_schema_designer as step5
import agents.step6_roadmap_generator as step6
import agents.step7_task_generator as step7
import agents.step8_delivery_planner as step8


@dataclass
class PipelineResult:
    problem_statement: str = ""
    requirements: str = ""
    stakeholders: str = ""
    architecture: str = ""
    db_schema: str = ""
    roadmap: str = ""
    tasks: str = ""
    delivery_plan: str = ""


STEPS = [
    "Problem Analyzer",
    "Requirements Extractor",
    "Stakeholder Mapper",
    "Architecture Designer",
    "DB Schema Designer",
    "Roadmap Generator",
    "Task Generator",
    "Delivery Planner",
]


def run_pipeline(
    raw_input: str,
    on_step_start: Callable[[int, str], None] = None,
    on_step_done: Callable[[int, str, str], None] = None,
) -> PipelineResult:
    result = PipelineResult()

    def notify_start(i):
        if on_step_start:
            on_step_start(i, STEPS[i])

    def notify_done(i, output):
        if on_step_done:
            on_step_done(i, STEPS[i], output)

    # Step 1
    notify_start(0)
    result.problem_statement = step1.run(raw_input)
    notify_done(0, result.problem_statement)

    # Step 2
    notify_start(1)
    result.requirements = step2.run(raw_input, result.problem_statement)
    notify_done(1, result.requirements)

    # Step 3
    notify_start(2)
    result.stakeholders = step3.run(result.problem_statement, result.requirements)
    notify_done(2, result.stakeholders)

    # Step 4
    notify_start(3)
    result.architecture = step4.run(
        result.problem_statement, result.requirements, result.stakeholders
    )
    notify_done(3, result.architecture)

    # Step 5
    notify_start(4)
    result.db_schema = step5.run(result.requirements, result.architecture)
    notify_done(4, result.db_schema)

    # Step 6
    notify_start(5)
    result.roadmap = step6.run(
        result.requirements, result.architecture, result.problem_statement
    )
    notify_done(5, result.roadmap)

    # Step 7
    notify_start(6)
    result.tasks = step7.run(result.roadmap, result.architecture, result.requirements)
    notify_done(6, result.tasks)

    # Step 8
    notify_start(7)
    result.delivery_plan = step8.run(
        result.problem_statement, result.requirements, result.roadmap, result.tasks
    )
    notify_done(7, result.delivery_plan)

    return result
