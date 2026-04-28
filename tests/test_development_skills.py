"""Tests for development skills."""

import pytest

from devflow.skills.development_skills import (
    CodeArtifact,
    CodebaseSearchResult,
    write_code,
    search_codebase,
)


def test_write_code_returns_artifact():
    result = write_code("Implement user authentication", "python")
    assert isinstance(result, CodeArtifact)
    assert result.filename == "solution.py"
    assert result.language == "python"
    assert result.content
    assert "authentication" in result.description.lower()


def test_write_code_uses_language_extension():
    result = write_code("Hello world", "typescript")
    assert result.filename == "solution.ts"
    assert result.language == "typescript"


def test_write_code_unknown_language_uses_extension():
    result = write_code("Some task", "rust")
    assert result.filename == "solution.rust"


def test_search_codebase_returns_result():
    result = search_codebase("UserService")
    assert isinstance(result, CodebaseSearchResult)
    assert result.query == "UserService"
    assert len(result.matches) > 0


def test_search_codebase_matches_contain_query():
    result = search_codebase("payment")
    assert all("payment" in m.lower() for m in result.matches)
