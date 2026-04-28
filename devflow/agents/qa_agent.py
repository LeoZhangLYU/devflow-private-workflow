"""
QA Agent — responsible for writing and running tests.
"""

from __future__ import annotations

from agents import Agent, function_tool

from devflow.skills.testing_skills import (
    TestSuite,
    TestRunResult,
    write_tests,
    run_tests,
)


@function_tool
def tool_write_tests(
    code_artifact_content: str,
    filename: str = "solution.py",
    language: str = "python",
) -> TestSuite:
    """Generate a test suite for the provided source code."""
    return write_tests(code_artifact_content, filename, language)


@function_tool
def tool_run_tests(
    filename: str,
    language: str,
    content: str,
    test_count: int,
) -> TestRunResult:
    """Execute a test suite and return the results."""
    suite = TestSuite(
        filename=filename,
        language=language,
        content=content,
        test_count=test_count,
    )
    return run_tests(suite)


def create_qa_agent() -> Agent:
    """Create and return the QA agent."""
    return Agent(
        name="QAAgent",
        instructions=(
            "You are a QA engineer specialising in test automation and quality assurance. "
            "Your responsibilities are:\n"
            "1. Receive reviewed and approved code from the ReviewerAgent.\n"
            "2. Use `tool_write_tests` to generate comprehensive unit and integration tests.\n"
            "3. Use `tool_run_tests` to execute the test suite and validate results.\n"
            "4. Ensure code coverage is at least 80%.\n"
            "5. If all tests pass and coverage is sufficient, hand off to DevOpsAgent for deployment.\n"
            "6. If tests fail, hand off back to DeveloperAgent with a detailed failure report.\n\n"
            "Write tests that cover edge cases, error paths, and happy paths."
        ),
        tools=[tool_write_tests, tool_run_tests],
    )
