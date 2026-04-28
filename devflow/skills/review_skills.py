"""
Code review skills for the Code Reviewer agent.
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel


class Severity(str, Enum):
    critical = "critical"
    major = "major"
    minor = "minor"
    suggestion = "suggestion"


class ReviewComment(BaseModel):
    file: str
    line: int | None
    severity: Severity
    message: str


class ReviewResult(BaseModel):
    approved: bool
    score: int  # 0-100
    comments: list[ReviewComment]
    summary: str


class StyleIssue(BaseModel):
    file: str
    line: int | None
    rule: str
    message: str


def review_code(code_content: str, filename: str = "code.py") -> ReviewResult:
    """Perform a thorough code review on the provided source code.

    Args:
        code_content: The source code to review.
        filename: The name of the file being reviewed (used in comments).

    Returns:
        A :class:`ReviewResult` summarising the review outcome.
    """
    comments: list[ReviewComment] = []

    if "TODO" in code_content:
        comments.append(
            ReviewComment(
                file=filename,
                line=None,
                severity=Severity.minor,
                message="Unresolved TODO comment found — please address before merging.",
            )
        )

    if "pass" in code_content:
        comments.append(
            ReviewComment(
                file=filename,
                line=None,
                severity=Severity.major,
                message="Bare `pass` statement detected — function body is not implemented.",
            )
        )

    approved = not any(c.severity in (Severity.critical, Severity.major) for c in comments)
    score = max(0, 100 - len(comments) * 10)

    return ReviewResult(
        approved=approved,
        score=score,
        comments=comments,
        summary=(
            "Code review passed with suggestions."
            if approved
            else "Code review failed — please address all major/critical issues."
        ),
    )


def check_code_style(code_content: str, language: str = "python") -> list[StyleIssue]:
    """Check code style and formatting conventions.

    Args:
        code_content: The source code to check.
        language: Programming language for style rule selection.

    Returns:
        A list of :class:`StyleIssue` objects describing style violations.
    """
    issues: list[StyleIssue] = []

    if language.lower() == "python":
        lines = code_content.splitlines()
        for i, line in enumerate(lines, start=1):
            if len(line) > 120:
                issues.append(
                    StyleIssue(
                        file="code.py",
                        line=i,
                        rule="E501",
                        message=f"Line too long ({len(line)} > 120 characters).",
                    )
                )

    return issues
