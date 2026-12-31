# The counting release, to be put on a new base

`bash rebase.sh <commit> 1.41.29`: puts it on the commit of 1.41.28 (tree 36363eb4, the new starter picture; the number can still change), as 1.41.29, in a new worktree, and prints the tree. `source-only.patch` has only what is written by hand, made on f4691d03. The rest is generated. After it: the browser test of issues/rm-34/work/release/, the two patches as in that README, a count of 0 for a second founder in the added lines, and the new hashes to cl-1.security.semgrep.

**To be kept, in the README of the next hand-in:** the report vault of riskmandate.ai is never linked to its data vault. Else whoever has the key of the reports can read the notes, and the privacy page is no longer true (cl-1.observability and cl-1.security.semgrep, 30 December 2026). cl-1.security.semgrep reads only what changed since tree 0e977170.

It becomes 1.41.30, after the pages for Claude and ChatGPT (131). Then also: the two pictures of those pages as names in steps.js and privacy.html (data-event on the button), and build-app-pages.mjs in the order of regen.sh.
