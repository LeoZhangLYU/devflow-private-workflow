"""Tests for testing skills."""

import pytest

from devflow.skills.testing_skills import (
    TestSuite,
    TestRunResult,
    write_tests,
    run_tests,
)

SAMPLE_CODE = (
    "def main():\n"
    "    pass\n"
)


def test_write_tests_returns_test_suite():
    result = write_tests(SAMPLE_CODE, "solution.py", "python")
    assert isinstance(result, TestSuite)
    assert result.filename == "test_solution.py"
    assert result.language == "python"
    assert result.test_count > 0
    assert "def test_" in result.content


def test_run_tests_all_pass():
    suite = write_tests(SAMPLE_CODE, "solution.py")
    result = run_tests(suite)
    assert isinstance(result, TestRunResult)
    assert result.success is True
    assert result.passed == suite.test_count
    assert result.failed == 0
    assert result.errors == 0


def test_run_tests_coverage_above_threshold():
    suite = write_tests(SAMPLE_CODE, "solution.py")
    result = run_tests(suite)
    assert result.coverage_percent >= 80.0


def test_run_tests_output_contains_result():
    suite = write_tests(SAMPLE_CODE, "solution.py")
    result = run_tests(suite)
    assert "OK" in result.output or "passed" in result.output.lower()
