# 回归循环退出机制 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 为里程碑验收（M1）和 staging 验证（M5）补充结构化的失败退出路径，防止回归循环无限持续。

**Architecture:** 在 `05-release.md` 的 M1 和 M5 节点各追加一个 blockquote 说明规律性失败的升级路径；在 `swimlane.md` 新增 MX（回归诊断）节点，连接 M1/M5 的失败出边和设计变更流程的入口。

**Tech Stack:** Markdown 文档编辑，Mermaid flowchart TD 语法。

---

## 文件改动范围

| 文件 | 操作 | 改动位置 |
|------|------|----------|
| `docs/05-release.md` | 修改 | 验收执行节：RED 处理 blockquote 后追加升级规则；发布流程节：第 4 步后追加 staging 失败处理 |
| `docs/swimlane.md` | 修改 | CICD 子图新增 MX 节点；追加 4 条连线 |

---

### Task 1：`05-release.md` — M1 回归升级规则

**Files:**
- Modify: `docs/05-release.md`（验收执行节，第 31 行 RED 处理 blockquote 之后）

当前第 31 行内容：
```
> **RED 时的处理**：判断 RED 用例是「功能尚未实现」还是「回归」。尚未实现的功能推迟到下一里程碑；回归必须修复后才可发布。
```

- [ ] **Step 1：在 RED 处理 blockquote 后插入升级规则**

在 `docs/05-release.md` 第 31 行之后，紧接着插入以下内容（空一行后追加）：

```markdown
> **回归循环升级**：若架构师判断回归呈规律性（同一链条反复出现、或多条链条同时退化），停止走 B0 修复循环，执行**回归诊断**：
> 1. 分析根因：是测试用例本身有误，还是 Architecture 设计层问题
> 2. 输出 `docs/testing/YYYY-MM-DD-回归诊断报告.md`（受影响链条、根因判断、结论）
> 3. 按结论分路：
>    - **测试错误**：修正基准测试套件（走设计变更流程中的 1.4 步骤），重新执行里程碑验收
>    - **架构错误**：触发设计变更流程（见 [06-api-contract.md](06-api-contract.md)），完成后重新执行里程碑验收
```

- [ ] **Step 2：人工核查**

打开 `docs/05-release.md`，确认：
- 新 blockquote 紧跟在 RED 处理 blockquote 之后
- 两个 blockquote 之间有一个空行
- 链接 `[06-api-contract.md](06-api-contract.md)` 格式正确

---

### Task 2：`05-release.md` — M5 staging 失败处理

**Files:**
- Modify: `docs/05-release.md`（发布流程节，第 4 步"发布验证"之后）

当前第 4 步内容：
```
4. **发布验证**：在 staging 环境部署 `test` 分支，执行全量黑盒测试套件
```

- [ ] **Step 1：在第 4 步之后插入 staging 失败处理 blockquote**

在第 4 步列表项之后（第 5 步之前），插入以下内容：

```markdown
> **staging 验证失败处理**：
> - **单点失败**（孤立用例，无规律）：在 `test` 分支上走入口 D 修复，修复后重新执行第 4 步
> - **规律性失败**（架构师判断）：执行回归诊断（同验收执行节的升级规则），按结论修正测试或触发设计变更流程，完成后重新执行第 4 步
```

- [ ] **Step 2：人工核查**

打开 `docs/05-release.md`，确认：
- blockquote 位于第 4 步和第 5 步之间
- 两种失败类型（单点 / 规律性）均有明确的处理路径
- "同验收执行节的升级规则"的引用语义清晰（读者可向上找到对应说明）

---

### Task 3：`swimlane.md` — 新增 MX 节点和连线

**Files:**
- Modify: `docs/swimlane.md`

当前 CICD 子图（第 42-48 行）：
```
subgraph CICD["CI / CD"]
    B5C["CI 门禁自动检查"]
    B9["2.9 范围限定黑盒回归"]
    M1["里程碑验收：全量黑盒测试"]
    M5["staging 部署 + 全量黑盒"]
    M7["部署生产"]
end
```

当前连线（第 75-81 行）：
```
M0 --> M1
M1 -->|验收通过| M3
M1 -->|存在回归| B0
M3 --> M4
M4 --> M5
M5 -->|全量 GREEN| M6
M6 --> M7
```

- [ ] **Step 1：在 CICD 子图中新增 MX 节点**

将 CICD 子图替换为：

```
subgraph CICD["CI / CD"]
    B5C["CI 门禁自动检查"]
    B9["2.9 范围限定黑盒回归"]
    M1["里程碑验收：全量黑盒测试"]
    M5["staging 部署 + 全量黑盒"]
    M7["部署生产"]
    MX["回归诊断\n(测试错误/架构错误)"]
end
```

- [ ] **Step 2：在连线区追加 MX 相关连线**

在现有连线末尾（`M6 --> M7` 之后）追加：

```
M1 -->|规律性回归| MX
M5 -->|存在失败| MX
MX -->|测试错误| M1
MX -->|架构错误| C1
```

- [ ] **Step 3：人工核查 Mermaid 语法**

检查以下几点：
- MX 节点 ID 在整个图中唯一，不与其他节点冲突
- `C1` 节点已在 PA 子图中定义（第 16 行），连线跨子图合法
- `M1 -->|存在回归| B0` 原有连线保留（单点回归路径不删除）
- 连线总数：原有 `M1 -->|存在回归| B0` + 新增 4 条，M1 共有 3 条出边（验收通过、存在回归、规律性回归）

---

### Task 4：整体验证

- [ ] **Step 1：检查 05-release.md 结构完整性**

打开文件，逐节确认：
1. 验收执行节：RED 处理 → 回归循环升级（两个 blockquote 相邻）
2. 发布流程节：第 4 步 → staging 验证失败处理 blockquote → 第 5 步

- [ ] **Step 2：检查 swimlane.md 节点和连线**

对照以下清单逐条确认：

| 检查项 | 预期 |
|--------|------|
| M1 出边数量 | 3 条：验收通过→M3、存在回归→B0、规律性回归→MX |
| M5 出边数量 | 2 条：全量 GREEN→M6、存在失败→MX |
| MX 出边数量 | 2 条：测试错误→M1、架构错误→C1 |
| MX 入边数量 | 2 条：来自 M1、来自 M5 |
| C1 节点存在 | PA 子图第 16 行已定义 |

- [ ] **Step 3：检查命名规则一致性**

回归诊断报告的产出物路径 `docs/testing/YYYY-MM-DD-回归诊断报告.md` 符合项目命名规则（`YYYY-MM-DD-<feature>.md`，短横线命名）。

- [ ] **Step 4：git diff 确认改动范围**

```bash
git diff docs/05-release.md docs/swimlane.md
```

预期：仅这两个文件有改动，无其他文件被意外修改。
