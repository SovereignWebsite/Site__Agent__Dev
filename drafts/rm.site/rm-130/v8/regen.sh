# every page that is made from data, in the order that ends with nothing stale. A builder that this base does not have is left out
S=scripts/site; run(){ [ ! -f $S/$1.mjs ] || node $S/$1.mjs >/dev/null 2>/tmp/e || { echo "$1"; tail -2 /tmp/e; }; }
for i in 1 2 3; do for b in build-abp-pages build-reviewer-pages build-uk-support build-business-cases build-interview-pages build-stories build-owasp build-rules build-app-pages build-pictures build-see-inside count generate build-team build-agents; do run $b; done; done; run count; run generate; run build-admin
