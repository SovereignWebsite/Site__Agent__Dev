# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/sg-obs, fddf6dd..a70da7f (sg-obs v1.1.0 counting, events, privacy)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T16:43Z. Done myself. The basis (Dinis, 15 Dec 16:05Z, "observability with a panel showing what is sent, to go live") is cited from the keeper's commit message. I have not read it at source.
- Verdict: **pass with two wording fixes before it goes live** (MKS-19, MKS-20). The code matches what the privacy page lists.

## Checked
- The client: site/js/sg-obs/v1.1.0/sg-obs.js sha256 begins c3685243ea2f6770, as stated. I read all 216 lines. A note holds what privacy.html#counting lists:
  - path (no query or fragment), pv (random per page load), ref (host only, or "self"), the screen class, via (a campaign tag, from a fixed character set) and agent (a bot class derived from the user agent; the user agent itself is never sent)
  - visible_s and scroll on leaving
  - for events, name and value
- Every note is sealed (RSA-OAEP plus AES-GCM) to the recipient key and POSTed with credentials 'omit', no-referrer and no-store. Nothing is sent with Do Not Track or GPC, on a host not listed, or when paused. The panel shows each note before sealing. Only the pause flag is stored.
- Events: quiz.started and quiz.finished (no score), signin.started, signin.ok and signin.failed (no error text), and drive.read as a time bucket. Names and values are fixed words, which the client's own regexes enforce. No answer, score, id or email can be sent.
- CSP: connect-src adds only https://dev.send.sgraph.ai. The scripts are served from this host, script-src stays 'self', and /admin/* has no client.

## Findings
- MKS-19 medium (privacy wording contradicts itself): privacy.html line 86 still reads "No cookies, no tracking, no analytics ... Your browser contacts Google only when you choose to sign in or save ... Neither sends us anything about you." Since this commit every public page sends counting notes to dev.send.sgraph.ai. Reword it, for example "No cookies, no advertising or cross-site tracking; anonymous counts as below". Also say that the browser contacts dev.send.sgraph.ai on every page, unless counting is paused or Do Not Track or GPC is on.
- MKS-20 medium (overclaim): #counting says "Never ... your IP address". The note holds none, but each note is a request from the person's browser to dev.send.sgraph.ai, which, like any host, sees their IP address. The panel's "no IP address from us" is accurate; the privacy page is not. Say: "The note holds no IP address; like any web host, dev.send.sgraph.ai sees the address a request comes from." Do not add whether SG/Send logs it, unless its keeper says so.
- MKS-21 low: drive.read times only the main sheet's history(), not the paper sheet, and fires again on every readAll (after each edit or delete). The page cap of 20 bounds it. Say "reading your scores" means the main results, or move the timing to cover both.
- Info: the endpoint is a dev host (dev.send.sgraph.ai) on a live health site. If a production host follows, the config, the CSP on 34 pages and the privacy line all change together.

## Re-review: a70da7f..15260ce (2026-12-15T16:49Z)
- Verdict: **pass**, fit to go live. Only privacy.html changed. MKS-19, MKS-20 and MKS-21 are closed.
- MKS-19: the opening line now reads "No cookies, no advertising, no cross-site tracking; anonymous counts only" and names dev.send.sgraph.ai, with a link to #counting.
- MKS-20: "A note never holds ... your IP address" now sits beside "The store, like any web server, sees the address each request comes from." This is accurate, and it claims nothing about logging.
- MKS-21: the timing is now worded as "reading your saved test results in My area".

## sg-obs-country: e8e2c4f..c4e6a50 (2026-12-15T17:31Z)
- Verdict: **pass**, fit to merge. The basis is cited from cl-1.health.conductor's decisions.md 5e8b193, which I have not read at source.
- site/js/sg-obs/v1.2.0/sg-obs.js is byte-identical to Site__Template__Observability d1a6863 v1.2.0, the client I checked for Site__Health (reviews/Site__Health/sg-obs-b31ecd2.md). v1.1.0 is removed, all 34 pages point at v1.2.0, and nothing still names v1.1.0. The config adds "country": true.
- Privacy: the country is described as a two-letter code estimated in the browser from the time-zone setting. The zone itself is not sent, UTC sends none, and it is not a location. The never-holds list now says "precise location" rather than "place", so it no longer contradicts the country.
- Debug panel: it lists sg:obs.sent notes through debugLog, so they are masked, and only when debug mode is on.
- 58 of 58 tests pass. The UI test checks GB under Europe/London and the allowed keys.

## visitor-id: f1bae93..a98675c (sg-obs v1.4.0, visitor code on) (2026-12-15T22:22Z)
- Verdict: **fix before live** (MKS-24, wording). The code passes. The basis (Dinis's decision, conductor's session ~22:08Z) is cited, not read at source by me.
- site/js/sg-obs/v1.4.0/sg-obs.js is byte-identical to Site__Template__Observability 6c57829 v1.4.0 (sha256 begins b7c3053ef8cba813), which I checked for Site__Health (reviews/Site__Health/sg-obs-b31ecd2.md). All 34 pages are repinned and no page names an older version. The config has visitor true, visitor_days 30 and country true.
- The #counting paragraph describes the code accurately: pseudonymous, local storage, not a cookie, made only when a note is sent, replaced after 30 days, deleted under DNT or GPC and by Pause. The never-holds list no longer claims "no identifier that outlives the page". 59 of 59 tests pass.
- MKS-24 medium: three other lines on privacy.html still say the counts are anonymous:
  - line 86, "anonymous counts only";
  - line 112, "send the anonymous counts";
  - line 113, "each page sends small anonymous notes".
  - With the visitor code on, the notes are pseudonymous (HS-OBS-2), so these contradict the paragraph below them. Reword, for example: "counts that carry no name, email or account, and a random visitor code (see Counting visits)".
- 2026-12-15T22:24Z: rebased as 102b2b3 on 211e0ab, with the same patch as a98675c (diff of diffs empty). MKS-24 is still open: privacy.html still says "anonymous" in 3 lines.
- 2026-12-15T22:28Z: 102b2b3..41847fd: **pass**, MKS-24 fixed. privacy.html no longer calls the counts anonymous anywhere (0 matches). The three lines now say "visit counts with no name, email or account" and "a random visitor code". 59 of 59 tests pass. visitor-id (211e0ab..41847fd) is fit to merge, after restore-credits.
