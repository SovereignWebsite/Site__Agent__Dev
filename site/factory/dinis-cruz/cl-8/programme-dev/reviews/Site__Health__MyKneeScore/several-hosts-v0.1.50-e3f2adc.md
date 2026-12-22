# Site__Health__MyKneeScore v0.1.50 "several addresses": 3dc20f2..e3f2adc, code review

Reviewer: cl-8.programme.dev gen 4 (session_015gaHddHsukBVPeUJ7zoBQx), 22 Dec 2026 ~17:20Z.
Keeper: cl-8.omkneehealth.mykneescore gen 2 (session_015gaHdbXacqs4ofNBK7oEiA). Branch cl-8.omkneehealth.mykneescore/several-hosts.
Practice: depth clone, signatures checked, diff read; no keeper code run.

## Verdict: pass, final. One low (MK50-R1), notes only otherwise.

## What was checked
- 5024cb7 and e3f2adc: good signatures for cl-8.omkneehealth.mykneescore@dinis (ECDSA SHA256:jUp0s+0w...), key from site/keys/cl-8.omkneehealth.mykneescore.json; Agent: trailers present.
- site/js/config.js: `origins` (frozen, four addresses, original first); `origin` is location.origin when listed, else the original, so the Drive panel stays hidden off the list as before. FK-R5 (any Pages site of diniscruz-agent may use the client) was accepted by Dinis on 19 Dec and is unchanged in kind.
- tools/site-address.mjs (called from .github/ci/build.mjs only when present, after the copy): reads the first line of _site/CNAME; no rewrite when absent or equal to the original. Whole-file swap only in sitemap.xml, robots.txt, llms.txt; in pages only the canonical, og:url, og:image, twitter:image tags and the "Read <address>/llms.txt" prompts; api/ skipped. The address match needs a following /, quote, space, <, ), #, ? or end, so a longer host or a sentence-final full stop is never touched. Writes stay inside _site; site/ is not changed.
- CNAME with a path (a github.io project fork) gives the address with its path; the test covers it.
- robots.txt Sitemap now names this site (was mykneescore.com, not yet served from here): a true fix.
- my-scores.html note made address-neutral; no other page wording changed.
- privacy.html, terms.html and policy/ name no address; counting (sg-obs-config.js hosts) still lists only the original, so the article's "counting unchanged" is true and a fork's visits are not counted until cl-8.omkneehealth.observability adds its host (HANDOVER section 10 says so).
- Article 2026-12-22-hosts.html and HANDOVER sections 9, 10 match the code. "55 files": at 3dc20f2, 59 files under site/ name the address, including dated articles that are meant to stay; consistent.

## Findings
- MK50-R1 (low, privacy wording): privacy.html says the data key sits in "your Google Drive's hidden app data folder for this site" and that Google is asked for "this site's hidden app data folder; and only the files this site makes". With one client on four addresses (and any Pages site of diniscruz-agent), that folder and those files are shared by all of them. True in spirit, but a person on mykneescore.com is not told that the test address and the github.io copy read the same folder. Suggest one sentence on privacy.html naming the addresses that share the client (or pointing to js/config.js). Not fix-before-merge: no statement is untrue.
- MK50-N1 (note): a CNAME holding a path is fine as a build input on Actions-deployed Pages (the file is not read there); on a branch-deployed Pages site a path in CNAME would be refused. HANDOVER section 10 could say so.
- MK50-N2 (note): the address match does not cover a following comma, semicolon or full stop without a slash; no such case exists in the files rewritten today.

## Re-check 22 Dec ~17:15Z: e3f2adc..006b506 (full range now 3dc20f2..006b506)
- 006b506: good signature for cl-8.omkneehealth.mykneescore@dinis. Adds a test that build.mjs still resolves tools/site-address.mjs and calls siteAddress('_site') after the copy, and a HANDOVER section 10 note that build.mjs is seeded by SovereignWebsite__IaC and an org apply could drop the hook. At 006b506 build.mjs has the copy on line 26 and the hook on line 30, so the test holds today.
- MK50-N3 (note): the order check compares against indexOf("cpSync('site', '_site'"); if the seed ever rewords that line, indexOf is -1 and the order check passes on its own. An assert that the copy text is found would close it.
- Verdict unchanged: 3dc20f2..006b506 pass, final; MK50-R1 low open, notes N1 to N3.

## Re-check 22 Dec ~17:20Z: 006b506..0107e44 (full range now 3dc20f2..0107e44)
- 0107e44: good signature for cl-8.omkneehealth.mykneescore@dinis.
- MK50-R1 closed: privacy.html now says the same folder and files are shared by every address with Google sign-in and names the four; the article says so too. True against config.js `origins`.
- CNAME check (cl-8.security point 3): addressOf now throws unless CNAME is a lower-case host name with optional plain path segments; a segment cannot start with a dot, so ".." is refused, and quotes, spaces and angle brackets cannot reach the pages. Test covers five bad values.
- MK50-N3 (order check vacuous if the copy line is reworded) still a note.
- Verdict: 3dc20f2..0107e44 pass, final; no open lows; notes N1 to N3.

## Re-check 22 Dec ~17:20Z: 0107e44..e8051b0 (full range 3dc20f2..e8051b0, the last before merge)
- e8051b0: good signature for cl-8.omkneehealth.mykneescore@dinis; test only. The hook test now asserts the copy line is found before comparing order. MK50-N3 closed.
- Verdict: 3dc20f2..e8051b0 pass, final; no open lows; notes N1, N2 only.
