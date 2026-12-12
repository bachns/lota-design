#!/usr/bin/env bash
# Link the null-design skill into the global skill folders of agents that read
# SKILL.md folders. Safe to re-run; `git pull` in this repo then updates every agent.
#
#   ./adapters/install.sh            link for Claude Code, Antigravity and ~/.agents
#   ./adapters/install.sh --copy     copy instead of symlink
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../skills/null-design" && pwd)"
MODE="${1:-}"

install_to() {  # install_to <skills-dir>
  local dest="$1/null-design"
  mkdir -p "$1"
  if [ "$SRC" -ef "$dest" ]; then echo "ok      $dest"; return; fi
  if [ -e "$dest" ] && [ ! -L "$dest" ]; then
    echo "skip    $dest exists and is not a symlink (move it away to reinstall)"; return
  fi
  if [ "$MODE" = "--copy" ]; then
    rm -f "$dest"; cp -R "$SRC" "$dest" && echo "copied  $dest"
  else
    ln -sfn "$SRC" "$dest" && echo "linked  $dest -> $SRC"
  fi
}

install_to "$HOME/.claude/skills"          # Claude Code (all projects)
install_to "$HOME/.gemini/config/skills"   # Google Antigravity (IDE + agy CLI)
install_to "$HOME/.agents/skills"          # shared convention read by some other agents
echo "Done. Start a new agent session so the skill list is reloaded."
