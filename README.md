# devflow-private-workflow
构建一个软件开发工作流，包含Agent、skill、handoff等配置

## 架构概览

```
devflow/
├── skills/                    # 技能模块（工具函数）
│   ├── requirement_skills.py  # 需求分析技能
│   ├── development_skills.py  # 代码编写技能
│   ├── review_skills.py       # 代码审查技能
│   ├── testing_skills.py      # 测试技能
│   └── devops_skills.py       # DevOps 技能（PR、部署）
├── agents/                    # Agent 定义
│   ├── orchestrator.py        # 编排 Agent（含 handoff 配置）
│   ├── requirements_agent.py  # 需求分析 Agent
│   ├── developer_agent.py     # 开发 Agent
│   ├── reviewer_agent.py      # 代码审查 Agent
│   ├── qa_agent.py            # QA 测试 Agent
│   └── devops_agent.py        # DevOps Agent
└── workflows/
    └── dev_workflow.py        # 主工作流入口
tests/                         # 单元测试
```

## 工作流

```
用户需求
   │
   ▼
OrchestratorAgent        ← 编排所有 handoff
   │  handoff
   ▼
RequirementsAgent        → 分析需求，生成用户故事
   │  handoff
   ▼
DeveloperAgent           → 搜索代码库，编写代码
   │  handoff
   ▼
ReviewerAgent            → 代码审查 & 风格检查
   │  handoff (approved)
   ▼
QAAgent                  → 编写测试，执行测试，检查覆盖率
   │  handoff (pass)
   ▼
DevOpsAgent              → 创建 PR，部署到 staging / production
```

## 快速开始

```bash
# 安装依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 运行示例工作流（需要 OPENAI_API_KEY）
python -m devflow.workflows.dev_workflow
```

## Agent 与 Skill 对应关系

| Agent | Skills |
|-------|--------|
| RequirementsAgent | `analyze_requirements`, `create_user_stories` |
| DeveloperAgent | `write_code`, `search_codebase` |
| ReviewerAgent | `review_code`, `check_code_style` |
| QAAgent | `write_tests`, `run_tests` |
| DevOpsAgent | `create_pull_request`, `deploy_to_environment` |

## Handoff 配置

OrchestratorAgent 通过 `handoff()` 将任务路由到各专业 Agent：

```python
Agent(
    name="OrchestratorAgent",
    handoffs=[
        handoff(requirements_agent),
        handoff(developer_agent),
        handoff(reviewer_agent),
        handoff(qa_agent),
        handoff(devops_agent),
    ],
)
```
