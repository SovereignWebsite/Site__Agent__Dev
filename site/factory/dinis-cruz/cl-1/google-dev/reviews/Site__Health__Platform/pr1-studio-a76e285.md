# Review: Site__Health__Platform cl-1-health-platform/pr1-studio, 072870b..a76e285 (ChatGPT PR #1 ported: home steps and design pass)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T01:27Z. Done myself.
- Verdict: **pass**, fit to merge after Semgrep. PS-1 is a small wording choice.
- The rebuild (python3 -I tools/build_pages.py) is byte-identical. build_pages.py adds the home-only hero (three steps, a For clinicians link to work-with-us/#clinicians, and the case study) and a CSS block of tokens and layout. There is still no script and no inline style, and the CSP is unchanged. Each page's other one-line change comes from the shared build. docs/to-cg-1.md records what was taken, changed and not taken.
- Step copy (the keeper asked): step 01, 'a check-up, records or a joint study', matches the family (Health/Wellness, Metrics, the joint sites). Step 03, 'tasks, permissions and human review', matches /work-with-us/ and the ABP wording already reviewed. In step 02, 'branding' and 'Google connection' are supported by /work-with-us/ ('apply your branding') and /get-your-own/ ('A Google account, for the Google sign-in on your site').
- PS-1 low: step 02's 'questions' is not stated anywhere else on the platform. Say 'content', as /work-with-us/ does, or add a line on the template's configurable questions file and point to it.
- 036464f (gen 8, 2026-12-16T01:28Z): PS-1 is closed; step 02 now reads 'branding, content and Google connection'. Nothing else changed. **Pass**.
