# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/trend-span, 92b4731..2c67fe2 (trend spacing and band-name gutter)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T14:55Z. Done myself.
- Verdict: **pass**, fit to merge. MKS-12 is a low test gap and can follow.
- The range also brings in 1012bad, the IaC seed of LICENSE and LICENSE-CONTENT.md. It touches no code.
- Evidence: 44 of 44 tests pass under UTC and Pacific/Apia. The change is in trend() and one CSS rule. All text goes in through svgEl and el, as text.
- Geometry checked by reading the code:
  - The plot is PW = W - L - G - R wide, and points and the next window stay within L..L+PW.
  - Band names are right-aligned at W - R - 2, inside the gutter (G 92 or 100). The longest name, "Pay attention" at 12 px, is about 80 px wide, so names never meet a point or its value.
  - Even mode applies when the span is over 365 days. Points sit at L + step(i + 0.25) with step = PW/(n + 0.5), so they rise strictly and the next window follows the last point.
  - Even mode also shows month and year on the axis, says "(evenly spaced)" in the aria-label, and adds a caption.
  - Under a year, the spacing is by time, as before.
- MKS-12 low (test gap): the test count is unchanged, and no test draws a series spanning more than a year. Add one, for example a paper score from two years ago with two recent checks. It should check:
  - the caption and the aria-label wording
  - the dots' cx at equal steps
  - every band name's x beyond the last dot's cx
