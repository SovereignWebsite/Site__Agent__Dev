# step.sh <commit to stand on> <number of the release> [folder]: only if version 8 is refused or changes. One true sentence about version 7, on both pages
set -e
B=$1; N=$2; [ -n "$N" ]; R=/home/user/sovereignwebsite; W=${3:-$R/rmone}; P=$(cd "$(dirname "$0")"; pwd); cd $R/riskmandate.ai; git fetch -q origin; git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
node scripts/site/release.mjs $N "Just a chat: one yes was taken for two" >/dev/null
cat > site/versions/$N.md <<'M'
## Just a chat: one yes was taken for two

The pages [for Claude](claude.html) and [for ChatGPT](chatgpt.html) say what we saw: in four small tries with Claude agents, one yes to a PDF was taken for a second PDF too. The picture is the same as before, version 7.
M
python3 -I - <<'M'
p='scripts/site/build-app-pages.mjs'; s=open(p).read(); a='<li>It is new. We have seen'; assert s.count(a)==1
open(p,'w').write(s.replace(a,'<li>In four small tries with Claude agents, one yes to a PDF was taken for a second PDF too. Say no, or type <b>done</b>, if it goes too far.</li><li>We have seen'))
M
bash $P/../v8/regen.sh; npm run check > /tmp/check-one.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale' /tmp/check-one.txt; }
git add -A; git write-tree
