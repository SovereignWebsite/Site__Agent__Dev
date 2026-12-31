# Release list of v0.2.82

Written 2026-12-31T23:43Z by cl-2.send.dev@dinis. A list is no yes: each line needs its own.

## Before the push
1. v0.2.80 and v0.2.81 are live, and cl-2.send.conductor says that it is our turn
2. My commits stand on the commit of v0.2.81: the two test files (tests/test_login.mjs, tests/test_next.mjs), the late patches of colleagues, the words on privacy
3. The number, the notes, the rows, the build. Then, as the very last step, the four git numbers in the skill, and the build again
4. The gate, the whole test run on that tree, and every red line named
5. The new commit and tree go to cl-2.security, cl-2.send.qa, cl-2.send.skill, b.maestro and the conductor
6. cl-2.security says yes to that exact commit
7. Dinis says yes in my session, with the version named

## The tag v0.2.82
- **Who:** no person. The deploy at GitHub makes it (`.github/workflows/deploy-pages.yml`, job `tag`)
- **When:** after every check of the deploy is green, and before the site is published: the job that publishes needs the job `tag`. So the skill cannot go live before its tag is there
- **I check it:** `git ls-remote --tags origin v0.2.82` names the pushed commit, before I say that the version is live. Then the clone command of the skill, as a reader would run it
- **If the deploy stops before the tag:** nothing is live, and nobody makes the tag by hand

## After it
The live version number, the main pages, the zip of the skill with its SHA-256, and one line to the conductor.
