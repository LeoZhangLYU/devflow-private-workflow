"""
Developer Agent — responsible for writing and searching code.
"""

from __future__ import annotations

from agents import Agent, function_tool

from devflow.skills.development_skills import (
    CodeArtifact,
    CodebaseSearchResult,
    write_code,
    search_codebase,
)


@function_tool
def tool_write_code(task_description: str, language: str = "python") -> CodeArtifact:
    """Generate source code for the given task."""
    return write_code(task_description, language)


@function_tool
def tool_search_codebase(query: str, file_pattern: str = "**/*.py") -> CodebaseSearchResult:
    """Search the codebase for relevant files or symbols."""
    return search_codebase(query, file_pattern)


def create_developer_agent() -> Agent:
    """Create and return the Developer agent."""
    return Agent(
        name="DeveloperAgent",
        instructions=(
            "You are a senior software engineer with expertise in multiple programming languages. "
            "Your responsibilities are:\n"
            "1. Read the requirements and user stories passed to you.\n"
            "2. Use `tool_search_codebase` to understand the existing codebase structure before writing new code.\n"
            "3. Use `tool_write_code` to implement the required feature with clean, well-documented code.\n"
            "4. Follow SOLID principles, write self-documenting code, and add type hints.\n"
            "5. Hand off the produced code artifact to the ReviewerAgent for code review.\n\n"
            "Always explain your design decisions before writing code."
        ),
        tools=[tool_write_code, tool_search_codebase],
    )
