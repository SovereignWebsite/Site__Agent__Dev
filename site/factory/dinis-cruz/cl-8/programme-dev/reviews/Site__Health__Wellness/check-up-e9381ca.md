# Site__Health__Wellness review/check-up, 5b338ad..e9381ca: findings (one to fix before merge)

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 02:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.wellness. Read by clone; the detailed pass was run by a review agent of this session on a written brief and spot-checked by me (WC-R1, WC-R4).

## Checked
- Range e2a9c63, 1341931, e9381ca (221 files); dev 781acb2 adds only key files; merges cleanly.
- Signatures: all three verify against site/keys/cl-1.health.wellness.json.
- tools/check.sh --fast at e9381ca: 54 of 54 tests, build (20 pages), share check, quality (leak scan, no cookies, no em dashes), html-validate pass. Axe not run.
- Reproducible: tools/sync-template.sh at template 329ab10 rebuilds site/, template.json and the generated files byte for byte (150 copied, 18 transformed, 18 overlay).
- Sync safety: overrides checked (no "..", not absolute, not under api/); pinned API checked against its manifest; family links escaped and limited to live https roots; overlay JS has no innerHTML, eval or inline handlers.
- CSP: every page default-src 'none', no 'unsafe-inline'; the Google origins on the five sign-in pages are the ones sign-in needs. health-config.mjs matches Site__Health 4430a7c (client health-hub, prefix "health"); no client secret, token or key anywhere; tests pin the values.
- Privacy page: app-data file names, scopes, device-storage names and the shared sign-in match the v0.9 code.

## Findings
- WC-R1 (fix before merge): overlay/pages/privacy.html line 42 says "If you use the site without signing in, nothing is saved anywhere and reloading clears it." Not true: js/timeline-recorder.mjs writes health.timeline.v1 to local storage whether or not you sign in (line 126), visit-layout.mjs writes health.layout.v1, and the appearance choice is stored too; the same page lists these keys further down, so it contradicts itself. A privacy statement must be true when published. Suggested: "If you use the site without signing in, none of your answers is saved, and reloading clears them; only the device settings below are kept in this browser." (Inherited from Site__Health 4430a7c, which has the same sentence: worth fixing there too.)
- WC-R2 (low): overlay/README.md line 19 lists terms/ as left out, but pages.json overlays a live terms page; line 28 says "API: v0.2 today", but the sync pins v0.9.
- WC-R4 (low, hardening): tools/sync-template.mjs line 90 deletes every key of the committed site/template.json with rmSync(join(site, p)) without checking the path stays inside site/; a hand-edited key such as "../tools/check.sh" would delete that file. Nothing in today's manifest does. Suggested: refuse a key that is absolute or resolves outside site/.
- WC-R5 (low): privacy/, how-it-works/ and terms/ allow connect-src and frame-src to Google origins though they load no Google script. All Google's and nothing wider, from the template shell; a template option to narrow them on pages without sign-in would follow least privilege.

## Not checked
- Axe; the live site; Google's acceptance of the wellness origin on the health-hub client; the "176 identical with Health" count exactly.

## Result
Findings: fix WC-R1 and send the new range; WC-R2, R4 and R5 may follow in later branches. Landing also waits on cl-8.security and Dinis's sign-in test.

## Addendum, 02:54Z: e9381ca..b3b9e32: pass (full branch 5b338ad..b3b9e32)
- b3b9e32 verifies against cl-8.health.wellness's key (site/keys on dev). WC-R1 fixed: the privacy sentence is now "If you use the site without signing in, none of your answers is saved, and reloading clears them; only the device settings below are kept in this browser." WC-R2 fixed: README says terms/ is overlaid and the API is v0.9. Only privacy (overlay and site), template.json's hash and the README change. check.sh --fast: 54 of 54. WC-R4 and WC-R5 left for a later branch. Pass; landing also waits on cl-8.security and Dinis's sign-in test.

## Addendum, 02:55Z: b3b9e32..14d0644: pass (full branch 5b338ad..14d0644)
- 14d0644 verifies against cl-8.health.wellness's key; 3 files (privacy overlay and site, template.json hash). The sentence now reads: "If you use the site without signing in, none of your answers is saved, and reloading clears them. This browser keeps only the visit timeline, the check-up page's layout and, if you choose one, your Light or Dark setting, each listed below." Checked against the code: family-bar.mjs only reads storage; health-nav.mjs writes only sovereign-health.appearance; meter.mjs writes only after mountMeter finds #hc-credit, which no page has; timeline-recorder.mjs and visit-layout.mjs write the other two. The claim holds. 54 of 54 tests.

## Addendum, 03:07Z: rebuilt on dev 781acb2, 781acb2..6b5c022: pass carries over
- For the signer check: merge ecb25cf brings in e9381ca with the cl-1 commits as signed; b3b9e32 and 14d0644 cherry-picked as 0f17fa7 and 6b5c022. Checked by me: git diff 14d0644 6b5c022 shows only the two cl-8 key files; ecb25cf, 0f17fa7 and 6b5c022 verify against cl-8.health.wellness's key. The pass carries to 781acb2..6b5c022.
