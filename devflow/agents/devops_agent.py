"""
DevOps Agent — responsible for creating PRs and deploying code.
"""

from __future__ import annotations

from agents import Agent, function_tool

from devflow.skills.devops_skills import (
    Environment,
    PullRequest,
    DeploymentResult,
    create_pull_request,
    deploy_to_environment,
)


@function_tool
def tool_create_pull_request(
    title: str,
    description: str,
    head_branch: str,
    base_branch: str = "main",
) -> PullRequest:
    """Create a pull request for the completed feature."""
    return create_pull_request(title, description, head_branch, base_branch)


@function_tool
def tool_deploy_to_environment(
    artifact_version: str,
    environment: str = "staging",
) -> DeploymentResult:
    """Deploy a versioned artifact to the specified environment."""
    env = Environment(environment)
    return deploy_to_environment(artifact_version, env)


def create_devops_agent() -> Agent:
    """Create and return the DevOps agent."""
    return Agent(
        name="DevOpsAgent",
        instructions=(
            "You are a DevOps engineer responsible for CI/CD and deployment pipelines. "
            "Your responsibilities are:\n"
            "1. Receive passing test results from the QAAgent.\n"
            "2. Use `tool_create_pull_request` to open a PR with the new feature branch.\n"
            "3. Use `tool_deploy_to_environment` to deploy the artifact first to staging, "
            "then to production after staging validation.\n"
            "4. Report the deployment URL and status back to the orchestrator.\n"
            "5. Rollback immediately if any deployment step fails.\n\n"
            "Always deploy to staging before production. Never skip staging validation."
        ),
        tools=[tool_create_pull_request, tool_deploy_to_environment],
    )
