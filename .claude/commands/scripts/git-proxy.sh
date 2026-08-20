#!/usr/bin/env bash
# git-proxy.sh —— 通过代理执行 git 命令（github.com 直连不稳定时使用）
#
# 用法：
#   bash .claude/commands/git-proxy.sh <git 参数...>
#   例：
#     bash .claude/commands/git-proxy.sh clone https://github.com/owner/repo
#     bash .claude/commands/git-proxy.sh -C docs/research/xxx pull --ff-only
#
# 环境变量：
#   GIT_PROXY_PORT  代理端口，默认 7897
#   GIT_PROXY_HOST  代理地址；默认自动探测：
#                   WSL 环境取宿主机 IP（默认网关），否则 127.0.0.1

set -euo pipefail

PORT="${GIT_PROXY_PORT:-7897}"

if [ -n "${GIT_PROXY_HOST:-}" ]; then
  HOST="$GIT_PROXY_HOST"
elif grep -qi microsoft /proc/version 2>/dev/null; then
  # WSL2：宿主机 = 默认网关 IP，兜底取 resolv.conf 的 nameserver
  HOST="$(ip route show | awk '/default/ {print $3; exit}')"
  [ -n "$HOST" ] || HOST="$(awk '/nameserver/ {print $2; exit}' /etc/resolv.conf)"
else
  HOST="127.0.0.1"
fi

PROXY="http://${HOST}:${PORT}"

# 先验证代理可用，避免 git 卡 21 秒超时才报错
if ! timeout 8 curl -s -o /dev/null -x "$PROXY" https://github.com; then
  echo "错误：代理 $PROXY 不可用（github.com 探测失败）" >&2
  exit 1
fi

# 内部模式：只打印解析出的代理 URL，供其他脚本复用（如 sync-research.sh）
if [ "${1:-}" = "--resolve" ]; then
  echo "$PROXY"
  exit 0
fi

if [ "$#" -eq 0 ]; then
  echo "用法：bash .claude/commands/git-proxy.sh <git 参数...>" >&2
  echo "例：bash .claude/commands/git-proxy.sh pull --ff-only" >&2
  exit 2
fi

export http_proxy="$PROXY" https_proxy="$PROXY" HTTP_PROXY="$PROXY" HTTPS_PROXY="$PROXY"
exec git "$@"
