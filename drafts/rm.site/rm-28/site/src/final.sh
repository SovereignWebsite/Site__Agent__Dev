# final.sh <sha256 of the new picture>: fetch it, build both patches, prove them on a fresh copy
set -e
S=/tmp/claude-0/s/248401253472/scratchpad; W=/home/user/sovereignwebsite/rmw; O=$S/wa/out; N=$1; A=site/assets/starter/riskmandate-starter.png
curl -sS -o $S/wa/new.png https://newsroom.sgit.ai/demos/riskmandate-starter/riskmandate-starter.png
echo "$N  $S/wa/new.png" | sha256sum -c -
cd $W; cp scripts/site/build-starter.mjs $S/wa/bs.mjs; cp tests/site/test_starter.mjs $S/wa/ts.mjs; cp .claude/onboarding/01-map.md $S/wa/map.md; cp site/versions/1.41.25.md $S/wa/note.md; cp site/pages.json $S/wa/pages.json
git reset -q --hard 0f8de7e9; git clean -fdq
mkdir -p site/assets/starter; cp $S/wa/new.png $A; cp $S/wa/bs.mjs scripts/site/build-starter.mjs; cp $S/wa/ts.mjs tests/site/test_starter.mjs; cp $S/wa/map.md .claude/onboarding/01-map.md; cp $S/wa/pages.json site/pages.json
sed -i "s/^const EXPECTED = .*/const EXPECTED = '$N';/" scripts/site/build-starter.mjs
bash $S/wa/make.sh
gen(){ node scripts/site/generate.mjs >/dev/null; node scripts/site/build-team.mjs >/dev/null; node scripts/site/generate.mjs >/dev/null; node scripts/site/build-admin.mjs >/dev/null; }
gen; npm run check >$S/wa/check1.txt 2>&1 && echo "check 1 green"; git add -A; T1=$(git write-tree)
node scripts/site/release.mjs 1.41.25 "A page beside the site: one picture that you give to your own agent" >/dev/null; cp $S/wa/note.md site/versions/1.41.25.md
for b in build-abp-pages build-reviewer-pages build-uk-support build-business-cases build-interview-pages build-stories build-owasp build-rules build-team build-agents; do node scripts/site/$b.mjs >/dev/null; done
gen; npm run check >$S/wa/check2.txt 2>&1 && echo "check 2 green"; git add -A; T2=$(git write-tree)
rm -f $O/*.patch; git diff --binary 0f8de7e9 $T1 -- . ":!$A" > $O/1-page.patch; git diff --binary $T1 $T2 > $O/2-release.patch
rm -rf $W-try; git worktree prune; git worktree add -q --detach $W-try 0f8de7e9; cd $W-try
git apply --index $O/1-page.patch; mkdir -p site/assets/starter; cp $S/wa/new.png $A; npm run check >/dev/null 2>&1 && echo "fresh 1 green"; git add -A; [ $(git write-tree) = $T1 ] && echo "same tree 1"
git apply --index $O/2-release.patch; npm run check >/dev/null 2>&1 && echo "fresh 2 green"; git add -A; [ $(git write-tree) = $T2 ] && echo "same tree 2"
cd $W; git worktree remove --force $W-try; sha256sum $O/*.patch; git diff --name-status 0f8de7e9 $T1 | wc -l
