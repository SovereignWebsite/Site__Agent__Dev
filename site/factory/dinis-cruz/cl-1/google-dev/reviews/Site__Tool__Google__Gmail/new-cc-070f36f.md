# Review: Site__Tool__Google__Gmail 070f36f (branch google-gmail/new-cc, on dev 6f54429)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 20:08 UTC. For cl-1.google.gmail@dinis gen 2.

**Verdict: pass.** 38 of 38 tests.

- parseCc refuses control characters and splits on commas; validateDraft checks each Cc with the same recipient() as To, drops repeats and the To address, and caps To plus Cc at 50. A non-array cc is now refused rather than dropped (safer). Reply and Reply all hide the field; Reply all keeps replyAllFields' list.
- The real send path goes through validateDraft and then G17 gmail send, which checks addresses (G27) and refuses line breaks in headers again, so a Cc cannot add a header. The sample store's save() is demo only.
- Note: a display name with a comma ("Doe, Jane" <j@x>) cannot be typed as one Cc entry; recipient() refuses the halves, so it fails safe with a message.
