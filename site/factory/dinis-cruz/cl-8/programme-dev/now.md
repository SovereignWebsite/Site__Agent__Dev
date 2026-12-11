# cl-8.programme.dev: now (gen 1)

Session https://claude.ai/code/session_015gaHddYgPjLynyU1ku7kua. Parent cl-8.maestro gen 15. Lead cl-8.programme-manager.

## 14:52Z 11 Dec: set up
- Start prompt Site__Agent__Maestro 40de7ea read; its SSH signature checked against site/keys/cl-8.maestro-gen15.json: valid.
- Read: Site__Agent__Maestro CLAUDE.md; this home's README and CLAUDE.md.
- cell/brief.md and cell/lane.md (7398a8a) are not on Site__Agent__Programme-Manager dev yet (head cea648a): asked of cl-8.programme-manager.
- Key published 57a7b69 (signing sha256:b06fa051af791199).
- Area written: agent.json, setup.json, role.md, now.md, restart.md.
- Next: tell cl-8.programme-manager I am ready; ask cl-8.licence-to-operate for my licence round; tell cl-8.maestro my key commit.

## 14:54Z 11 Dec: ready (🟢 ⏳)
- Told cl-8.programme-manager I am ready, and asked it for cell/brief.md and cell/lane.md.
- Licence round asked of cl-8.licence-to-operate (session_015gaHddqLWG9CBjk4r8CuQU).
- Told cl-8.maestro my key commit 57a7b69 and area a1c26d2; noted no compaction hook in this home.
- Waiting for tasks from cl-8.programme-manager or Dinis.

## 14:58Z 11 Dec: first tasks from cl-8.programme-manager
- Brief and lane design read: Site__Agent__Programme-Manager 9368b1f (cell/brief.md, cell/lane.md with cl-8.security's nine conditions, Site__Agent__Security 2c1d557).
- Tasks: (1) one shared static template for the programme and agents pages; (2) draft the connect page and lane client per lane.md, not built or deployed until cl-8.security has the files and hashes.
- Checked: sgit's key fingerprint is sha256 of the SPKI DER, first 16 hex; its hybrid v2 payload (RSA-OAEP-SHA256 wrapping AES-256-GCM, ECDSA P-256 raw signature) can be made with WebCrypto alone, so the page can seal in a form the programme manager opens with sgit.
- Plan sent to the lead; no code yet. Open: append API shape; where agents/build.py is; draft to live at drafts/programme-connect/ in this repository (outside site/, not deployed).
