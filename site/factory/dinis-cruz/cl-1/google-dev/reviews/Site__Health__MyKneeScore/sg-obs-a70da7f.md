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
