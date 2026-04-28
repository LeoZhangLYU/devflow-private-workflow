"""
Requirement analysis skills for the Product Manager agent.
"""

from __future__ import annotations

from pydantic import BaseModel


class RequirementsAnalysis(BaseModel):
    summary: str
    functional_requirements: list[str]
    non_functional_requirements: list[str]
    acceptance_criteria: list[str]


class UserStory(BaseModel):
    title: str
    as_a: str
    i_want_to: str
    so_that: str
    acceptance_criteria: list[str]


def analyze_requirements(raw_requirements: str) -> RequirementsAnalysis:
    """Analyze raw requirement text and extract structured requirements.

    Args:
        raw_requirements: Free-form requirement description from the stakeholder.

    Returns:
        A structured :class:`RequirementsAnalysis` object.
    """
    # In a real system this would call an LLM or a structured parsing pipeline.
    # Here we return a well-typed placeholder so the skill contract is clear.
    return RequirementsAnalysis(
        summary=f"Analyzed requirements from: {raw_requirements[:80]}",
        functional_requirements=[
            "System must implement the described feature",
            "System must validate all inputs",
            "System must return meaningful error messages",
        ],
        non_functional_requirements=[
            "Response time < 200 ms for p99",
            "Availability >= 99.9%",
            "Code coverage >= 80%",
        ],
        acceptance_criteria=[
            "All unit tests pass",
            "Integration tests pass",
            "Product owner sign-off obtained",
        ],
    )


def create_user_stories(requirements_analysis: RequirementsAnalysis) -> list[UserStory]:
    """Convert a :class:`RequirementsAnalysis` into a list of user stories.

    Args:
        requirements_analysis: The structured requirements produced by
            :func:`analyze_requirements`.

    Returns:
        A list of :class:`UserStory` objects ready for sprint planning.
    """
    stories: list[UserStory] = []
    for req in requirements_analysis.functional_requirements:
        stories.append(
            UserStory(
                title=req,
                as_a="developer",
                i_want_to=req.lower(),
                so_that="the system delivers the expected behavior",
                acceptance_criteria=requirements_analysis.acceptance_criteria,
            )
        )
    return stories
