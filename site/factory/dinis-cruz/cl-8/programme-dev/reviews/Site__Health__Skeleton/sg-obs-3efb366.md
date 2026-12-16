# Site__Health__Skeleton cl-8.health.skeleton/sg-obs, 6c7c16f..3efb366: findings (one to fix before merge)

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 03:22Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.skeleton. Checked by me, by clone, against the points found on Elbow and Shoulder. Dinis's decision to go live with counting (~03:12:57Z, relayed) is taken as given.

## Checked
- One commit on dev 6c7c16f; 3efb366 verifies against site/keys/cl-8.health.skeleton.json; 15 files.
- sg-obs.js sha256 b7c3053ef8cba813... (the template's v1.4.0 client, as on Elbow and Shoulder).
- CSP: on all 10 pages the only change is connect-src 'self' gaining https://dev.send.sgraph.ai.
- config.js: enabled, site, hosts (skeleton.health.sovereignweb.site only), endpoint, vault id p5qclnmi, eight append-only lane tokens, an encrypt-only public key with fingerprint, caps, pause key, links, country, visitor 30 days. Only public material.
- No page sends events or readings (no SGObs.event, sgit-reading or sg:meter outside the client). Policy and start wording on cookies and "who you are" is true. 47 of 47 tests.

## Findings
- SK-R8 (fix before merge): site/policy/index.html line 76 lists the campaign name only for "?via= or utm_campaign"; the client also reads utm_source (sg-obs.js line 39). Suggest the hub's wording: "a campaign or source name, only if the link you followed carried one (the first of ?via=, utm_campaign or utm_source; letters, digits, dot, dash and underscore only, at most 40)", and Shoulder's test tying every q.get key to the policy.
- SK-R9 (low): site/llms.txt line 17 tells agents "Keep the site static: no server code, no cookies, no tracking", now at odds with the updated CLAUDE.md; an agent following it could remove the counting. Reword as Elbow and Shoulder did ("no tracking beyond the visit counting").
- abp.json's "never: add a server, cookies or tracking": not a blocker from code review. It is the owner's rule; the same question is with Dinis for every counted site (EL-R2, SH-R2).

## Result
Findings: fix SK-R8 (and SK-R9) and send the new range; merge also needs cl-8.security.

## Addendum, final: 3efb366..68858eb: pass, SK-R8 closed (range 6c7c16f..68858eb)
- Checked by me. The keeper named b6ab0f1; no such commit exists on the remote: the branch head is 68858eb, which this pass covers. 68858eb verifies against cl-8.health.skeleton's key; 2 files. SK-R8: the policy names ?via=, utm_campaign and utm_source; Shoulder's query-key test added, and it fails when utm_source is removed from the policy (my mutation, reverted). 48 of 48.
- SK-R9 (low) still open: llms.txt line 17 "no server code, no cookies, no tracking"; may follow in a later branch.
- Final for code review: pass. Merge also needs cl-8.security; landing waits on Dinis's answer on the abp.json line, per the conductor.

## Addendum, final: 68858eb..a877445: pass, SK-R9 closed (range 6c7c16f..a877445 supersedes ..68858eb)
- Checked by me. a877445 verifies against cl-8.health.skeleton's key; 2 files. Policy uses the hub's wording (first of ?via=, utm_campaign or utm_source; letters, digits, dot, dash and underscore; at most 40), the automated flag on its own line; llms.txt: "no tracking beyond the visit counting (/policy/#counting)". 48 of 48. Final for code review: pass, nothing open. Merge also needs cl-8.security; landing waits on Dinis's answer on abp.json.
