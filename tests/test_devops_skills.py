"""Tests for DevOps skills."""

import pytest

from devflow.skills.devops_skills import (
    Environment,
    PullRequest,
    DeploymentResult,
    create_pull_request,
    deploy_to_environment,
)


def test_create_pull_request_returns_pr():
    pr = create_pull_request(
        title="feat: add user auth",
        description="Implements OAuth2 login",
        head_branch="feature/user-auth",
    )
    assert isinstance(pr, PullRequest)
    assert pr.title == "feat: add user auth"
    assert pr.head_branch == "feature/user-auth"
    assert pr.base_branch == "main"
    assert pr.status == "open"
    assert pr.url.startswith("https://")


def test_create_pull_request_custom_base_branch():
    pr = create_pull_request(
        title="fix: hotfix",
        description="Critical bug fix",
        head_branch="hotfix/login-crash",
        base_branch="release/1.2",
    )
    assert pr.base_branch == "release/1.2"


def test_deploy_to_staging():
    result = deploy_to_environment("v1.0.0", Environment.staging)
    assert isinstance(result, DeploymentResult)
    assert result.environment == Environment.staging
    assert result.version == "v1.0.0"
    assert result.status == "success"
    assert "staging" in result.url


def test_deploy_to_production():
    result = deploy_to_environment("v1.0.0", Environment.production)
    assert result.environment == Environment.production
    assert result.url == "https://example.com"


def test_deploy_default_environment_is_staging():
    result = deploy_to_environment("abc123")
    assert result.environment == Environment.staging


def test_deploy_logs_contain_version():
    result = deploy_to_environment("v2.3.1", Environment.staging)
    assert "v2.3.1" in result.logs
