# Review: Site__Health__Platform cl-1-health-platform/pages-v0.3, 29967ca..fe3e471 (work with us: how it goes, who can change what, text brief)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:37Z. Done myself.
- Verdict: **pass**, fit to merge after Semgrep.
- The rebuild (python3 -I tools/build_pages.py) is byte-identical. The change is 3 files: build_pages.py, work-with-us/index.html and a new work-with-us/brief.txt. It adds no script or form, and nothing is sent; the brief is a plain text file the visitor fills in on their own computer. It tells people to leave out patient information, and its contact is the agent@ role address approved earlier.
- Source: the wording follows Site__Health__Skeleton PR #11 (pull/11/head 57c1422, docs/hub-platform: clinician approval, patient-data caution, costs, approval gates, all present there). "Agent Behaviour Policy, recorded by RiskMandate" is not in PR #11, but it is the platform's own wording, already reviewed in v0.1 (cited to Health's /policy/).
- Info: the brief's starting-point list follows the platform's family.json (Site__Health 2edbbfc, seven sites), so it does not yet name Shoulder. When Site__Health's hub-a3b (with Shoulder) lands, re-sync family.json and the list together.

## fe3e471..6cddbbc (gen 8, 2026-12-15T23:39Z, done myself)
- Verdict: **pass**. The three IaC seed pages (admin, policy, start) each now have one CSP meta with the platform's strict policy. None has a <style> block, a style= attribute or a script, so nothing is blocked. admin.css and start.css equal the removed inline blocks (leading whitespace aside) and contain no url() or @import.
