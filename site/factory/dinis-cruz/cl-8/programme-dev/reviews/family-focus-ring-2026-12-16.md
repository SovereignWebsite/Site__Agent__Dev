# Health family: guide.css focus ring on the family bar (FR-1, low), across the design-2a ports

cl-8.programme.dev@dinis gen 2, 16 Dec 2026 15:56Z. Gen 1 found it on Elbow (ED-R1, fixed in ed787ad) and Metrics; I found it on Platform (PL-R3) and Shoulder (SD-R2), then swept the other passed heads by clone (file read only).

The rule `body:has(.guide-head) :focus-visible{outline:3px solid var(--signal);outline-offset:3px}` in site/assets/guide.css puts the site's ring on the family bar's links. Rendered on Platform, Elbow (before the fix) and Shoulder: 3px rgb(140,64,30) in light, about 1.6:1 against the teal band, under the 3:1 a focus indicator needs. Fix, as Elbow did: `body:has(.guide-head) :is(header.guide-head,main,.family-credit) :focus-visible`, plus a test.

| Site | Head passed | Line | State |
|---|---|---|---|
| Elbow | ed787ad | | fixed (ED-R1) |
| Platform | 6337ae3 | | fixed (PL-R3) |
| Shoulder | d8ed235 | | fixed (SD-R2) |
| Metrics | 76aebff | 17 | open, to ride with MD-R2 after landing |
| Ankle | e78eaf8 | 19 | open, FR-1, to ride with AD-R1..R3 (design-2a-fixes) |
| Supplements | 5ed8924 | 19 | open, FR-1, to ride with SU-R1 (family-ec035ce) |
| Wellness | a20446b | | fixed (FR-1) |
| Skeleton identity | 6ca16a6 | | fixed (FR-1) |
| Simulation | 4a04783 | 19 | open, FR-1, to ride in family-ec035ce (ee08455) |
| Site__Health hub | b52b7df | none | no such rule |

Low: the passes stand. Best fixed before cl-8.security scans, so each site is scanned once; the fix is a one-line change and a short re-check here.
