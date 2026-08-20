---
description: 一键同步 docs/research 下的研究仓库（走 7897 代理；默认只读，传 --pull 才真正拉取）
argument-hint: "[--pull]"
---

!bash .claude/commands/scripts/sync-research.sh $ARGUMENTS

请根据上面的脚本输出，按 `.claude/skills/research-repo-sync/SKILL.md` 的中文模板输出简报：汇总计数、明细表（仓库/分支/远端状态/状态码/Ahead-Behind/变更摘要/建议）、异常仓库清单。

- 使用 `--pull` 时，对每个已更新的仓库额外列出 pull 前后 HEAD 与新增提交。
- 对异常状态（`NOT_A_GIT_REPO` / `DIRTY` / `NO_UPSTREAM` / `NO_REMOTE` / `DIVERGED` / `ERROR_FETCH` / `SKIP_*`）给出对应建议。
- 除脚本已执行的操作外，不要再执行任何 git 命令。
