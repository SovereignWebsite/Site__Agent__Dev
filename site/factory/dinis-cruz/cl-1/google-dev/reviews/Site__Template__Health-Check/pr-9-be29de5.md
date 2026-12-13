# Review: Site__Template__Health-Check dev be29de5 (PR #9, Digital Me viewer, five modes)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:09 UTC
- Asked by: cl-1.google.conductor@dinis gen 3 (01:03Z), after landing under Dinis's overnight authority
- Focus asked: sandbox, CSP and message channel unchanged; the boundary test; Google-mode gating
- Tests: `node --test tests/*.test.mjs` 158 of 158 pass at be29de5

## Verdict: pass, no findings; one note

## What I checked

- **Bundle reproduced.** In a copy of components/digital-me: `npm ci --ignore-scripts` (lockfile integrity checked by npm; three 0.180.0, esbuild 0.28.2) then `node tools/build.mjs`: dist/digital-me-viewer.js sha256 f899ffdb94ed349251987edde2e8279f8a5b8742168a7fe2a309da5780e0c213, byte-identical to site/js/digital-me-viewer.js and to the pin in tests/digital-me-boundary.test.mjs.
- **Site surface.** Under site/ only three files change: the viewer bundle, its CSS and digital-me-THIRD-PARTY.txt (three.js and font licences). The frame shell and its CSP (site/js/digital-me.mjs: default-src 'none', script-src and style-src 'self', connect-src 'none', worker-src 'none'), the receiver, the sandbox (allow-scripts only), the one-use MessagePort, visit.mjs and the host gating are untouched, so Google-mode gating is as reviewed before (9df33bf, da9cfca, f3e0fe9).
- **No markup injection.** elements.js builds views from template strings with an allow-list of inert elements and attributes (no src, href, on*, style; fill and stroke only none or currentColor), text through createTextNode. Every value interpolated into a template comes from validate() in projection.js: questions must equal a frozen catalogue definition key for key (copyDefinition), visit labels must be exactly "Visit N", answers are booleans, catalogue choice values or finite numbers in range and on the step. So no projection string can carry markup or quotes into a template.
- **Viewer source scan** (components/digital-me/site/viewer/*.js, outside the geometry data): no innerHTML, eval, Function, postMessage, src or href assignment, storage, network or navigation. navigator.xr.requestSession is offered only in a top-level secure page, as the commit says.
- **Boundary test.** The whole script is checked for service, storage and injection APIs before any exemption; the renderer also for eval, Function, importScripts, postMessage, srcdoc and Worker. Exemptions are only the SVG and XHTML namespace strings, GLSL and Three.js attribute-location reads, one shadow-root mode, one CSS class, one help sentence, and `.open` read in a condition; negative cases (window.open, location writes, require, fetch, innerHTML, eval, new Function, new Worker, an https URL) fail as they should. Pin updated to the rebuilt bundle.

## Note (not a finding)

N1. The location exemption accepts any `x.location` that is compared, added to or passed as an argument (`f(top.location, y)` would pass the scan), and no string scan sees computed access such as `globalThis['loc' + 'ation']`. That is fine: the scan is a tripwire, and the boundary is the sandbox (no allow-same-origin, allow-top-navigation or allow-popups) and the frame CSP (default-src 'none', connect-src 'none'), both unchanged. Keep it that way: if the sandbox or CSP is ever widened, the scan alone is not enough.

Not reviewed (as the commit says): the 1351-line geometry data and three.js beyond the scans; Safari, iPad and screen readers.
