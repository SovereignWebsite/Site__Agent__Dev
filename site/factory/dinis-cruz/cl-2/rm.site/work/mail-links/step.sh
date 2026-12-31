# step.sh <folder for the three> : 1.41.33 to 1.41.35 on 5e2378b7, with the five new contact links as mail links. Local only.
# The same programs as the first set (drafts/rm.site, and work/pictures-without-one-job), with mail.py after the changes of each.
set -e
O=$1; [ -n "$O" ]; R=/home/user/sovereignwebsite; P=$(cd "$(dirname "$0")"; pwd); H=$(cd "$P" && git rev-parse --show-toplevel); D=$H/drafts/rm.site; export PYTHONDONTWRITEBYTECODE=1
cd $R/riskmandate.ai; grep -qx node_modules .git/info/exclude || { echo "write node_modules in .git/info/exclude first"; exit 1; }
C=$(git rev-parse 5e2378b7)
start(){ cd $R/riskmandate.ai; git worktree add -q --detach $O/$1 $C; cd $O/$1; ln -s $R/rmw/node_modules node_modules; }
end(){ npm run check > $O/check-$1.txt 2>&1 && echo "$1 check green" || { echo "$1 RED"; grep -E '^not ok|stale|Error|is not' $O/check-$1.txt | head -20; exit 1; }
  git add -A; T=$(git write-tree); C=$(git commit-tree $T -p $C -m "local only $1"); echo "$1 $T"; }
start 1.41.33; python3 $D/rm-140/changes.py . >/dev/null; python3 $P/mail.py . 33; node scripts/site/release.mjs 1.41.33 "Sentences that were not true any more" >/dev/null; cp $D/rm-140/note.md site/versions/1.41.33.md
bash $D/rm-130/v8/regen.sh; node scripts/packs/build-abp-people-pack.mjs >/dev/null; end 1.41.33
start 1.41.34; python3 $D/rm-137/step.py .; python3 $D/rm-130/home-a/step.py .; node scripts/site/release.mjs 1.41.34 "The home page begins with a choice, and the pages with the real switch" >/dev/null; cp $D/rm-130/home-a/note.md site/versions/1.41.34.md
bash $D/rm-130/v8/regen.sh; end 1.41.34
J=$P/../pictures-without-one-job; start 1.41.35; LEAVE_OUT="one-job" python3 $D/pictures/step.py .; python3 $P/mail.py . 35; cp $J/pictures-share.jpg site/assets/pictures/; node scripts/site/release.mjs 1.41.35 "All our pictures, in one place" >/dev/null; cp $J/note.md site/versions/1.41.35.md
bash $D/rm-130/v8/regen.sh; end 1.41.35
