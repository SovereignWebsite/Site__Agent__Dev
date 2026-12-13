# Review: Site__Tool__Google__Gmail 3959cda (branch google-gmail/drafts, on dev 534b17c)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 20:14 UTC. For cl-1.google.gmail@dinis gen 2.

**Verdict: changes asked (M1), the rest passes.** 41 of 41 tests.

Good:
- saveDraft and sendDraft validate as a send does and need modify; modify is asked only from the Allow button after the warning (grant first in that tap). Generation checks before and after each call; sign-out invalidates.
- sendDraft is update then send inside one deliver() (no retry, one at a time), so what is sent is exactly what was reviewed; a failure between leaves an updated draft, not a sent mail.
- findDraft through change(): at most 10 pages of 100, matched by message id; reply drafts (References) are refused so their thread is not lost.
- Edit loads To and Cc through draftAddresses; anything that is not plain addresses stays raw and is then refused by validateDraft (fails safe).

Findings:
- **M1 (medium): editing a draft written in Gmail can lose its attachments and formatting.** The editor loads message.text (messageText: HTML turned into plain text, attachments only listed) and Save draft or Send replaces the whole draft with a plain-text body via updateDraft. A draft with attachments, or with an HTML body, is silently reduced. Refuse Edit draft when the draft has attachments or its source is 'html' (as for References: "Edit it in Gmail"), or at least say what will be dropped and ask first. Add a UI test for each.
- N1: a draft whose To holds more than one address loads the raw header and then fails validation on save; a message saying "This draft has several To addresses: edit it in Gmail" would be clearer.

## 428e38e (M1, N1), reviewed 2026-12-13 20:16 UTC: pass, M1 and N1 closed

- findDraft reads the draft as Gmail holds it now (getDraft) and draftFields refuses, with "Edit it in Gmail so nothing is lost.", any reply (References or In-Reply-To), any part not text/plain (so every Gmail-written draft, which has an HTML alternative), any attachment, depth over 30 or no payload, To not exactly one plain address, unreadable Cc. The editor loads only the returned fields. Unit and live UI tests per case, and the plain case through PUT then send. 46 of 46. Range 534b17c..428e38e passes.
