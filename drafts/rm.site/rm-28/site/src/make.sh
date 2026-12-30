set -e
S=/tmp/claude-0/s/248401253472/scratchpad; cd /home/user/sovereignwebsite/rmw; f=site/what-can-your-agent-do.html
rm -f $f
node scripts/site/new-page.mjs what-can-your-agent-do --title "Do you know what your agent can do? RiskMandate" --desc "Give one picture to the agent that you already use, and it interviews you: what it can reach, and what you want it to do. About ten minutes, free, with no account. A beta." --css $S/wa/page.css --body $S/wa/body.html --donor work.html >/dev/null
python3 - $S <<'P'
import sys
p='site/what-can-your-agent-do.html';t=open(p).read();c=open(sys.argv[1]+'/wa/comp.js').read()
a="'use strict';\n// boot.js "; assert t.count(a)==1
open(p,'w').write(t.replace(a,c+a))
P
node scripts/site/build-starter.mjs; node scripts/site/add-licence-chrome.mjs
