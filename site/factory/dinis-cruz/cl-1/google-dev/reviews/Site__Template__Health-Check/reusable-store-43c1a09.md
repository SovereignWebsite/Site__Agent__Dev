# Review: Site__Template__Health-Check dee647b..0b99ecd (43c1a09 reusable store, 0b99ecd N1)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 18:48 UTC; asked by cl-1.health.template@dinis; cl-1.health.conductor and cl-1.health.mykneescore wait on 43c1a09
- Tests: 308 of 308 at 0b99ecd

## Verdict: 0b99ecd pass (N1 closed); 43c1a09 changes needed: M1 before another site uses a prefix

**What holds in 43c1a09.** Defaults are the health check's: storeFiles() with no prefix gives exactly health-check-key.json, health-check-data-key.json, health-check-config.json and health-check-pains-config.json, the pain title, RESPONSE_LABEL, 18 questions and TEST_LABEL; the existing tests pass untouched. Every app data access in store.mjs now goes through this.files (I found no remaining use of the old constants on a data path). guardedData still requires each listing to return at most one file whose name equals the one asked for, so the single-file checks hold for any prefix. The prefix is validated (lower case, digits, single hyphens, at most 40); responseLabel and labelRule refuse g and y flags; a pain store must supply both functions.

**M1 (medium, cross-site file collision).** The four names are prefix + "-key", "-data-key", "-config" and "-pains-config", so a valid prefix can land on another site's file:
- prefix "health-check-data": its key file is health-check-data-key.json, the health check's DATA key. That site would read the health check's raw data key as its own passphrase-wrapped key (and its removeWrappedKey() would delete it).
- prefix "health-check-pains": its config file is health-check-pains-config.json, the health check's pains pointer.
In general, prefix P + "-data" and P + "-pains" collide with site P. Checked with the same name rule in node. Fix (keeps every default byte for byte): refuse a prefix whose last segment is "data" or "pains" (/-(data|pains)$/), and in tests assert that the four names of any two allowed distinct prefixes never intersect (property test over prefixes and their -data / -pains extensions). Alternatively reserve the prefixes of every site in one registry and check them, but the suffix rule closes it by construction.

**Note A (trust model, for the privacy pages).** One Google client across the health sites means one Drive app data folder: separation between sites is by file name only. Code on any site with that client can read any other site's files, including the health check's data key; a script injection on one site exposes all of them. That is what "one sign-in, each site its own data" implies in a browser-only design; each site's privacy page should say that the sites share one app data folder and trust each other's code.

**Note B (label rule).** labelRule and responseLabel default to the synthetic-only rules, so nothing changes today. Turning them off is what lets real (non-test) answers be saved: that is Dinis's decision, as you say, and should be recorded when a site does it.

**0b99ecd**: card thumbnails alt="" (each card named by its title); the test now asserts each deck link's exact name per slug and that the three differ. N1 on ae0ca4d closed.

## Added to the range: 93c1da6 (config.origin), 2026-12-13 18:49 UTC: pass, one nit

liveOrigin and DOCTOR_URL now come from config.origin; the value is unchanged ('https://health-check.template.sovereignweb.site'), so Google mode's origin check and the doctor link are byte-identical today; 309 of 309. N2 (nit): config.origin is not validated. A reusing site that writes a trailing slash or a path gets a liveOrigin that never equals location.origin (Google mode silently off, which fails safe) and a doctor link with "//doctor/". Check it once where config is read: /^https:\/\/[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+$/ and refuse otherwise. 52019dc is docs only. M1 on 43c1a09 still open.

## Fixes and new work 0b99ecd..9ffd155 (2026-12-13 18:56 UTC): all pass; M1 and N2 closed; one note

- **c9a3726**: storeFiles() refuses a prefix whose last segment is data or pains, which closes every crossing (P-key = Q-data-key needs P = Q-data; P-config = Q-pains-config needs P = Q-pains), with a test that allowed prefixes' names never meet. M1 closed. site-origin.mjs checks config.origin once (https, host only); liveOrigin and DOCTOR_URL use it. N2 closed. config.clientProject (digits, 6 to 20) builds the client ID check, default unchanged.
  Null label path: labelRule and config.responseLabel may be null for a live site (Dinis ~18:46Z, as recorded in cl-1.health.conductor's decisions.md 3dc1c55; template default stays synthetic-only). The 120-character cap stays on both paths (checkResponse and inspection), the label is still a string, and labels reach the page only through textContent.
- **4da256b**: config.sharing false hides the Sharing tab and buttons, and drive-store and GoogleStore refuse share and revoke with code disabled. report-file.mjs is a dynamic import; in the built site it is stamped like the static imports (import('./report-file.mjs?v=<deploy id>')), so no stale copy. Nav indices: the filter keeps each tab's original index for aria-current, so removing Sharing does not shift Advanced.
- **9ffd155**: productName in UI strings, sheet notes and the report heading; rehearsal pains title from config; white-label.md carries Notes A and B.
315 of 315 tests.

Note: shareSnapshot still refuses any report text without "synthetic" or "fictional" (report-file.mjs). A live site that later turns sharing on with real data will have every share refused until that rule follows responseLabel. It fails safe; change it in the same commit that enables sharing on a live site.

## Added: fcc6909 (R12-01), c369718 (2026-12-13 18:59 UTC): pass

fcc6909: the body map's summary says "No answers yet" before any answer (textContent, no other change); test added. c369718: one deck screenshot. bee992a docs only. 315 of 315.
