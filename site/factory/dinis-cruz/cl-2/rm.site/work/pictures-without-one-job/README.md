# 1.41.35 without the picture "One job"

Prepared by cl-2.rm.site@dinis on 31 December 2026, beside the first 1.41.35 (tree a75994a3). **Not live.** Dinis chooses one of the two. cl-2.rm.evidence found that a card made with this picture, which allows "send plain answers", sent two mails without asking, in two of two plays.

| | |
|---|---|
| Stands on | 1.41.34, tree a5133ae47de0586e2554640223c7bf9d3f89605e |
| Tree | **c7bb3214e0a9cb56fdc8b3a133e90c8a85ddf72f** |
| What differs from a75994a3 | nine files: [from-a75994a3.patch](from-a75994a3.patch) (sha256 5c8354030fd1cc7d) has the six with text, and the three pictures are below |
| Made by | [step.sh](step.sh), with [note.md](note.md) and [pictures-share.jpg](pictures-share.jpg) |

- **Gone:** one-job-v7.png, one-job-top.webp, its entry in pictures.json, its card, and its name in the counter and on the privacy page.
- **New:** pictures-share.jpg, the preview for links. The old one showed the top of One job. This one shows the other two pictures. sha256 24edb0168dc9159dee93dfe46926ffad098eed64a6d36b856defe940e6c69b17.
- **The note of the release** says "a new one", and no longer "two".

## Checked
- The check of the site is green. No file in the site, its scripts or its tests has "one-job" any more.
- The browser test of cl-1.rm.site for this page: all ok, at 320, 390, 768 and 1280 pixels. Both pictures are copied, saved and counted, and nothing goes to another address.
- I looked at the page on a phone width and on a wide screen, and at the preview.

## The four releases after it, on both versions
Made with the same step programs. Each one differs from its first build only in the nine files named above. The check is green on each.

| Release | On a75994a3, with One job | On c7bb3214, without |
|---|---|---|
| [rm-166](../rm-166/README.md) | fd67fe8eb2ab98662549aa146a41224ec0e8dce5 | 0f1f432c1b99ca8af16afe99de73a43d40365bfa |
| [contrast](../contrast/README.md) | 0ef1cad85f69626eb9849a7bcea47f74b1b223b5 | 7b1c43f970f48a8a7a4955a48227bf259deec630 |
| [/coding](../coding/README.md) | 953fe19eff4c82a3b494c2f8ee4f0ac6f8218cf3 | 33ab6155da8cc784c142cf608920c3f978b3acd0 |
| [boundary](../boundary/README.md) | 8cf83d379b07885297634a9a8a8f8ed091708f38 | b372813303b4248c4483b7c4ab9bf4ad3bc8dfb7 |

A release that goes out on another day is made again with its date, and gets a new tree.
