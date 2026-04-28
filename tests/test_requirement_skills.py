"""Tests for requirement skills."""

import pytest

from devflow.skills.requirement_skills import (
    RequirementsAnalysis,
    UserStory,
    analyze_requirements,
    create_user_stories,
)


def test_analyze_requirements_returns_analysis():
    result = analyze_requirements("Add user login with OAuth2")
    assert isinstance(result, RequirementsAnalysis)
    assert result.summary
    assert len(result.functional_requirements) > 0
    assert len(result.non_functional_requirements) > 0
    assert len(result.acceptance_criteria) > 0


def test_analyze_requirements_includes_input_in_summary():
    raw = "Build a payment processing module"
    result = analyze_requirements(raw)
    assert raw[:40] in result.summary


def test_create_user_stories_produces_one_story_per_requirement():
    analysis = RequirementsAnalysis(
        summary="Test",
        functional_requirements=["Feature A", "Feature B", "Feature C"],
        non_functional_requirements=["Perf"],
        acceptance_criteria=["Tests pass"],
    )
    stories = create_user_stories(analysis)
    assert len(stories) == 3
    assert all(isinstance(s, UserStory) for s in stories)


def test_user_story_has_all_fields():
    analysis = RequirementsAnalysis(
        summary="s",
        functional_requirements=["Do X"],
        non_functional_requirements=[],
        acceptance_criteria=["AC1"],
    )
    story = create_user_stories(analysis)[0]
    assert story.title == "Do X"
    assert story.as_a
    assert story.i_want_to
    assert story.so_that
    assert story.acceptance_criteria == ["AC1"]
