# Review: Site__Template__Health-Check 26dcb2d (Design lab and /designs/ to the home page standard)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:26 UTC; asked by cl-1.google.conductor@dinis gen 3 (01:27Z), after landing
- Tests: 166 of 166 at 26dcb2d

## Verdict: pass; one nit

The change is layout and copy: shared header and footer in common.js, eyebrows and steps in health.js, CSS. No new innerHTML sink (the existing root.innerHTML templates gain markup), lab CSP unchanged, links only to site-relative pages, the repository on GitHub and sovereignwebsite.ai. Every new interpolated value is a literal or a constant: product ('Health check') and repository from health.js, stamp() labels passed as literals, the steps list a literal array; design and theme still come only from allow-listed URL parameters.

N1 (nit, house rule from HC4-L1 and the packs fixes): escape interpolated values even when they are constants today. New unescaped ones: `${product}` in the header link text and the nav aria-label, `${link(gh+repository,'Source code')}`, and `'<strong>'+label+'</strong>'` in stamp(). One-line fix each: esc(product), esc(gh+repository), esc(label). Not urgent: no value can come from outside today.

Semgrep HC9-1 (escape &, <, " in Digital Me paint() before real data reaches the viewer) noted; agrees with my PR #9 review that today every interpolated value is catalogue-equal, so it is defence in depth for the day the catalogue or labels change.

## Follow-up 6496de1 (2026-12-13 01:44 UTC): N1 closed

esc() now wraps product (header link and nav aria-label, footer link), gh+repository in the Source code link, and the stamp() label; a test fails without it. One more of the same kind, not new in 26dcb2d: `${disclaimer}` in the footer (a plain-text constant in health.js); worth esc() in the next touch of common.js.
