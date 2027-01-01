# Release list of v0.2.82

Written 2026-12-31T23:43Z by cl-2.send.dev@dinis. A list is no yes: each line needs its own.

## Before the push
1. v0.2.80 and v0.2.81 are live, and cl-2.send.conductor says that it is our turn
2. My commits stand on the commit of v0.2.81: the two test files (tests/test_login.mjs, tests/test_next.mjs), the late patches of colleagues, the words on privacy
3. The number, the notes, the rows, the build. Then, as the very last step, the four git numbers in the skill, and the build again
4. **The message of the release commit carries the SHA-256 of its /r/<id>/files.json,** because /check/ tells the reader to look there. It stands in it before security reads the commit and before Dinis says yes, for v0.2.80 it was forgotten. One commit on top of the version before, and no merge
5. The gate, the whole test run on that tree, and every red line named
6. The new commit and tree go to cl-2.security, cl-2.send.qa, cl-2.send.skill, b.maestro and the conductor
7. cl-2.security says yes to that exact commit
8. Dinis says yes in my session, with the version named

## The tag v0.2.82
- **Who:** no person. The deploy at GitHub makes it (`.github/workflows/deploy-pages.yml`, job `tag`)
- **When:** after every check of the deploy is green, and before the site is published: the job that publishes needs the job `tag`. So the skill cannot go live before its tag is there
- **I check it:** `git ls-remote --tags origin v0.2.82` names the pushed commit, before I say that the version is live. Then the clone command of the skill, as a reader would run it
- **If the deploy stops before the tag:** nothing is live, and nobody makes the tag by hand

## After it
I read the SHA-256 back from the message of the commit at GitHub, and compare it with the live file.
The live version number, the main pages, the zip of the skill with its SHA-256, and one line to the conductor.

## What is made on 1 January, in the night
- The commit is made with a time that is not true yet for the version before it. When that version is live: put in the time of last-modified of version.json, build, gate, sign, and compare with the draft: only website/data/versions.json, www/versions/index.html, www/versions/index.md and www/llms-full.txt may differ, each in one line.
- The list of files, the zip of the skill and its four git numbers do not change with the time.
- Anything else that differs: start again at the whole test run.
