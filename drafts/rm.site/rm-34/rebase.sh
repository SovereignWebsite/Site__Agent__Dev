# rebase.sh <commit to stand on> <number of the release, such as 1.41.29>: makes the counting release on it, in a new worktree
set -e
N=$2; [ -n "$N" ]; R=/home/user/sovereignwebsite; B=$1; W=${3:-$R/rmc-new}; P=$(cd "$(dirname "$0")"; pwd); cd $R/riskmandate.ai; git fetch -q origin; git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
git apply --3way --index --exclude=package.json --exclude=.claude/onboarding/01-map.md $P/source-only.patch
git diff --name-only --diff-filter=U; ! git grep -n '^<<<<<<<' -- . || exit 1
sed -i "s/SINCE = '1.41.27'/SINCE = '$N'/" scripts/site/count.mjs
node scripts/site/release.mjs $N "The site counts how its pages are used, and the privacy page says what, and how to stop it" | head -2
cat $P/note.md > site/versions/$N.md
python3 $P/more.py   # the two pages of Just a chat, the button of the home page, the colour check
bash $P/regen.sh; npm run check > /tmp/check-count.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale' /tmp/check-count.txt | head; }
git add -A; git write-tree
