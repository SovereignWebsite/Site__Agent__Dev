# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/debug-mode, fddf6dd..2464725 (debug panel)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T16:13Z. Done myself, with a probe of mask() (scratchpad). The basis ("asked by Dinis") is relayed by the keeper. I have not read it at source.
- Verdict: **pass with one fix before merge** (MKS-16). MKS-17 should be done too. The rest is low or info.
- Evidence: 54 of 54 tests pass. The panel is built with textContent only, keeps its entries in memory (capped at 300, each body cut to 20,000 characters) and sends nothing. The fetch wrapper is installed only when the switch is on.

## Findings
- MKS-16 medium (reproduced): the raw data key is shown and saved. The data key lives in app data as { version, kind: 'health-check-data-key', key, raw: <base64 of the 32-byte AES key>, created } (crypto.mjs dataKeyRecord). The store reads it, and writes it when first made, through G17's Drive calls, which go through the wrapped fetch. mask() covers Bearer values, ya29 tokens and access, refresh and id token fields, but not "raw". My probe with a real-shaped record printed the raw key unmasked. So the panel shows the key that opens every past and future answer, and Save writes it into mykneescore-debug.json in Downloads, a file likely to be shared for troubleshooting. Decrypted results are shown by design, but the key is worse: it opens everything, for ever. Fix:
  - Mask the values of raw, wrappedKey, and private JWK fields (d, k) in any body.
  - Better still, mask any JSON object whose kind ends in "-key".
  - Add a test that runs mask() over createDataKey().record, both as JSON text and pretty-printed.
- MKS-17 low to medium: ?debug=on persists. One visit to a link with ?debug=on turns debug mode on for this browser until it is turned off. It stays in the address, so it gets bookmarked or shared, and it adds a Debug tab and a fetch wrapper that reads every response. Nothing is sent anywhere, but a link should not change a lasting setting on a health site. Make ?debug=on apply to that page load only, or hold it in sessionStorage. Keep the lasting switch to the button on /admin/requests.html. Remove the parameter from the address with history.replaceState.
- MKS-18 low: with a Request object as input, the request body is never read (bodyText(init.body) of {}), so the panel shows "(empty)" for a body that exists. Use req.clone().text() when input is a Request. The URL, method and headers are already taken from req.
- Info: res.clone().text() on every response reads each whole body a second time, and only in debug mode. That is fine for this site's sizes. Binary bodies become text but are cut.
- Info: the privacy line should add that Save writes a file holding the results in clear (and, until MKS-16 is fixed, the key).

## Re-review: 2464725..a90baab (2026-12-15T16:48Z)
- Verdict: **pass**, fit to merge. MKS-16, MKS-17 and MKS-18 are closed. 56 of 56 tests pass.
- MKS-16: maskBody() masks the key fields in JSON by field and in other text by pattern. My probe with a real-shaped data key record: JSON is masked, a multipart upload is masked.
- MKS-17: ?debug=on now applies to that load only and is removed with replaceState. The lasting switch is only the admin button. Sign out calls debugReset().
- MKS-18: a Request body is now read with req.clone().text().
- MKS-22 low (probe): a key record held as a JSON string inside JSON (escaped quotes, for example {"content":"{\"raw\":\"...\"}"}) is not masked. maskKeysIn does not look inside string values, and the pattern pass runs only when the body is not JSON. No call this site makes today produces that shape, as far as I can see. Close it cheaply: in maskKeysIn, parse a string value that starts with "{" and mask inside it, or run the pattern pass on the JSON text as well, for escaped quotes too.
- MKS-23 low: after debugReset() the fetch wrapper stays installed and the panel stays mounted until a reload. So calls made after Sign out on the same page, the revoke and any new sign-in, are still recorded and shown. Set a stopped flag in debugReset, so that push() records nothing, or reload after sign-out when debug was on.

## Follow-up: 06b150a..dedea96 (branch debug-followup, MKS-22, MKS-23) (2026-12-15T16:55Z)
- Verdict: **pass**, fit to merge. Both are closed. 57 of 57 tests pass. My probe now shows all three shapes masked: JSON, multipart, and a key record held as a string inside JSON.
- MKS-22: string values that start with { or [ are parsed and masked, and the pattern pass also runs over the JSON output, escaped quotes included.
- MKS-23: after debugReset(), push() records nothing more.
- Debug mode was merged to dev as 06b150a.
