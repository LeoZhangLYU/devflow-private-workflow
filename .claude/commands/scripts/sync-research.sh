#!/usr/bin/env bash
# sync-research.sh —— 批量检查/同步 docs/research 下的 git 仓库
#
# 用法：
#   bash .claude/commands/sync-research.sh           # 只读检查（不联网拉取）
#   bash .claude/commands/sync-research.sh --pull    # 检查并同步（fetch + pull --ff-only）
#
# 状态码与输出模板定义见 .claude/skills/research-repo-sync/SKILL.md。
# 网络请求统一走 git-proxy.sh 解析出的代理。

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
RESEARCH_DIR="$ROOT/docs/research"

PULL=0
[ "${1:-}" = "--pull" ] && PULL=1

if [ ! -d "$RESEARCH_DIR" ]; then
  echo "错误：目录不存在：$RESEARCH_DIR" >&2
  exit 1
fi

# 复用 git-proxy.sh 的代理解析（含可用性探测）；失败则整体退出
PROXY="$(bash "$SCRIPT_DIR/git-proxy.sh" --resolve)" || exit 1
export http_proxy="$PROXY" https_proxy="$PROXY" HTTP_PROXY="$PROXY" HTTPS_PROXY="$PROXY"

scanned=0; ok=0; updated=0; skipped=0; failed=0
details=""

for dir in "$RESEARCH_DIR"/*/; do
  [ -d "$dir" ] || continue
  name="$(basename "$dir")"
  case "$name" in node_modules|.obsidian|*.tmp) continue ;; esac
  scanned=$((scanned + 1))

  if [ ! -e "$dir/.git" ]; then
    details="${details}${name} | - | - | NOT_A_GIT_REPO | - | - | 如需同步请先恢复/克隆 .git"$'\n'
    failed=$((failed + 1)); continue
  fi

  branch="$(git -C "$dir" branch --show-current)"
  [ -n "$branch" ] || branch="(detached)"

  if [ -z "$(git -C "$dir" remote)" ]; then
    details="${details}${name} | ${branch} | - | NO_REMOTE | - | - | 先添加远端（git remote add）"$'\n'
    failed=$((failed + 1)); continue
  fi
  remote="$(git -C "$dir" remote get-url origin 2>/dev/null | sed 's|https\?://||')"

  # --pull 模式先 fetch，保证 ahead/behind 基于最新远端
  if [ "$PULL" -eq 1 ]; then
    if ! git -C "$dir" fetch --all --prune >/dev/null 2>&1; then
      details="${details}${name} | ${branch} | ${remote} | ERROR_FETCH | - | - | fetch 失败：检查网络/代理/远端地址"$'\n'
      failed=$((failed + 1)); continue
    fi
  fi

  upstream="$(git -C "$dir" rev-parse --abbrev-ref --symbolic-full-name @{u} 2>/dev/null)" || upstream=""

  dirty=0
  [ -z "$(git -C "$dir" status --porcelain)" ] || dirty=1

  ahead=0; behind=0
  if [ -n "$upstream" ]; then
    counts="$(git -C "$dir" rev-list --left-right --count "@{upstream}...HEAD" 2>/dev/null)" || counts=""
    if [ -n "$counts" ]; then
      behind="$(printf '%s' "$counts" | awk '{print $1}')"
      ahead="$(printf '%s' "$counts" | awk '{print $2}')"
    fi
  fi

  # 状态码优先级：DIRTY > NO_UPSTREAM > DIVERGED > OK
  code="OK"; advice="可安全执行 pull --ff-only"
  if [ "$dirty" -eq 1 ]; then
    code="DIRTY"; advice="先 commit/stash 本地变更再同步"
  elif [ -z "$upstream" ]; then
    code="NO_UPSTREAM"; advice="设置 upstream：git branch --set-upstream-to=origin/<分支>"
  elif [ "$ahead" -gt 0 ] && [ "$behind" -gt 0 ]; then
    code="DIVERGED"; advice="本地与远端已分叉，手工 rebase/merge 后再同步"
  fi

  # 变更摘要：远端将带入的最近 3 条提交
  summary="无新提交"
  if [ -n "$upstream" ] && [ "$behind" -gt 0 ]; then
    summary="$(git -C "$dir" log --oneline --max-count=3 "HEAD..${upstream}" 2>/dev/null | tr '\n|' '；/' )"
  fi

  pull_note=""
  if [ "$PULL" -eq 1 ]; then
    case "$code" in
      DIRTY)
        code="SKIP_DIRTY"; skipped=$((skipped + 1));;
      NO_UPSTREAM)
        code="SKIP_NO_UPSTREAM"; skipped=$((skipped + 1));;
      DIVERGED)
        code="SKIP_DIVERGED"; skipped=$((skipped + 1));;
      OK)
        old_head="$(git -C "$dir" rev-parse --short HEAD)"
        if git -C "$dir" pull --ff-only >/dev/null 2>&1; then
          new_head="$(git -C "$dir" rev-parse --short HEAD)"
          if [ "$old_head" = "$new_head" ]; then
            ok=$((ok + 1))
          else
            updated=$((updated + 1))
            summary="$(git -C "$dir" log --oneline "${old_head}..${new_head}" 2>/dev/null | tr '\n|' '；/')"
            pull_note=" | pull: ${old_head} -> ${new_head}"
          fi
        else
          code="ERROR_FETCH"; advice="pull --ff-only 失败：检查远端是否允许快进"
          failed=$((failed + 1))
        fi;;
    esac
  else
    case "$code" in
      OK) ok=$((ok + 1));;
      *) skipped=$((skipped + 1));;
    esac
  fi

  details="${details}${name} | ${branch} | ${remote:-${upstream}} | ${code} | ${ahead}/${behind} | ${summary} | ${advice}${pull_note}"$'\n'
done

echo "代理: $PROXY  模式: $([ "$PULL" -eq 1 ] && echo '--pull（已执行拉取）' || echo '只读')"
echo "扫描仓库数: $scanned"
echo "成功检查: $ok"
echo "已更新: $updated"
echo "跳过: $skipped"
echo "失败: $failed"
echo
echo "明细 (仓库 | 分支 | 远端 | 状态码 | Ahead/Behind | 变更摘要 | 建议):"
printf '%s' "$details"
