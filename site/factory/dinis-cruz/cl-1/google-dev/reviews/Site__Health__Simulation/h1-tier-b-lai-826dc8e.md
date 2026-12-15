# Review: Site__Health__Simulation review/h1-tier-b-lai, 73e59b4..826dc8e (H1 Tier B v0.3 on RajagopalLaiUhlrich2023)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T20:52Z. Done myself.
- Verdict: **pass**, fit to merge to dev once Semgrep attests.
- Model: Models/Rajagopal/RajagopalLaiUhlrich2023.osim from opensim-models d9b05d4 (sha256 begins 8f30d0b64750b87e). Its ranges: ankle_angle_r ±0.873 rad (±50°), knee_angle_r 0 to 140°, hip_flexion_r −30 to 120°. So pair B (46.6 and 41.1°) is inside the ankle range, and the script's dropped "beyond the model ankle range" note is right for this model only, which the code checks by file name.
- Reproduced: I reran all 36 cases with opensim 4.6 and numpy 2.5.5. 36 of 36 converged in 65 s, and the output is identical to the committed results.json (largest relative difference 0, timings aside).
- Recounted from results.json: 18 settings, 12 of them clean (in range and unsaturated). In those 12, knee load is lower in 12, hip load higher in 11 and ankle load lower in 11, as the page says.
- Other numbers:
  - The 0.99 threshold separates widely here: the lowest saturated activation is 0.9958 and the highest unsaturated 0.8293.
  - In clean runs the largest reserve is 0.105 N m, and the largest residual is 7e-8 N.
- Page:
  - It says the knee direction depends on the model: v0.2 was inconclusive (3 up, 1 down) and v0.3 shows 12 of 12 lower. It gives the differences (deep-flexion muscle paths, passive calibration) as the likely cause. This is honest, and it does not let v0.3 overwrite v0.2.
  - v0.2's "Next" line now links to v0.3.
  - The family CSP is present, and there are no em dashes.
- Script change: the model label comes from a table of known models, falling back to the file name. The run label and the pair B note are keyed on 'Lai' in the file name. That is fine for these two models, but brittle if a third Lai-derived file arrives. Info only.
- Not checked: the Lai 2017 and Uhlrich 2022 licence clauses quoted in Site__Agent__Health e7e69d7, and the literature.
