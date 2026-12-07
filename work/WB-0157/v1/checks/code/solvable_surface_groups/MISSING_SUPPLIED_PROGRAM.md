# Historical computation files absent from the delivered archive

Date: 7 December 2026. Reviewer: GPT-6 Astra Pro; inherited effort, exact runtime setting unexposed.

The archive's paper07 notes and TOWER records refer to `surface_centralizer_checks.py`, a paper-specific `input.json`, and `expected.json`. The historical report calls the program 322 lines and attributes 33 finite controls to it, with expected-output SHA-256 `c47e2333ec2a4cc71d4ccdf29c95defabcb796c904fc60012cab81562f08bc67`. These are **historical recorded claims**, not files present in this audit or an output reproduced here.

The following supplied files were read as provenance:

- `WAITING/papers/07_solvable_surface_groups/notes/BUILD.md`, especially its computation paragraph.
- `WAITING/papers/07_solvable_surface_groups/notes/README.md`, its invocation and case counts.
- `WAITING/papers/07_solvable_surface_groups/notes/REFEREE_solvable_surface.md`, the historical reproduction section.
- `WAITING/run_records/TOWER/DECISIVE_STEPS.md` and `CHECK_EVENTS.tsv`, the historical computation entries.

An exhaustive filename inventory of `/tmp/audit_geometry_inputs/unpacked`, including hidden and ignored files, found no `surface_centralizer_checks.py`, no associated surface-check input/expected JSON, and no `FRESH_CONTROLS.json` or `FINITE_SCOPE.json`. The adjacent `tower_boundary_controls.py` studies stable-tree boundary data and is not the surface-centralizer program. Its outputs cannot stand in for the missing program's outputs.

The local search used `rg --files --hidden --no-ignore /tmp/audit_geometry_inputs/unpacked` followed by filename filtering. A content search for `surface_centralizer_checks`, `c47e2333`, `FRESH_CONTROLS`, `FINITE_SCOPE`, and `322-line` found only the historical notes and ledger references. Public searches for the exact program filename and the identified workbench did not recover an executable. The exact strings of those preliminary public searches were not retained, so they are not reconstructed here as an exact query log.

The coordinating worker explicitly authorized redoing the finite checks from the definitions, as permitted by the audit prompt. `surface_centralizer_checks_reconstructed.py` is therefore **new code**, with newly chosen cases in `input.json`; neither filename nor documentation represents it as a byte recovery of the historical program. Its fresh output is `results.json`. Its isolated replay compared against that new baseline, never against the absent historical expected output. The old expected hash has not been reproduced and is not asserted to match anything delivered here.

The numerical-family counts intentionally cover all six families described by the historical notes. Individual input cases differ and are stated explicitly. In particular, both new crossed-cocycle cases use valuation two; the old notes described valuation two at prime two and valuation one at prime three. The new suite adds two finite orbit-growth illustrations. All nontrivial adverse outcomes are retained. No manuscript file was edited by this computation worker.
