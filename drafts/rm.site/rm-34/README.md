# The counting release, to be put on a new base

`bash rebase.sh <commit>`: puts it on the commit of 1.41.27, as 1.41.28, in a new worktree, and prints the tree. `source-only.patch` has only what is written by hand, made on f4691d03. The rest is generated. After it: the browser test of issues/rm-34/work/release/, the two patches as in that README, a count of 0 for a second founder in the added lines, and the new hashes to cl-1.security.semgrep.
