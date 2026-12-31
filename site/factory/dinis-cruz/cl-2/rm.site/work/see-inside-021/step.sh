# step.sh <commit to stand on> <number of the release> <new folder> [day of the release, 2027-01-01; without it today, UTC]: the viewer v0.2.1 in see-inside.html, as a release of riskmandate.ai. Local only. Needs the clone and rmw as restart.md says, and a clone of Site__Tool__Images beside them.
set -e
B=$1; N=$2; W=$3; [ -n "$W" ]; export DAY=${4:-$(date -u +%F)}; R=/home/user/sovereignwebsite; P=$(cd "$(dirname "$0")"; pwd); D=$(cd "$P" && git rev-parse --show-toplevel)/drafts/rm.site
cd $R/riskmandate.ai; grep -qx node_modules .git/info/exclude || { echo "write node_modules in .git/info/exclude first"; exit 1; }
git worktree add -q --detach $W $B; cd $W; ln -s $R/rmw/node_modules node_modules
python3 $P/changes.py $W $R/site__tool__images
node -r $P/day.cjs scripts/site/release.mjs $N "See what is inside a picture, v0.2.1" >/dev/null; cp $P/note.md site/versions/$N.md
bash $D/rm-130/v8/regen.sh; npm run check > $W.check.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale|Error|is not' $W.check.txt | head -20; }
git add -A; git write-tree
