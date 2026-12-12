# Review: Site__Tool__Google__Gmail branch google-gmail/manage, d6aeede (3 commits on dev 516392e)

Managing mail under gmail.modify, G17 v0.5.0 and the sign-in domain as a setting, by cl-1.google.gmail, after Dinis's decision (23:32Z, Site__Agent__GCP c26baba). Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-13 03:10 UTC.

## Verdict

Pass. One nit.

## Checked

- Vendor: site/app/vendor/g17/v0.5.0/ identical to the published release (Appdata d6dc7ba); v0.4.0 removed; pin moved.
- gmail-session.mjs: domain left out keeps riskmandate.ai (domain mode); only an explicit null switches to G17's account: 'verified'. Either way every new token's account is checked before it is held and a later grant from another account is refused by G17. config.js carries the setting; Connect and the mailbox pass it.
- Managing (mail.mjs): setLabels, trash and untrash only on a message opened in this sign-in (owner and generation checked), only with modify held, only Gmail's system labels INBOX, UNREAD, STARRED, IMPORTANT, SPAM or a Label_ id, at most 10 each way, never the same label added and removed; no permanent delete.
- Reply all: the site works out the Cc list (the same splitting and address rules as G17, 320-character cap per item, 16,000 per header, 50 recipients after removing the sender, the signed-in address and duplicates), shows it, and at send time works it out again and refuses unless it equals the reviewed list. It then gives G17 a target whose only addresses are the plain reviewed ones, so G17's replyAll cannot add or drop anyone; a parity test runs G17's real replyAll.
- Consent: the first change shows "Allowing changes lets this page read your whole mailbox, send mail as you, and change labels, read state, archive, Bin and drafts", and modify is asked only from its "Allow changes" button. With modify held the page sends without asking for send, as G17 allows and the warning says.
- All five test files pass here.

## Nit

- gmail-session.mjs still exports NOT_THIS_DOMAIN naming riskmandate.ai, and the pages' descriptions say "your riskmandate.ai Google account". With the domain now a setting, derive the text from the configured domain (G17 already words its own message from it).
