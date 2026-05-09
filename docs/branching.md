# 分支策略与 CI 门禁

> 本文档定义版本控制规范和自动化质量门禁，适用于所有入口路径。

---

## 分支体系

| 分支 | 用途 | 生命周期 |
|------|------|----------|
| `main` | 生产就绪代码，始终可发布 | 永久 |
| `test` | staging / 测试环境分支，里程碑验收与发布准备在此进行 | 永久 |
| `dev` | 开发集成分支，功能在此汇聚 | 永久 |
| `feature/<name>` | 单个 feature 的开发分支 | 合并后删除 |
| `bugfix/<name>` | 缺陷修复分支（非紧急，走正常节奏） | 合并后删除 |
| `hotfix/<name>` | 生产热修复分支（紧急，从最新稳定 tag 创建） | 合并后删除 |

## 分支规则

- `feature/*` 和 `bugfix/*` 从 `dev` 创建，合并回 `dev`
- `hotfix/*` 从最新稳定 tag 创建，修复后**同时合并回 `main` 和 `dev`**，在 `main` 上打 tag
- `dev` 验收通过后合并到 `test`，在 `test` 上完成 staging 验证后合并到 `main` 并打 tag，再回合到 `dev`
- `bugfix/*`（`test` 阶段）从 `test` 创建，修复后合并回 `test`；`dev` 的同步由 `test` 在发布第 5 步合并 `main` 后回合 `dev` 时一并完成，bugfix 分支本身不需要单独合并到 `dev`
- `main`、`test`、`dev` 禁止直接推送，必须通过 PR 合并
- 每个 PR 须经架构师审批

## 分支流向图

```
feature/* ──┐
bugfix/*  ──┤──→ dev ──→ test ──→ main (打 tag) ──→ 生产部署
            │              ↑
hotfix/*  ──┴──────────────┘ (同时回合 dev)
```

---

## CI 自动化门禁

每次 PR 提交触发以下检查，全部通过才允许合并：

| 门禁 | 检查内容 | 阻断级别 |
|------|----------|----------|
| **Lint & Format** | 代码风格符合 Constitution 规则 | 硬阻断 |
| **类型检查** | 类型标注正确，无类型错误 | 硬阻断 |
| **单元测试** | 所有既有测试 GREEN | 硬阻断 |
| **覆盖率** | 不低于 Constitution 定义的覆盖率阈值 | 硬阻断 |
| **黑盒回归** | 与本次修改相关的基准测试 GREEN（2.9 范围筛选逻辑） | 硬阻断 |

> **门禁与人工审查的关系**：CI 门禁负责可自动化的检查（编译、lint、测试），人工审查负责 CI 无法判断的事项（设计合理性、规格合规性、架构一致性）。两者互补，不互替。

---

## Commit 规范

使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式：

```
<type>(<scope>): <subject>

<body>

<footer>
```

常用类型：`feat`、`fix`、`refactor`、`test`、`docs`、`chore`

**产出物**：
- CI 配置文件（依据 Constitution 中选定的 CI 平台）
- 分支保护规则配置
