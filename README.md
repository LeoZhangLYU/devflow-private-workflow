# DevFlow Private Workflow

这是一个可落地的软件开发工作流模板项目，包含以下能力：

- Agent 分工：需求拆解、代码实现、质量评审
- Skill 复用：实现任务与 PR 评审的标准化流程
- Handoff 交接：明确何时从一个 Agent 交给下一个 Agent
- GitHub 私有仓库连接：支持一键创建并绑定 remote

## 目录结构

```text
.github/
  agents/
  skills/
  handoffs/
  workflows/
scripts/
```

## 快速开始

1. 进入项目目录
2. 执行私有仓库连接脚本

```powershell
Set-Location e:\devflow-private-workflow
.\scripts\connect-private-github.ps1 -RepoName devflow-private-workflow
```

3. 推送到 GitHub

```powershell
git add .
git commit -m "chore: initialize dev workflow with agents skills handoffs"
git push -u origin main
```

## 说明

- 该脚本默认创建同名私有仓库，也可以通过参数自定义。
- 需要已安装并登录 GitHub CLI (`gh auth login`)。
  也可以不安装 GitHub CLI，改为在 GitHub 网页手动创建私有仓库后使用 git remote add origin 进行连接。
