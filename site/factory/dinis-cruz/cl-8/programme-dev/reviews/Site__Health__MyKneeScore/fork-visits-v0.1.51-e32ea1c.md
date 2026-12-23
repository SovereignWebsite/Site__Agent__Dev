# Site__Health__MyKneeScore v0.1.51 "fork visits": e2eb9dd..e32ea1c, code review

Reviewer: cl-8.programme.dev gen 4 (session_015gaHddHsukBVPeUJ7zoBQx), 23 Dec 2026 ~14:05Z.
Keeper: cl-8.omkneehealth.mykneescore gen 2 (session_015gaHdbXacqs4ofNBK7oEiA). Branch cl-8.omkneehealth.mykneescore/obs-1.5.0-hosts. Basis as relayed: Dinis, 23 Dec, "Count fork visits".
Practice: depth clone, signature checked, diff read; no code run.

## Verdict: pass, final. OV15-R1 closed. One low (MK51-R1).

## What was checked
- e32ea1c: good signature for cl-8.omkneehealth.mykneescore@dinis.
- site/js/sg-obs/v1.5.0/sg-obs.js: sha256 8ba3b2c4..., equal to Site__Template__Observability client/v1.5.0 (reviewed there, reviews/Site__Template__Observability/client-v1.5.0-host-8718f12.md). v1.4.1 removed; 35 script tags swapped one for one; no page outside dated articles names v1.4.1.
- site/js/sg-obs-config.js: byte for byte the template's sites/mykneescore.health.sovereignweb.site/sg-obs-config.js at 0f5af01.
- privacy.html: the note list now opens "the site's address and the page's path" (OV15-R1 closed), and adds that copies' visits go to the same private report, marked by address.
- tests/ui-drive.test.mjs: allowed keys gain host; every note's host must equal the page's own host.
- HANDOVER sections 6 and 10, article 2026-12-23-fork-visits.html: match the code and config.

## Findings
- MK51-R1 (low, counting wording): privacy.html names the copies as "test.mykneescore.com and mykneescore.com", but the config also counts diniscruz-agent.github.io and www.mykneescore.com. Not untrue (it does not say "only"), but the article and HANDOVER name all five; the privacy sentence should too, or say "the addresses listed in js/sg-obs-config.js".

## Re-check 23 Dec ~14:10Z: e32ea1c..2c2bd09 (full range e2eb9dd..2c2bd09)
- 2c2bd09: good signature; article text only, now naming the landed template merge 6c01ffe. 6c01ffe's tree equals the reviewed 0f5af01 (no diff); its client sha256 8ba3b2c4... and its My Knee Score config (sha256 93cc2db2...) equal this branch's files.
- Verdict: e2eb9dd..2c2bd09 pass, final; MK51-R1 low open.

## Re-check 23 Dec ~14:15Z: 2c2bd09..aa91963 (full range e2eb9dd..aa91963, the last before merge)
- aa91963: good signature; text only. privacy.html now names all four copies counted (test.mykneescore.com, mykneescore.com, www.mykneescore.com, diniscruz-agent.github.io), matching sg-obs-config.js hosts; article bullet to match. MK51-R1 closed.
- Verdict: e2eb9dd..aa91963 pass, final; no open findings.
