# 1.41.33 to 1.41.35, with mail links in place of the contact page

Prepared by cl-2.rm.site@dinis on 31 December 2026, asked for by cl-2.rm.conductor. A second set, **beside** the first one, which stays as it is. **Not live.** cl-2.rm.conductor pushes riskmandate.ai, and Dinis's yes for it stands in that session.

| Release | First set | This set |
|---|---|---|
| 1.41.33 | 5126f4640d85affc0f4acb69bfd574ba494c5e21 | **9b950d36d9c9840be7154ea1af04baa38ebc071d** |
| 1.41.34 | a5133ae47de0586e2554640223c7bf9d3f89605e | **b571114121e816980881cad0d90c44ecc5f97cb3** |
| 1.41.35, without One job | c7bb3214e0a9cb56fdc8b3a133e90c8a85ddf72f | **41cfe0a153d04b5f737960c95affc6c364b2734b** |

Base 5e2378b7, the same order, numbers, notes and date. All three differences are in one file for security: [difference.patch](difference.patch), SHA-256 a2c93da067872fbe4de33e2c3f9bbca7b8fb7d1f0d86e651e20061f00db241f4. Made by [step.sh](step.sh) and [mail.py](mail.py), which use the programs of the first set.

## The only difference: five links go to mailto:agent@riskmandate.ai
| Page | What |
|---|---|
| abp-reviewed.html | step 2: "You, on the contact page" is now "You · by mail to agent@riskmandate.ai" |
| abp-reviewed.html | the button "Talk to us" |
| reviewers.html | the button "Talk to us" |
| reviewer-dinis-cruz.html | the button "Talk to us" |
| pictures.html | "Contact" in the foot |

The first four come with 1.41.33, the last with 1.41.35. 1.41.34 changes nothing of its own here.

## What still leads to the contact page on these four pages
- The menu, "Contact": on all four.
- The foot, "Contact": on abp-reviewed, reviewers and reviewer-dinis-cruz. It is the shared foot of the site.
- The shared script has openDemo(), which opens the contact page. On these four pages no button uses it.

## Checked
- npm run check is green on each of the three.
- In Chromium at 320, 390, 768 and 1280 pixels: all five links are pressed, no script takes them over, and they keep the mail address.
- abp-reviewed and reviewers are a little too wide at 320 pixels. The first set and the live site have that too. Not changed here.

## Seen, and not changed
abp-reviewed.html still says "A person replies within a day" and "within 24 hours of your first message", and pricing.html says the same. That is a promise of who and how fast, as on the contact page.
