"""Tests for review skills."""

import pytest

from devflow.skills.review_skills import (
    ReviewResult,
    Severity,
    StyleIssue,
    review_code,
    check_code_style,
)


CLEAN_CODE = (
    "def add(a: int, b: int) -> int:\n"
    "    \"\"\"Return the sum of a and b.\"\"\"\n"
    "    return a + b\n"
)

CODE_WITH_TODO = CLEAN_CODE + "\n# TODO: add more tests\n"
CODE_WITH_PASS = "def stub():\n    pass\n"


def test_review_clean_code_is_approved():
    result = review_code(CLEAN_CODE, "add.py")
    assert isinstance(result, ReviewResult)
    assert result.approved is True
    assert result.score == 100
    assert result.comments == []


def test_review_code_with_todo_adds_comment():
    result = review_code(CODE_WITH_TODO, "add.py")
    assert any("TODO" in c.message for c in result.comments)
    assert any(c.severity == Severity.minor for c in result.comments)


def test_review_code_with_pass_is_not_approved():
    result = review_code(CODE_WITH_PASS, "stub.py")
    assert result.approved is False
    assert any(c.severity == Severity.major for c in result.comments)


def test_check_code_style_no_issues_for_short_lines():
    issues = check_code_style(CLEAN_CODE, "python")
    assert issues == []


def test_check_code_style_detects_long_lines():
    long_line = "x = " + "a" * 120 + "\n"
    issues = check_code_style(long_line, "python")
    assert len(issues) >= 1
    assert isinstance(issues[0], StyleIssue)
    assert issues[0].rule == "E501"


def test_check_code_style_non_python_returns_no_issues():
    # Style checking for non-Python languages is a no-op in the current implementation
    issues = check_code_style("const x = 1;", "javascript")
    assert issues == []
