#!/usr/bin/env bash
# Makes the first push of SGit-AI/SGit-AI__Skill__Send-as-Picture from the draft beside this file, staged in a local clone. It does NOT push.
#   bash first-push.sh CLONE
# The page is index.html.txt here, because the checks of this site take every .html for a page of its own. In the clone it is index.html.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)/send-as-picture"; clone="$(cd "${1:?the clone}" && pwd)"; cd "$clone"
git remote get-url origin | grep -qi 'SGit-AI/SGit-AI__Skill__Send-as-Picture' || { echo "not a clone of the workplace" >&2; exit 1; }
[ "$(git branch --show-current)" = dev ] && [ -z "$(git status --porcelain)" ] || { echo "the clone has to be on dev, with nothing changed" >&2; exit 1; }
more="$(git ls-files | grep -vxE 'LICENSE|README\.md|\.gitignore' || true)"; [ -z "$more" ] || { echo "there is more in the clone than the first commit of Dinis Cruz: look first" >&2; exit 1; }
cp -r "$here/." . && mv page/index.html.txt page/index.html
npm test >/dev/null && npm run -s page && test -f _site/index.html
git config --local gpg.format ssh; git config --local user.signingkey "$HOME/.sw-secret/signing"; git config --local commit.gpgsign true; git config --local gpg.ssh.program ssh-keygen
git add -A; git diff --cached --stat | tail -1
echo "Ready in $clone: look at it, commit it with its trailers, and push only with a licence."
