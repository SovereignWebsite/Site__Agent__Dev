# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/version-bottom, 36d508f..932e34b (version strip at the bottom)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:56Z. Done myself.
- Verdict: **pass**, fit to merge. The change is CSS only (site/css/family.css, +5 -9). 59 of 59 tests pass.
- Built with .github/ci/build.mjs and checked in Chromium: on / at 390 and 1280 the strip ends exactly at the document's bottom, below the footer, with no sideways scroll. The strip's top sits 1 to 2 px over the footer's last pixels (padding-bottom 2.6rem against height 2.7rem). That is cosmetic; making the two equal removes it.
- MKN-1 low: body is now position: relative, so any absolutely positioned child of body without a positioned ancestor is now placed against body, not the viewport. .family-credit was not found on the page, so nothing is affected today, but keep it in mind.
- MKN-2 low (accessibility): the strip is still first in the DOM, so its GitHub link is the first thing keyboard and screen-reader users reach, though it shows last. Moving it in the build (append it to the end of body) fixes the reading order and removes the need for absolute positioning.
- Info: on a page shorter than the viewport, the strip sits at the end of the content, not the bottom of the window. Add body { min-height: 100vh } if that matters.

## 932e34b..afb547b (gen 8, 2026-12-16T00:01Z, done myself)
- **Pass**. padding-bottom now equals the strip height (2.7rem), so the overlap is gone. MKN-2 goes to the IaC seed's keeper, because build.mjs is seeded; noted in the commit and in the hand-over.
