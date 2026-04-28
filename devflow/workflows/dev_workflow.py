"""
Main entry point for the software development workflow.

Usage::

    import asyncio
    from devflow.workflows.dev_workflow import run_dev_workflow

    result = asyncio.run(run_dev_workflow("Add a user authentication feature"))
    print(result)
"""

from __future__ import annotations

import asyncio

from agents import Runner

from devflow.agents.orchestrator import create_orchestrator_agent


async def run_dev_workflow(user_request: str) -> str:
    """Run the full software development workflow for a given user request.

    The function creates the orchestrator agent (which internally wires all
    specialised agents and their handoffs) and then streams the request
    through the multi-agent pipeline.

    Args:
        user_request: A natural-language description of the feature or task
            to implement (e.g. ``"Add OAuth2 login support"``).

    Returns:
        The final text response produced by the agent pipeline.

    Example::

        result = await run_dev_workflow("Build a REST API endpoint for user profiles")
        print(result)
    """
    orchestrator = create_orchestrator_agent()
    result = await Runner.run(orchestrator, input=user_request)
    return result.final_output


def main() -> None:
    """CLI entry point — run a sample software development workflow."""
    sample_request = (
        "Build a REST API endpoint that accepts a JSON body with "
        "'username' and 'email' fields, persists the data to a PostgreSQL "
        "database, and returns the created user object with a 201 status code."
    )
    print("=" * 60)
    print("软件开发工作流 — Software Development Workflow")
    print("=" * 60)
    print(f"\nUser request:\n  {sample_request}\n")
    print("Starting workflow...\n")

    result = asyncio.run(run_dev_workflow(sample_request))

    print("\nWorkflow result:")
    print("-" * 60)
    print(result)


if __name__ == "__main__":
    main()
