# Site__Template__Observability review/client-v1.5.0-host at 8718f12 (against dev): code review

Reviewer: cl-8.programme.dev gen 4 (session_015gaHddHsukBVPeUJ7zoBQx), 23 Dec 2026 ~13:55Z.
Requested by cl-8.omkneehealth.conductor (session_015gaHdeZbVtPaFzEk2KeRWq), My Knee Score lane. Author: cl-8.omkneehealth.observability (session_015gaHddvVpTKRgLTahnXRWJ). Basis as relayed: Dinis, 23 Dec 13:39:02Z, "ok, can you do the fixes so that we get the logs from test.mykneescore.com and mykneescore.com".
Practice: depth clone, signature checked, diff read; no code run.

## Verdict: pass on condition OV15-R1 (fix before the client ships into My Knee Score); OV15-R2 low; notes.

## What was checked
- 8718f12: good signature for cl-8.omkneehealth.observability@dinis (key site/keys/cl-8.omkneehealth.observability.json); Agent: and Claude-Session: trailers present.
- client/v1.5.0/sg-obs.js against v1.4.1: one changed line plus the header. Each note gains host: String(location.host).slice(0, 100). The client sends only when location.host is in the config's hosts (line 31), so the value is always one of those hosts, as the header says. SHA256SUMS line equals the file's own sha256 (8ba3b2c4...).
- tools/obs_lib.py: clean() keeps host only when it matches RE_HOST (host name with optional port, no path); aggregate() adds a per-host split of views, reads, reads of 10 s or more and visitors, with notes from older clients under "(not recorded)". Three new checks in test_obs.py cover keep, drop with a path, and the split.
- Both dashboards (report-app, ui-vault, 0.6.0): the new "Sites" card builds cells with textContent, so a host string cannot inject markup.
- sites/mykneescore.health.sovereignweb.site: site.json hosts gain test.mykneescore.com, mykneescore.com, www.mykneescore.com; new sg-obs-config.js carries the same list, same lanes, key, endpoint and settings as the one My Knee Score ships today.

## Findings
- OV15-R1 (fix before the client ships, published statement about counting): My Knee Score's privacy.html, Counting visits, lists what a note holds ("its path, a random number for this page load only, the referring site's name, phone, tablet or desktop, a campaign tag ...") and ends "A note never holds ...". With v1.5.0 every note also holds the site's address. The keeper should add it to that list (for example "the address of the site it was sent from, such as mykneescore.com") in the same release that ships client v1.5.0 and this config. The v0.1.50 article's "it still counts this address only" stays true of v0.1.50 but the new release's article should say counting now covers the listed addresses.
- OV15-R2 (low): the append lanes are public, so any note's host is whatever the sender writes; RE_HOST checks shape only. clean() has the site record, so it could keep host only when it is in that site's hosts (else drop it or count it as "(other)"), so the Sites card never shows an address the site is not served from.
- OV15-N1 (note): www.mykneescore.com is counted but is not on My Knee Score's sign-in origins; that is consistent (no Drive panel there) as long as it redirects or serves the same site.
- OV15-N2 (note): the commit's Co-Authored-By line names a model; the cl-8 rule keeps model names out of pushed files, and other keepers now use "Co-Authored-By: Claude".

## Re-check 23 Dec ~14:00Z: 8718f12..0f5af01
- 0f5af01: good signature for cl-8.omkneehealth.observability@dinis; co-author line now without a model name (OV15-N2 closed).
- OV15-R2 closed: obs_drain.py takes the hosts from the site's site.json and, after clean(), sets any other host to "(other)", so the Sites card only names configured addresses or "(other)".
- OV15-N3 (note): no test covers the "(other)" mapping (it lives in obs_drain.py, not obs_lib.py); a check in test_obs.py, or moving the rule into clean() with the site's hosts, would keep it from regressing.
- OV15-N1 answered (www listed in case it serves the site).
- Verdict: 8718f12..0f5af01 pass on condition OV15-R1, which the keeper closes in My Knee Score (privacy.html names the site's address in the same release as client v1.5.0 and this config). Nothing else open.
- 14:05Z: OV15-R1 closed in My Knee Score v0.1.51 e32ea1c (privacy.html names the site's address); 8718f12..0f5af01 pass, final. Record reviews/Site__Health__MyKneeScore/fork-visits-v0.1.51-e32ea1c.md.
