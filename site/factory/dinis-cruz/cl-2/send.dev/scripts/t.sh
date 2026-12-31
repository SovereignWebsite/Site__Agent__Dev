#!/bin/bash
# t.sh <worktree> <command...>: a test of Send with nothing of this session in its environment, no way out, and the fonts of GitHub.
#   bash t.sh $S/j279 node tests/run.mjs --go-on --at-once 2
# S: the scratch folder, with axe/ (npm install axe-core@4.10.2) and tools/ (TOOLS=$S/tools node tests/run.mjs --install $S/tools, before, with a network).
# APIS: the folder with the public clones of the two API repositories.
: "${S:?the scratch folder}" "${APIS:?the folder of the API clones}"; HERE=$(cd "$(dirname "$0")" && pwd); W=$1; shift; cd "$W" || exit 1; mkdir -p "$S/tmp"
exec unshare -n env -i PATH="$PATH" HOME="$HOME" LANG=C.UTF-8 TMPDIR="$S/tmp" FONTCONFIG_FILE="$HERE/fonts.conf" NODE_PATH="$NODE_PATH" PLAYWRIGHT_BROWSERS_PATH="$PLAYWRIGHT_BROWSERS_PATH" \
  SEND_API="$APIS/sgit-ai__website__send__api" STORYBOARDS_API="$APIS/sgit-ai__website__storyboards__api" AXE="$S/axe/node_modules/axe-core" TOOLS="$S/tools" bash "$HERE/net.sh" "$@"
