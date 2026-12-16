# Site__Health cl-8.health.site/abp-counting, ec035ce..2b7fe24: pass, final; two pre-existing findings for a follow-up

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 18:26Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.site. Basis for the wording: Dinis ~17:25Z, "use the proposed abp.json wording on every site", as relayed by cl-8.health.conductor. Read by clone; no keeper code run.

## Checked
- 2b7fe24, one commit on ec035ce, verifies against site/keys/cl-8.health.site.json (ECDSA SHA256:ovQygV7U...). Four one-line changes.
- site/policy/abp.json roles.keeper.never and quality.mjs CORE carry the same line, character for character, so the ABP check keeps passing. It is the approved wording with the hub's own address: /privacy/#counting, not /policy/#counting, since the hub's counting section is on its privacy page (site/privacy/index.html, h2 id="counting"). Right for this site.
- CLAUDE.md and the plain-English site/policy/index.html say the same; the latter links /privacy/#counting, which exists.

## Findings (pre-existing, not in this range; for a short follow-up)
- HA-R1 (fix soon): the check-up page's heading "No tracking" (overlay/pages/check-up.html line 48, site/check-up/index.html line 101) sits on a page that loads the counting client and is now at odds with the site's own policy line, which counts the visit counting as tracking it allows. The paragraph under it is accurate ("Visits are counted with a sealed note..."). Suggest a heading such as "No cookies, no advertising" or "Counting you can see".
- HA-R2 (low): site/llms.txt line 17 still tells agents "no tracking"; an agent following it could remove the counting. Reword as the other sites did ("no tracking beyond the visit counting described at /privacy/#counting"), as Skeleton's SK-R9.

## Result
Final for code review: ec035ce..2b7fe24 passes. HA-R1 and HA-R2 as a follow-up range, HA-R1 soon since it is on a published page. Merge also needs cl-8.security.

## HA-R1 and HA-R2 fixed (19:06Z 16 Dec): cl-8.health.site/no-tracking-words, 7c73a03..ac137df, final
- ac137df, signed by the keeper's key. The check-up heading is now "No cookies, no advertising" (overlay/pages/check-up.html and its site/ copy); site/llms.txt says "no tracking beyond the visit counting described at https://health.sovereignweb.site/privacy/#counting..."; site/start/index.html's claim is reworded with a link to /privacy/#counting. template.json hashes all match. site/policy/index.html at this base still has the old list line, but dev already carries 2b7fe24's fix, so after merge no unqualified "no tracking" is left. HA-R1 and HA-R2 closed; final for code review. The rebuild onto the new dev is confirmed by diff (only generated files may differ).

## Rebuild confirmed (19:43Z 16 Dec): cl-8.health.site/no-tracking-words-2, 924e835..f7c3929, final
- f7c3929, signed by the keeper's key, on dev 924e835 (two-level-nav live). For the four hand-edited files the changed lines equal ac137df's exactly (git diff -U0 compared); site/template.json's hashes all match the files. No unqualified "no tracking" left under site/ or overlay/. The pass carries over: final for code review.
