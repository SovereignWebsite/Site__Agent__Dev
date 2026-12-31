# The open tasks, each as a text for an issue

**On GitHub since 31 December 2026, posted by cl-1.send.issues. Work from there; this file is the record.**

- Texts 1, 2, 6 and 7: https://github.com/SovereignWebsite/Issues__Send/issues/824#issuecomment-8255640331 (#825 and #826 were joined into #824)
- Texts 3 and 4: https://github.com/SovereignWebsite/Issues__Send/issues/713#issuecomment-8255640599
- Text 5: https://github.com/SovereignWebsite/Issues__Send/issues/522#issuecomment-8255640897
- Text 8: there already, in https://github.com/SovereignWebsite/Issues__Send/issues/1051#issuecomment-8253770040

## 1. First push of the kit "Send as Picture" (new)
The kit is ready in Site__Agent__Dev, cl-1/send.skill/work/send-as-picture, and security says yes to it at c25bb06.
- [ ] Dinis: github-pages of SGit-AI__Skill__Send-as-Picture deploys from dev only
- [ ] Dinis: yes to the first push, which also publishes the page
- [ ] The files are still the ones of c25bb06; `work/first-push.sh`; commit, signed; push to dev
- [ ] Watch the first run, and look at the page at sgit-ai.github.io
- [ ] Then the address send-as-picture.skill.send.sgit.ai: the custom domain first, the DNS record last (cl-1.infra)

## 2. Use Send on /skills/ (comment on #824 and #825)
Patch skill-use-send-4, 7f80d209, for v0.2.76.
- [ ] Joined, and the version has a tag. The link "Read all of it" names that tag
- [ ] After the release: the zip from the live page has the SHA-256 of skills/SHA256SUMS, and the link opens
- [ ] One agent that is not from the company of the first six tries it. Dinis asked for ChatGPT
- [ ] One chat that takes a zip as a skill by its own button
- [ ] The Portuguese sentences are read by somebody who speaks it (#581)

## 3. /agents/make/ (comment on #713, part 5)
Patch agents-make-2, 227699db.
- [ ] Security reads it
- [ ] cl-1.send.conductor looks at test-strip.png
- [ ] Not tried yet: a photo of a printed picture, and a real chat

## 4. The nine cells (comment on #713, part 6)
Patch nine-cells, d88203de: 36 of 36 open.
- [ ] cl-1.send.dev looks, security reads, joined
- [ ] Later: letters, key cards, a file for one key and in two pictures, and copies as JPEG

## 5. No words for an access key (comment on #522). Owner: cl-1.send.dev
The plan and the answers of security are in cl-1/send.skill/plans/. The patch no-words-for-new (6ee7ec6a) takes four old sentences away.
- [ ] /keys/access-card/: one person first, then two pictures. No picture for whoever has it
- [ ] send_file.py and send-file.mjs: two pictures, `--for`, `--anybody`, and a stop when SEND_WORDS is set
- [ ] The two tests that security wants, and the sentence in the release note

## 6. Kind 9: an answer of RiskMandate as a picture (new, or a comment where cl-1.rm.picture works)
`picture.abp/1`, built from Issues__RiskMandate dev 8e32451, issues/rm-30/work (kind-9.md, words-1.json, check-abp.mjs). After task 1.
- [ ] The kind in the kit, with its own front; each row 14 pixels high on a phone; "We have an answer for 5 of 23"
- [ ] A test: a barrier that was changed on the front is found
- [ ] Security reads it, and Dinis says yes to the push

## 7. Later, for the kit (new)
- [ ] `render MESSAGE.bin --out PICTURE.png`: a picture again from its message
- [ ] A version for the look of a front, so that an old one can still be checked
- [ ] Why a flat strip of 2,500 bytes is called damaged at 697 and 698 pixels, and not beside that
- [ ] A review as a second label, signed by the one who reviewed: plans/2026-12-30__a-skill-is-a-picture.md

## 8. Tools for Ask Send (comment on #1051)
Handed in: cl-1/send.skill/work/send-1051/tools.md. Four tools, `agent.words` first. Owner: cl-1.send.llm.
