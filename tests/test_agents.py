"""Tests for agent creation — verifies agents are correctly configured."""

import pytest
from agents import Agent

from devflow.agents.requirements_agent import create_requirements_agent
from devflow.agents.developer_agent import create_developer_agent
from devflow.agents.reviewer_agent import create_reviewer_agent
from devflow.agents.qa_agent import create_qa_agent
from devflow.agents.devops_agent import create_devops_agent
from devflow.agents.orchestrator import create_orchestrator_agent


def test_requirements_agent_created():
    agent = create_requirements_agent()
    assert isinstance(agent, Agent)
    assert agent.name == "RequirementsAgent"
    assert len(agent.tools) == 2


def test_developer_agent_created():
    agent = create_developer_agent()
    assert isinstance(agent, Agent)
    assert agent.name == "DeveloperAgent"
    assert len(agent.tools) == 2


def test_reviewer_agent_created():
    agent = create_reviewer_agent()
    assert isinstance(agent, Agent)
    assert agent.name == "ReviewerAgent"
    assert len(agent.tools) == 2


def test_qa_agent_created():
    agent = create_qa_agent()
    assert isinstance(agent, Agent)
    assert agent.name == "QAAgent"
    assert len(agent.tools) == 2


def test_devops_agent_created():
    agent = create_devops_agent()
    assert isinstance(agent, Agent)
    assert agent.name == "DevOpsAgent"
    assert len(agent.tools) == 2


def test_orchestrator_has_all_handoffs():
    agent = create_orchestrator_agent()
    assert isinstance(agent, Agent)
    assert agent.name == "OrchestratorAgent"
    assert len(agent.handoffs) == 5


def test_orchestrator_handoff_targets():
    agent = create_orchestrator_agent()
    handoff_names = {h.agent_name for h in agent.handoffs}
    assert handoff_names == {
        "RequirementsAgent",
        "DeveloperAgent",
        "ReviewerAgent",
        "QAAgent",
        "DevOpsAgent",
    }
