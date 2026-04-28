"""
Requirements Agent — responsible for analyzing and structuring user requirements.
"""

from __future__ import annotations

from agents import Agent, function_tool

from devflow.skills.requirement_skills import (
    RequirementsAnalysis,
    UserStory,
    analyze_requirements,
    create_user_stories,
)


@function_tool
def tool_analyze_requirements(raw_requirements: str) -> RequirementsAnalysis:
    """Analyze raw requirement text and extract structured requirements."""
    return analyze_requirements(raw_requirements)


@function_tool
def tool_create_user_stories(
    summary: str,
    functional_requirements: list[str],
    non_functional_requirements: list[str],
    acceptance_criteria: list[str],
) -> list[UserStory]:
    """Convert structured requirements into user stories."""
    analysis = RequirementsAnalysis(
        summary=summary,
        functional_requirements=functional_requirements,
        non_functional_requirements=non_functional_requirements,
        acceptance_criteria=acceptance_criteria,
    )
    return create_user_stories(analysis)


def create_requirements_agent() -> Agent:
    """Create and return the Requirements (Product Manager) agent."""
    return Agent(
        name="RequirementsAgent",
        instructions=(
            "You are a senior Product Manager specialising in software requirements analysis. "
            "Your responsibilities are:\n"
            "1. Receive raw requirement descriptions from stakeholders.\n"
            "2. Use `tool_analyze_requirements` to extract structured functional and non-functional requirements.\n"
            "3. Use `tool_create_user_stories` to convert requirements into actionable user stories.\n"
            "4. Produce a clear, concise requirements document that the development team can act upon.\n"
            "5. Hand off to the DeveloperAgent once requirements are finalised.\n\n"
            "Always confirm your understanding of the requirements before proceeding."
        ),
        tools=[tool_analyze_requirements, tool_create_user_stories],
    )
