---
name: research-repo-sync
description: 当需要对 docs/research 下各子仓库执行远端状态检查（ahead/behind/diverged）、可选安全拉取并输出中文变更汇总时使用。Use this skill whenever the user asks to check, compare, or sync docs/research repos with their remotes.
disable-model-invocation: true
---

# 研究仓库同步 skill

## 任务目标

检查 `docs/research` 目录下的每个 Git 仓库，输出：
- 当前分支与追踪信息（upstream）
- 工作区是否洁净
- 与远端的 `ahead/behind`
- 是否可安全 `pull`（默认 `--ff-only`）
- 拉取前后变更摘要（如有）

始终以中文输出简报，并在每个仓库独立处理。

## 默认行为

- 仅对 `docs/research/*` 进行处理，不扫描 `docs/research` 根目录本身。
- 默认仅**只读**检查，不执行 `pull`。
- 只对检测到有效 Git 仓库的目录进行汇总。
- 单仓库失败不影响其余仓库。

## 执行步骤

1. 发现目标仓库

- 列出 `docs/research` 下一级目录。
- 仅保留目录中存在 `.git` 的条目。
- 过滤掉 `node_modules`、`.obsidian`、临时目录。

2. 对每个仓库执行状态采集

在每个仓库执行：

- 读取当前分支：
  - `git -C "$repo" branch --show-current`
- 读取远端配置：
  - `git -C "$repo" remote -v`
- 读取追踪分支：
  - `git -C "$repo" rev-parse --abbrev-ref --symbolic-full-name @{u}`（若失败标记 `NO_UPSTREAM`）
- 检查工作区：
  - `git -C "$repo" status --short --branch`
- 检查 ahead/behind：
  - `git -C "$repo" rev-list --left-right --count "@{upstream}...HEAD"`
- 简要差异摘要：
  - 无更新：`无新提交`
  - 有更新：取最近 3 条（可读）提交日志（`git -C "$repo" log --oneline --max-count=3`）

3. 默认输出字段

- `仓库`：目录名
- `分支`：当前分支
- `远端`：`origin/xxx`（若无 upstream 标记 `NO_UPSTREAM`）
- `状态码`：`OK` / `NOT_A_GIT_REPO` / `NO_UPSTREAM` / `DIRTY` / `NO_REMOTE` / `ERROR_FETCH` / `DIVERGED`
- `ahead/behind`：`0/0` 格式
- `变更`：最近 3 条 commit 摘要或 `无`
- `建议`：下一步动作

## 可选参数

- `--pull`：允许执行远端更新。
  - 先执行 `git -C "$repo" fetch --all --prune`。
  - 若当前仓库状态异常（脏工作区、无 upstream）则跳过并给 `SKIP_*` 建议。
  - 否则执行 `git -C "$repo" pull --ff-only`。
  - 记录 pull 前后 `HEAD` 与新增 commit。

- `添加一个仓库 <url>`：将远程仓库克隆到 `docs/research/` 目录。
  - 从 URL 推断本地目录名：取 `<owner>-<repo>` 格式（如 `https://github.com/lsdefine/GenericAgent` → `lsdefine-GenericAgent`）。
  - 执行 `git clone <url> docs/research/<name>`。
  - 克隆成功后输出：本地路径、分支、最新 3 条提交摘要、状态码 `OK`。
  - 若目录已存在则报错并提示手动处理，不覆盖。

## 边界处理

- **非 Git 目录**：报 `NOT_A_GIT_REPO` 并继续。
- **工作区脏**：标记 `DIRTY`，默认跳过 `pull`。
- **无 upstream**：标记 `NO_UPSTREAM`。
- **fetch/pull 失败**：标记 `ERROR_FETCH`，记录错误提示。
- **分叉（ahead>0 && behind>0）**：标记 `DIVERGED`，建议手工处理（rebase/merge）后再执行。

## 输出模板（中文）

### 研究仓库同步汇总（YYYY-MM-DD HH:mm）

- 扫描仓库数：
- 成功检查：
- 已更新：
- 跳过：
- 失败：

#### 明细

| 仓库 | 分支 | 远端状态 | 状态码 | Ahead/Behind | 变更摘要 | 建议 |
|---|---|---|---|---|---|---|

#### 异常仓库

列出 `NOT_A_GIT_REPO`、`DIRTY`、`NO_UPSTREAM`、`ERROR_FETCH`、`DIVERGED`。

## 建议的触发场景

- "请运行 research-repo-sync，检查 docs/research 下所有仓库状态（默认只读）"
- "research-repo-sync --pull：检查并拉取需要同步的仓库"
- "只列出异常仓库：dirty/no-upstream/no-remote/diverged，并给建议"
- "添加一个仓库 https://github.com/owner/repo"
