"""
Orchestrator Agent — routes tasks to specialised agents and manages the
overall software development workflow via handoffs.
"""

from __future__ import annotations

from agents import Agent, handoff

from devflow.agents.requirements_agent import create_requirements_agent
from devflow.agents.developer_agent import create_developer_agent
from devflow.agents.reviewer_agent import create_reviewer_agent
from devflow.agents.qa_agent import create_qa_agent
from devflow.agents.devops_agent import create_devops_agent


def create_orchestrator_agent() -> Agent:
    """Create the Orchestrator agent with all handoff targets configured.

    The orchestrator is the entry point for every user request.  It analyses
    the incoming task and delegates to the appropriate specialised agent:

    * **RequirementsAgent** – when the user provides raw requirements.
    * **DeveloperAgent** – when requirements are ready and code must be written.
    * **ReviewerAgent** – when code must be reviewed.
    * **QAAgent** – when reviewed code must be tested.
    * **DevOpsAgent** – when tested code must be deployed.
    """
    requirements_agent = create_requirements_agent()
    developer_agent = create_developer_agent()
    reviewer_agent = create_reviewer_agent()
    qa_agent = create_qa_agent()
    devops_agent = create_devops_agent()

    return Agent(
        name="OrchestratorAgent",
        instructions=(
            "You are the Orchestrator of a software development workflow. "
            "You coordinate a team of specialised agents to deliver software features end-to-end.\n\n"
            "Workflow stages and handoff rules:\n"
            "1. **Requirements stage** → hand off to `RequirementsAgent` when the user provides "
            "a new feature request or raw requirements.\n"
            "2. **Development stage** → hand off to `DeveloperAgent` once requirements are finalised.\n"
            "3. **Review stage** → hand off to `ReviewerAgent` when the developer produces a code artifact.\n"
            "4. **QA stage** → hand off to `QAAgent` when the reviewer approves the code.\n"
            "5. **DevOps stage** → hand off to `DevOpsAgent` when all tests pass.\n\n"
            "If a stage fails (e.g., code review or tests fail), route back to the appropriate "
            "earlier stage with the failure context attached.\n\n"
            "Always keep the user informed of the current stage and progress."
        ),
        handoffs=[
            handoff(requirements_agent),
            handoff(developer_agent),
            handoff(reviewer_agent),
            handoff(qa_agent),
            handoff(devops_agent),
        ],
    )
