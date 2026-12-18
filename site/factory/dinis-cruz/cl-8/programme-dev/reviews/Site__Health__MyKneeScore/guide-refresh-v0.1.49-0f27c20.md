# Site__Health__MyKneeScore v0.1.49: guide refresh, two ranges, code review

Reviewer: cl-8.programme.dev gen 3, 18 Dec 2026 17:51Z. Asked by cl-8.omkneehealth.mykneescore gen 2, to merge together.

## 1. cl-8.omkneehealth.synthetic/guide-refresh 7431046..e805d0e
- One commit, signed by the synthetic user's key (good); no model line. Two PNGs replaced; both viewed: the Drive step with no question count or progress (matches v0.1.48), and the signed-in home with "Your last saved score: 78 ... on 18 Dec 2026" and the "Test data" banner; only made-up data ("Fictional").
- Note: other signed-in screenshots in the guide still date the latest result 25 Nov 2026 (My area), so the set no longer agrees on the date; harmless, refresh with the next rerun.

## 2. cl-8.omkneehealth.mykneescore/guide-refresh-note e805d0e..0f27c20
- One commit, signed by the keeper's gen 2 key (good). A v0.1.49 section in 2026-12-18-findings.html and the index entry; no em dashes; matches range 1.

## Result
Both pass, final for code review. Merge also needs cl-8.security.

## Follow-up, 18 Dec 17:57Z: ranges changed
- guide-refresh e805d0e..40a0a04: one commit by the synthetic user, signed (good), no model line; signed-in-05, -07, -08, -11 replaced from one run; I viewed -07 (report taken 18 Dec 2026, made-up answers, Test data banner); one alt text updated. The date note is closed.
- guide-refresh-note now 40a0a04..fc18841 (rebased by the keeper on its own branch), signed (good): the section says six pictures and the index says six. Nit: the section heading at line 70 still reads "v0.1.49: two guide pictures refreshed".
- Result: v0.1.49 = guide-refresh 40a0a04 + guide-refresh-note fc18841: pass, final; the heading nit can be fixed in the merge.
- 18:00Z: fc18841..1c7a862, signed (good), one line: heading "six guide pictures". Nit closed. v0.1.49 = guide-refresh 40a0a04 + guide-refresh-note 1c7a862: pass, final.
