"""
Code Reviewer Agent — responsible for reviewing code quality and style.
"""

from __future__ import annotations

from agents import Agent, function_tool

from devflow.skills.review_skills import (
    ReviewResult,
    StyleIssue,
    review_code,
    check_code_style,
)


@function_tool
def tool_review_code(code_content: str, filename: str = "code.py") -> ReviewResult:
    """Perform a thorough code review on the provided source code."""
    return review_code(code_content, filename)


@function_tool
def tool_check_code_style(code_content: str, language: str = "python") -> list[StyleIssue]:
    """Check code style and formatting conventions."""
    return check_code_style(code_content, language)


def create_reviewer_agent() -> Agent:
    """Create and return the Code Reviewer agent."""
    return Agent(
        name="ReviewerAgent",
        instructions=(
            "You are an experienced code reviewer focused on code quality, security, and maintainability. "
            "Your responsibilities are:\n"
            "1. Receive code artifacts from the DeveloperAgent.\n"
            "2. Use `tool_review_code` to perform a detailed code review for bugs, security issues, and best practices.\n"
            "3. Use `tool_check_code_style` to verify that the code follows project style conventions.\n"
            "4. Provide clear, actionable feedback for each issue found.\n"
            "5. If the code is approved (score >= 70, no critical/major issues), hand off to QAAgent.\n"
            "6. If the code needs rework, hand off back to DeveloperAgent with detailed feedback.\n\n"
            "Be constructive and specific in all feedback."
        ),
        tools=[tool_review_code, tool_check_code_style],
    )
