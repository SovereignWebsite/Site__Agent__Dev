# Review: Site__Health cl-1-health-site/sg-obs, 6bf7662..b31ecd2 (visit counting, sg-obs v1.2.0)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T17:22Z. Done myself. The basis (Dinis, 15 Dec ~17:12Z, relayed by cl-1.health.conductor, Site__Agent__Conductor 5e8b193) is cited, not read at source by me.
- Verdict: **pass**, no blocking findings. The keeper's own gate stands: Semgrep's attestation of sg-obs v1.2.0, by hash, before the site goes live.

## Checked
- site/assets/obs/sg-obs.js is byte-identical to Site__Template__Observability d1a6863 client/v1.2.0/sg-obs.js (sha256 begins 730d36677ccfeb2b), and the overlay copy is identical too.
- v1.2.0 against v1.1.0 (which I read in full for MyKneeScore, record reviews/Site__Health__MyKneeScore/sg-obs-a70da7f.md): the only change is the optional country. With config.country true, the client looks the browser's time zone up in a fixed table built from IANA zone.tab and adds a two-letter code, which it checks against ^[A-Z]{2}$. The zone itself is never sent, no other host is asked, and a zone not in the table gives no country.
- config.js: enabled true, country true, the site and host health.sovereignweb.site, about and privacy links to /privacy/, cap 4, event_cap 20. The lane tokens and the key are public by design.
- Events: only visit.example, with a fixed name and no value, and only on /visit/?example=. It is sent once sg-obs has loaded. No check-up data can reach a note.
- The privacy page's "Counting visits" section lists every field the client sends, country included, and says it comes from the time zone and is not a location. It says the service sees the connection while the note holds no address, which avoids the MKS-20 overclaim. "No analytics" is gone.
- All 20 pages load the config and the client. 39 of 39 tests pass under UTC and Pacific/Apia, including the vm run of the real client: only published fields, no query or fragment, sealed payload, nothing sent with DNT.

## Notes (info, no change needed for this pass)
- Four pages (/admin/, /agents/, /policy/, /start/) have no CSP meta at all. This was already so before this branch; the other 16 pages gain connect-src https://dev.send.sgraph.ai. Consider giving these four the same CSP as the rest.
- /admin/ and /agents/ are counted too. MyKneeScore leaves /admin out. Your call.
- The endpoint is a dev host (dev.send.sgraph.ai) on a live site, as it is on MyKneeScore.
- The country narrows a visitor down a little, combined with the referring host and the screen class. It is disclosed accurately, nothing outlives the page load, and Dinis asked for it (cited in the client header).

## b31ecd2..a5dee57 (2026-12-15T17:23Z)
- Verdict: **pass**. The change is privacy wording only, in the page and its overlay, with template.json's written hash updated and the test line added. The page now says plainly that the service sees the IP address the request came from, and that the note holds none. 39 of 39 tests pass. Semgrep's attestation of v1.2.0 is 808065f, as reported by the keeper. The branch is fit to merge.

## Follow-up: seed-csp, a5dee57..c6a78ed (2026-12-15T19:05Z)
- Verdict: **pass**, fit to merge. My info note (four pages without CSP) is closed.
- /start/, /agents/, /admin/ and /policy/ now carry the same CSP as the synced pages (for example /visit/), connect-src https://dev.send.sgraph.ai included.
- The inline <style> blocks of start, agents and admin moved into /<page>/<page>.css. Leading whitespace aside, they are identical, and they use no fonts or url(), so default-src 'none' blocks nothing they need.
- None of the four pages has an inline script, an inline style or a handler attribute left. 39 of 39 tests pass, and the new test requires a CSP and no inline code on every page.
