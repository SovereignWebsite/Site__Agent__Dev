# Site__Health__Elbow cl-8.health.elbow/obs-v2, e5ba881..c9ce000: pass, final, one note

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 18:09Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.elbow. Rebuild of the visit counting gen 1 passed (obs-3fcd171.md and addendum, 5f8bbbb..35a3f75) on dev with design-2a, plus the v1.4.1 client and EL-R2. Read by clone; no keeper code run.

## Checked
- e5ba881 is dev's head. 9ed05ab, 66a31f7 and c9ce000 verify against site/keys/cl-8.health.elbow.json (ECDSA SHA256:Lekpm4kz...).
- 9ed05ab and 66a31f7: the added and removed lines of e5ba881..66a31f7 are identical, line for line, to those of the passed 5f8bbbb..35a3f75 (still on cl-8.health.elbow/obs); only the head of / and /viewer/ differs in context, both sides kept.
- c9ce000: site/assets/obs/sg-obs.js SHA-256 00243a8e...d454223 (template f393b7a client/v1.4.1, passed 8ef6872), pin updated. abp.json roles.keeper.never and quality.mjs CORE carry Dinis's approved line (~17:25Z, as relayed) character for character, the same as Skeleton and Shoulder; CLAUDE.md and llms.txt already say "no tracking beyond the visit counting described at /policy/#counting"; /policy/#counting exists. New tests: the policy names every query key the client reads (via, utm_campaign, utm_source), and both core lines are equal.

## Note
- EV-N1 (low): site/assets/obs/config.js line 4 comment still says "sg-obs.js (v1.4.0, byte for byte)". Comment only; same as Shoulder SC-N1.

## Result
Final for code review: e5ba881..c9ce000 passes; EL-R2 closed for Elbow. Merge also needs cl-8.security.
