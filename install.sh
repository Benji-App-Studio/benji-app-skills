#!/bin/bash
# Installs Benji's skills for the AI tools on this computer.
#   ./install.sh               Claude Code, plus Codex and other tools that read ~/.agents/skills when found
#   ./install.sh claude        only Claude Code        (~/.claude/skills)
#   ./install.sh agents        only the shared folder  (~/.agents/skills)
#   ./install.sh all           both
#   ./install.sh --uninstall   removes what this script installed, and nothing else
# To update: get the new version of this folder, then run it again. It never overwrites a skill of the same name that it didn't put there.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
mark=.benji-skills
version=$(sed -n 's/.*"version": *"\([^"]*\)".*/\1/p' "$here/.claude-plugin/plugin.json")
mode=install; want=auto
for a in "$@"; do
  case "$a" in
    claude|agents|all) want=$a ;;
    --uninstall) mode=uninstall; [ "$want" = auto ] && want=all ;;
    -h|--help) sed -n '2,8p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown option: $a. Try ./install.sh --help" >&2; exit 2 ;;
  esac
done
targets=()
case "$want" in
  claude) targets=("$HOME/.claude/skills") ;;
  agents) targets=("$HOME/.agents/skills") ;;
  all)    targets=("$HOME/.claude/skills" "$HOME/.agents/skills") ;;
  auto)
    if [ -d "$HOME/.claude" ] || command -v claude >/dev/null 2>&1; then targets+=("$HOME/.claude/skills"); fi
    if [ -d "$HOME/.agents" ] || [ -d "$HOME/.codex" ] || command -v codex >/dev/null 2>&1; then targets+=("$HOME/.agents/skills"); fi
    [ ${#targets[@]} -gt 0 ] || targets=("$HOME/.claude/skills") ;;
esac
skills=(); for d in "$here"/skills/*/; do skills+=("$(basename "$d")"); done

# Check everything before changing anything: the skills need each other, so it's all or nothing.
if [ "$mode" = install ]; then
  for t in "${targets[@]}"; do for s in "${skills[@]}"; do
    if { [ -e "$t/$s" ] || [ -L "$t/$s" ]; } && [ ! -f "$t/$s/$mark" ]; then
      echo "Stopped, nothing was changed: $t/$s already exists and wasn't installed by this script." >&2
      echo "Move or rename it, then run this again." >&2
      exit 1
    fi
    if [ -f "$t/$s/$mark" ] && [ -n "$(find -L "$t/$s" -name project.json -print 2>/dev/null)" ]; then
      echo "Stopped, nothing was changed: there is an app plan inside $t/$s. Move its benji folder into your app's folder, then run this again." >&2
      exit 1
    fi
  done; done
fi
for t in "${targets[@]}"; do
  if [ "$mode" = uninstall ]; then
    n=0
    for d in "$t"/benji "$t"/benji-*; do
      if [ -f "$d/$mark" ] && [ ! -L "$d" ]; then rm -rf "${d:?}"; n=$((n + 1)); fi
    done
    echo "Removed $n skills from $t"
    continue
  fi
  old=$(cat "$t/benji/$mark" 2>/dev/null || true)
  mkdir -p "$t"
  # Skills from an earlier version that no longer exist.
  for d in "$t"/benji "$t"/benji-*; do
    if [ -f "$d/$mark" ] && [ ! -L "$d" ] && [ ! -d "$here/skills/$(basename "$d")" ]; then rm -rf "${d:?}"; fi
  done
  for s in "${skills[@]}"; do
    new="$t/.$s.new"
    rm -rf "${new:?}"
    cp -R "$here/skills/$s" "$new"
    find "$new" \( -name __pycache__ -o -name .DS_Store -o -name .generated \) -prune -exec rm -rf {} +
    echo "$version" > "$new/$mark"
    if [ -d "$t/$s" ]; then rm -rf "${t:?}/${s:?}"; fi
    mv "$new" "$t/$s"
  done
  if [ -n "$old" ] && [ "$old" != "$version" ]; then was=" (was $old)"; else was=; fi
  echo "Installed ${#skills[@]} skills, version $version$was, in $t"
done
[ "$mode" = uninstall ] || cat <<'TXT'

Done. Open your AI tool in a new session and say:
  Use Benji to help me build an app.
TXT
