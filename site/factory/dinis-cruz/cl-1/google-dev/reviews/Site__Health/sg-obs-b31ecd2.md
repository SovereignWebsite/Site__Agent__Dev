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

## sg-obs-vid: a5dee57..87cfeb8 (sg-obs v1.3.0, visitor id) (2026-12-15T19:08Z)
- Verdict: **pass on the code**, with two wording fixes (HS-OBS-1, HS-OBS-2) and one question that is not code (HS-OBS-3). The basis (Dinis, 15 Dec 19:03:23Z, quoted in the client header) is cited, not read at source by me.
- site/assets/obs/sg-obs.js and the overlay copy are byte-identical to Site__Template__Observability f7fc585 client/v1.3.0 (sha256 begins f7be46cfd42d05b9).
- The only change from v1.2.0 (TZ table aside) is the visitor id. With config.visitor true, it is 8 random bytes (16 hex characters) from crypto.getRandomValues, kept in localStorage 'sg.obs.vid'. It is read or made only when whyNot() is empty, so never under DNT or GPC, never while paused and never on a copy of the site that does not count. Pause deletes it.
- Info: the panel's preview of the note due on leaving also calls common(), so opening the panel can create the id a moment before the read note is sent. That changes nothing, because that note would carry it anyway.
- 39 of 39 tests pass.
- HS-OBS-1 low (wording): the privacy page says "16 letters and digits". The id is hex (0 to 9 and a to f). Say "16 characters (0 to 9, a to f)", or "a random code".
- HS-OBS-2 medium (wording, in the library): with vid, the notes are no longer anonymous but pseudonymous. One stored code links every visit of this browser: pages, times, referring hosts, country and screen class. The panel's own text in sg-obs ("each send one sealed, anonymous note") and this site's config comment ("an anonymous visitor id") say anonymous. The privacy page's "without knowing who you are" is fair. Say "a random code that links your visits from this browser", and drop "anonymous" where vid is on. The panel line belongs to cl-1.observability (Site__Template__Observability), so I am passing it on there through the keeper.
- HS-OBS-3 (not code, for Dinis through the decisions path): a lasting identifier stored on the visitor's device for counting falls under the device-storage rules in the UK and EU (ePrivacy and PECR, which cover localStorage as well as cookies). Whether an exemption applies, or consent is needed first, is a legal question I cannot settle. On a health site, where the code links one browser's visits to health pages over time, it is worth asking before this goes live. Today the design is on with an opt-out (Pause), and off under DNT or GPC.

## sg-obs-131: a5dee57..e4fd54a (sg-obs v1.3.1, visitor false) (2026-12-15T19:13Z)
- Verdict: **pass**, fit to merge. site/assets/obs/sg-obs.js and the overlay copy are byte-identical to Site__Template__Observability client/v1.3.1 (sha256 begins a188ce57f7996595).
- Against v1.3.0, only wording changes: the header, and the panel line, which says pseudonymous when visitor is true and keeps "anonymous" when it is false (HS-OBS-2 fixed in the library).
- config.js sets visitor false and keeps country true, so the client behaves as v1.2.0: no sg.obs.vid is read or written. The privacy page is unchanged and still accurate. 39 of 39 tests pass.
- HS-OBS-1 and HS-OBS-2 are fixed on the parked branch sg-obs-vid (f84be5b). HS-OBS-3 is with cl-1.decisions and Dinis, as the keeper reports.

## sg-obs-140: 67e7ace..2edbbfc (sg-obs v1.4.0, visitor id on) (2026-12-15T22:12Z)
- Verdict: **pass** on the code and the wording. HS-OBS-3 is answered by Dinis: "Add the visitor id to the policy, since we're not capturing any sensitive data". That is relayed by the keeper as ~22:09Z and in the client header as 22:08Z; I have not read it at source.
- site/assets/obs/sg-obs.js is byte-identical to Site__Template__Observability 6c57829 client/v1.4.0 (sha256 begins b7c3053ef8cba813).
- Against v1.3.1:
  - The id is stored as {id, made} and replaced after visitor_days (here 30, clamped to 1 to 365). Only the id is sent, never the day.
  - A bare v1.3 value is replaced.
  - With DNT or GPC, any stored id is deleted on every page load.
  - The panel states the lifetime.
- config.js: visitor true, visitor_days 30, country true.
- The privacy page carries HS-OBS-1 and HS-OBS-2: hex, and "not anonymous, only free of who you are". It also states the day kept, the 30-day replacement and the deletion under DNT or GPC. 44 of 44 tests pass.
- Note for the record, not a code finding: Dinis's reason ("not capturing any sensitive data") speaks to the content of the notes. The UK and EU device-storage rules (PECR and ePrivacy) turn on storing an identifier on the device, whatever it holds. The 30-day lifetime, deletion under DNT and GPC, the Pause switch and the plain privacy text reduce the exposure, but whether consent is needed remains a legal judgement. I said so in my own session.
