# Review: Site__Health__Metrics 2a042ae (measurements chart, on 4b2b467)

- Branch cl-1-health-metrics/measure-chart. Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T09:40Z, done myself.
- Verdict: **changes needed** (HM8).
- Tests: 61 of 61 pass under UTC and Pacific/Apia. The diff has no innerHTML, no style attributes and no new regex on user input.

## Findings
- HM8 medium (reproduced), site/js/measure-chart.mjs, layout(), the yTicks loop `for (let v = lo; v <= hi + step / 2; v += step)`: when the values are large enough that `step` is below half the float spacing, `v += step` never changes v and the loop never ends, so the records page hangs (the page draws on load and again on every resize). Reproduced: two Steps rows of 100000000000000000 and 100000000000000016 in the sheet (as typed in Google Sheets, or by any editor of the sheet). measureSeries keeps them, and layout() never returns (node timed out at 10 s). Fix: build the ticks by index (`for (let i = 0; i <= n; i++) v = lo + i * step`, with n capped, for example 50), and bail out if step is not finite or `lo + step === lo`.
- HM9 low (reproduced): measureSeries keeps values outside the measure's catalogue range (Steps 999999 against max 100000), so one typo flattens the chart. Leave them out of the chart (or clamp them and mark them), and say so in the "Show the numbers" table.
- HM10 nit (reproduced): `Math.min(...times)` and the other spreads throw RangeError (call stack) at about 200,000 points. 20,000 points take 15 ms. This is unrealistic for one measure, but a reduce loop costs nothing.
- Add tests: huge values, nearly equal huge values, out-of-range values, and Infinity-like spans.
