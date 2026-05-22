# 项目开发流程

SDD（规格驱动）+ TDD（测试驱动）混合流程。设计层由文档驱动，实现层由测试驱动。
目标搭建Agent工作流，当前阶段：整理人类可读的，属于经验总结的软件开发流程

---

## 入口点

| 入口 | 适用场景 | 文档 |
|------|----------|------|
| **A：从零开始** | 全新项目，尚无任何文档和代码 | [01-baseline.md](docs/01-baseline.md) |
| **B：从新 spec 开始** | 开发新功能，或依赖升级 / 安全补丁更新 | [02-feature-iteration.md](docs/02-feature-iteration.md) |
| **C：API 契约变更** | 现有 API 设计发生变化 | [06-api-contract.md](docs/06-api-contract.md) → 入口 B |
| **D：缺陷修复** | 非紧急 bug，走正常迭代节奏 | [03-bugfix.md](docs/03-bugfix.md) |
| **E：生产热修复** | 生产环境严重故障，必须立即上线 | [04-hotfix.md](docs/04-hotfix.md) |

---

## 文档索引

| 文档 | 内容 |
|------|------|
| [docs/01-baseline.md](docs/01-baseline.md) | 项目基线建立（Constitution、Architecture、基准测试套件、测试基础设施） |
| [docs/02-feature-iteration.md](docs/02-feature-iteration.md) | 功能迭代循环（spec → plan → PR → 实现 → 审查 → 合并） |
| [docs/03-bugfix.md](docs/03-bugfix.md) | 缺陷修复路径（定位 → PR → 缺陷记录 → 修复 → 审查 → 合并） |
| [docs/04-hotfix.md](docs/04-hotfix.md) | 生产热修复路径（触发判定 → 分支 → PR → 修复 → 上线） |
| [docs/05-release.md](docs/05-release.md) | 里程碑验收与发布（验收 → test 分支 → staging → main → 部署） |
| [docs/06-api-contract.md](docs/06-api-contract.md) | API 契约变更流程 |
| [docs/branching.md](docs/branching.md) | 分支策略与 CI 门禁 |
| [docs/testing-layers.md](docs/testing-layers.md) | 各测试层职责边界 |
| [docs/swimlane.md](docs/swimlane.md) | 泳道图（按角色分工） |

---

## 流程总览

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 入口 A：从零开始
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  创建 Project Constitution（最高准则）
      ↓
  [同入口 C ↓]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 入口 C：API 契约变更（入口 A 在此汇入）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  创建 / 更新 Architecture 文档（符合 Constitution）
      ↓
  规格覆盖分析 ──→ 发现设计缺陷 ──→ 修订 Architecture 文档
      ↑__________________________|（循环直至无重大问题）
      ↓
  生成 / 更新基准测试套件（全部 RED）← 验收基准
  ├─ 单 API 测试用例库
  └─ 业务流程串联用例库（含 API 节点索引）
      ↓
  搭建 / 适配测试基础设施
      ↓
  版本控制策略与 CI 门禁 ← 自动化质量防线
      ↓
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 入口 B：从新 spec 开始（基线已就绪）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  需求探索与设计（spec，需符合 Constitution + Architecture）
      ↓
  实现计划编写（plan）
      ↓
  创建 draft PR ← 开启工作，后续均在 PR 内完成
      ↓
  生成 feature 验收测试（RED）← 本次实现的门槛
      ↓
  编码实现 ← 目标：让验收测试变 GREEN
      ↓（PR 内，合并前完成）
  规格合规审查 ← 有无漏实现
      ↓
  代码质量审查 ← 实现质量（对照 Constitution 标准）
      ↓
  白盒测试 ← 内部路径覆盖
      ↓
  范围限定黑盒回归 ← 沿流程链条追溯，旧行为是否被破坏
      ↓
  PR 合并 ← CI 通过 + 架构师 APPROVED + 上述四项通过
      ↓（下一个需求，回到入口 B）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 入口 D：缺陷修复
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  判定范围 ──→ 大范围？──→ 走入口 C + 入口 B
      ↓（小范围）
  定位偏差（基于 Architecture + 基准测试）
      ↓
  创建 PR ← 开启审查流程
      ↓（PR 内完成）
  撰写缺陷记录 + 补 RED 测试 + 修复实现
      ↓
  代码质量审查 + 白盒测试 + 范围限定回归
      ↓
  PR 合并 ← CI 通过 + 架构师 APPROVED

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 里程碑验收与发布
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  基准测试套件全部 GREEN → 验收通过
      ↓
  合并 dev → test → staging 验证 → 合并 main + 打 tag
      ↓
  部署生产
```

---

> 文档命名规则：`YYYY-MM-DD-<feature>.md`，`<feature>` 使用短横线命名（如 `schedule-sync`）。
