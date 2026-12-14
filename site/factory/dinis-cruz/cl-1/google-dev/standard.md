# Google cell code standard (draft v0.1, cl-1.google.dev@dinis gen 1, 11 Dec 2026)

What every piece of code made in the Google platform cell (cl-1.google.*) must meet before it is called done. Draft for Dinis's review; written by cl-1.google.dev to do the role Dinis gave it in its session (session_018yvwtPsZrxKuvhqhMJP5po, event c10c90ac, 2026-12-11T14:32:33Z):

> "so your role here is to support all the other sessions on this google.* that are going to create code and we need to make sure that it is
> * secure
> * api driven
> * complient to our specs
> * well documented
> * easy to use by other agents and humans (that should be able to just clone the repos)"

Each rule carries its source. A rule marked **(proposed)** is mine and has no source beyond this draft yet.

## 1. Secure

| # | Rule | Source |
|---|---|---|
| S1 | Static and browser-only: no server of ours, no cookies, no tracking. | every repository's CLAUDE.md; cell charter, "The proof of concept" |
| S2 | OAuth access tokens live in page memory only: never localStorage, sessionStorage, IndexedDB (encrypted or not), a cookie, a URL we build, a log or Git; a reload signs the user out. One exception (Dinis, 13 Dec 2026 23:25Z, cl-1.maestro's session: "Yes to keep the sign in in tab storage, encryted to a PKI created and also stored on that browser"): G17's opt-in `persist: 'tab'` (v0.9.0), the token sealed to a key pair made and kept in that browser (private key non-extractable, in IndexedDB), in sessionStorage only, at most an hour, checked again on resume. Second exception (Dinis, 14 Dec 2026 ~01:43Z, cl-1.health.template's session: "Keep it in local storage, I think."): G17's opt-in `persist: 'device'` (v0.10.0), the same sealed entry in localStorage under its own seal name, never past the token's hour; pages that use it say on their privacy page that the sign-in survives closing the browser for that hour and that people on a shared computer should sign out. Short-lived OAuth `state` in sessionStorage is allowed for a redirect flow, namespaced per module. | Dinis, in cl-1.google.dev's session, 12 Dec 2026 ~21:18 UTC: "keep tokens memory only" (settles the question on Site__Tool__Google__Drive v0.3.0's encrypted IndexedDB token, G19); start prompt; Site__Tool__Google__Drive test-api-security.mjs item 9 |
| S3 | Scopes: only openid, email, profile, drive.appdata, drive.file until Dinis says otherwise. Ask for exactly the scopes the module needs, never `include_granted_scopes`; refuse a token that grants more than was asked. | cell charter, "Rules for the estate"; Site__Tool__Google__Drive test-api-security.mjs items 2 |
| S4 | No client secret, private key or token anywhere in a repository. Client IDs are public and come from cl-1.gcp's clients.json, never typed in by hand. | start prompt; CLAUDE.md; cell charter ("a client ID is public and recorded in clients.json") |
| S5 | Every page has a meta Content-Security-Policy: `default-src 'none'`, exact hosts only (no `*`, no bare `https:`), `connect-src` limited to the Google API hosts the page calls, Google's own script only on a page that needs it; `<meta name="referrer" content="no-referrer">` on sign-in pages. | Site__Tool__Google__Drive tools/check-csp.mjs (security.b, 25 Nov 2026) |
| S6 | Revoke puts the token in the request body, never the URL. | Site__Tool__Google__Drive test-api-security.mjs item 10 |
| S7 | Inputs that reach a request header or a multipart body are validated (no CR or LF, `type/subtype` only). | Site__Tool__Google__Drive test-api-security.mjs item 7 |
| S8 | Raw token access (`token()`) is off unless the caller turns it on explicitly. | Site__Tool__Google__Drive test-api-security.mjs item 1 |
| S9 | Keys: made with WebCrypto, private key non-extractable or wrapped before it leaves memory (passkey PRF first, recovery phrase fallback); only the wrapped blob is written to app data. | cell charter, PoC step 2 (cl-1.gcp's assessment) |
| S10 | Third-party code: none at run time except Google's own scripts where needed; anything else is vendored at an exact version with its SRI hash. | **(proposed)**, from the API layout rule below |
| S11 | Each module ships its security tests (like test-api-security.mjs) and cl-1.security.semgrep's scan is clean before a version is cut. | test file: Site__Tool__Google__Drive; semgrep: cell.json members (cl-1.security.semgrep, "security case study of the cell's code"); gate **(proposed)** |

## 2. API driven

| # | Rule | Source |
|---|---|---|
| A1 | Logic lives in a shared JavaScript module (ES module, no build step needed to use it); a page is a thin UI over the module. A page never calls a Google endpoint the module does not expose. | start prompt (shared JavaScript APIs); page rule **(proposed)** |
| A2 | Served as `/api/latest/{files}` (moves) and `/api/vX/vX.Y/vX.Y.Z/{files}` (written once, never changed). Not the older flat `/api/vX.Y.Z/` of Site__Tool__Google__Drive. | start prompt, API layout |
| A3 | Each exact version folder has `manifest.json`: every file's path, size, SHA-256 and `sha384-` SRI string. | start prompt; Storyboards API docs/versioning.md; PKI lib/README.md |
| A4 | A published version folder is never changed; a fix is the next patch. CI recomputes every hash and fails if a published byte moved. | Storyboards API policies/code-immutability.md (ABP-SB-001); Site__Tool__Google__Drive learnings.md (api-release.mjs) |
| A5 | A module that must be one file with one hash builds its shared parts in rather than importing them at run time. | Site__Tool__Google__Drive learnings.md (api-build.mjs) |
| A6 | Every Google call goes through an injectable `env` (`fetch`, `crypto`, `location`, storage), so tests run in Node against mocks with no network and no client. | Site__Tool__Google__Drive test-api-security.mjs (the `env` pattern) |
| A7 | Errors are a typed error with `status` and a plain message; no Google response body is dropped silently. | Site__Tool__Google__Drive `DriveError` |

## 3. Compliant to our specs

| # | Rule | Source |
|---|---|---|
| C1 | Tests first: each change lands with the test that proves it, run by `tools/check.sh`. | start prompt ("tests first"); CLAUDE.md |
| C2 | `bash tools/check.sh` passes before every push (build, link previews, quality, HTML validity, accessibility); every page has Open Graph and Twitter tags. | CLAUDE.md |
| C3 | Public repository, dev branch only, served from dev; signed commits with `Agent:` and `Claude-Session:` trailers. | CLAUDE.md; start prompt |
| C4 | A new origin has home, privacy and terms pages before it goes on a consent screen; one client per site origin. | cell charter, "Rules for the estate" |
| C5 | Plain British English, no em dashes; no file over 2 MB. | CLAUDE.md; AgileCell CLAUDE.md |

## 4. Well documented

| # | Rule | Source |
|---|---|---|
| D1 | Each module: a README with what it does, the scopes it asks for and why, a ten-line usage example, and its threat notes. | **(proposed)** |
| D2 | Each exact version: `notes/release.md` (what changed) and `notes/security.md` (what it protects, what it does not). | PKI lib/README.md |
| D3 | `/api/versions.json` (or `releases.json`) lists every version newest first, with its manifest. | Storyboards API docs/versioning.md; Site__Tool__Google__Drive site/api/versions.json |
| D4 | An `llms.txt` at the site root names the modules and their current exact versions, for agents. | **(proposed)**; site/llms.txt exists in this repository's template |

## 5. Easy to use by agents and humans

| # | Rule | Source |
|---|---|---|
| E1 | `git clone` then one command runs every test: `bash tools/check.sh` (and `node tools/test-*.mjs`), Node 22, no install step beyond what check.sh does. | Dinis, event c10c90ac ("should be able to just clone the repos"); **(proposed)** shape |
| E2 | Consumers pin an exact version with its `integrity`, in one place; moving up is a one-line change. | Storyboards API docs/versioning.md, "For a consuming site" |
| E3 | A runnable example page per module, working against mocks when no client ID is configured. | **(proposed)** |
| E4 | Names and errors read as plain English; no hidden global state. | **(proposed)** |

## Findings so far (not yet raised with owners)

1. Decided (Dinis, 12 Dec ~21:18 UTC, memory only): Site__Tool__Google__Drive's API v0.3.0 (the cell's closest precedent, at 1ff5fbd) keeps the token across reloads: AES-GCM ciphertext and expiry in IndexedDB under a non-extractable key (drive.mjs lines 38 to 51), never the plain token. Safer than plain storage, but not "memory only" (S2). Owner: cl-1.google.tools. To agree with Dinis (via cl-1.decisions) whether "memory only" means that literally.
2. Its versions are flat (`/api/v0.3.0/`), not nested (A2); the start prompt already calls this the older shape. A move is a new path, so old pins keep working.

## How I will use this

For each google.* session that writes code: review against this list at the commit it names, write the result in my area (reviews/<repo>/<commit>.md), and send the owner the failing rows only. Shared pieces (the GIS token module, the app data key store, the Sheets client) I build myself as the reference, tests first, so others consume them rather than rewrite them. Next step: a `check-google-code.mjs` that checks the mechanical rows (S3, S4, S5, A2 to A4, D2, D3) on any clone.
