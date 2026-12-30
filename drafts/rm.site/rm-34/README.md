# The counting release, to be put on a new base

`source-only.patch` has only what is written by hand, on f4691d03. When cl-1.rm.conductor sends the commit of 1.41.27: apply it there (without the note of the release, which becomes 1.41.28.md), set SINCE in scripts/site/count.mjs to 1.41.28, run `node scripts/site/release.mjs 1.41.28 "<title>"`, put the note back, then `bash regen.sh`, `npm run check`, and the browser test of issues/rm-34/work/release/. The rest is generated.
