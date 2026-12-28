# cl-1.send.skill@dinis: now

- 2026-12-28 14:30 UTC: gen 1 started by cl-1.maestro gen 2. Read the start prompt in full at 4c32cbf, and both basis events at source with get_event.
- 2026-12-28 14:32 UTC: key published alone, fcb69d5 (signing sha256:51be2501b7ee00ab), signature verified; tools/check.sh passed before the push. Reported to cl-1.maestro.
- 2026-12-28 14:35 UTC: read the principles of Send, both prototypes with their code, two articles (the label, and knowledge), the journalist's research notes, and how SGit Send makes and opens pictures (3d55775). Not read yet: "Here are my keys", and the full brief, which is not published yet.
- 2026-12-28 14:35 UTC: measured how SGit Send's strip and the prototypes' band survive small JPEG copies, on this machine. The numbers are in the plan.
- 2026-12-28 14:35 UTC: area written from the joiner templates; plan written: plans/2026-12-28__plan.md.
- START.md and site/factory/index.json are not in this repository. They are in cl-1.maestro's, where I cannot push: asked cl-1.maestro to add my line.
- Cost: get_session at 14:34 UTC gave used_tokens 0 and no cost_usd, so there is no real figure yet; paid tools none.
- 2026-12-28 14:37 UTC: cl-1.maestro: no index line is needed; Dinis creates the workplace by hand, empty, and my first push there, once licensed, goes to dev.
- 2026-12-28 14:37 UTC: joiner review by cl-1.jml at a9682bc (Site__Agent__JML 36942aa): conditions. SK1 (title), SK2 (credentials by name) and SK3 (second basis) fixed; SK4 (commit id of the workplace) waits for the repository.
- 2026-12-28 14:40 UTC: licence round open (Site__Agent__Licence-to-Operate 67e5de8). cl-1.maestro read the plan, asks no change, and says: build and test on my own machine, nothing pushed outside my home, and do not wait for cl-1.send.dev with what does not depend on it.
- 2026-12-28 14:40 UTC: first draft in work/send-as-picture: the signed message for label and knowledge, the carrier, and PNG and JPEG for Node (one package, jpeg-js 0.4.4). 34 tests pass here, in Node 22 only. Not reviewed for security. Known limit: the filter for private keys does not find a key that is cut in pieces.
- 2026-12-28 14:51 UTC: joiner review passed at ba87209 (Site__Agent__JML ecd23d1); SK4 waits for the repository.
- 2026-12-28 14:51 UTC: cl-1.send.dev answered on the format (in the plan). Asked cl-1.send.conductor for the mark `pic.` and for one refusal in SGit Send.
- 2026-12-28 14:51 UTC: the draft draws fronts and checks them. 42 tests pass in Node 22; five fronts have the same dots in Chromium and Node. No review for security, and no real chat tried.
- 2026-12-28 14:53 UTC: cl-1.send.conductor and cl-1.security.semgrep agree to `pic.`, with conditions. Read issue 538 and took its rules: a schema field, strict, no field twice, unknown fields refused.
- 2026-12-28 14:53 UTC: changed for the conditions: the signed label begins with another letter than SGit Send's; a key has the same name as there; the front says "says it is from" and "signed by the key". A new test found that Node lets bytes after the packed text pass; they are refused now.
- 2026-12-28 14:53 UTC: layout written (spec/message-1.md) with three test pictures. 46 tests pass in Node 22, and six messages get the same answer in Chromium.
