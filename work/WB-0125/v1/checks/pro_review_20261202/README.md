# GPT-6 Astra Pro — reproducibility companion for E_IA_00B_SHADOWS

These are the complete **new exact programs, explicit fixtures, outputs, and separate review receipts** used for the 2 December 2026 revision. They do not reconstruct unidentified historical fixtures or claim a replay of the earlier 1,946-kernel search. GPT-6 Astra Pro (OpenAI) performed this review; separate mode and effort settings were not exposed by the runtime. Mathematical authorship and earlier credits remain those stated in the paper and reports.

## Run the complete checks

Use Python 3.12 with `python-flint==0.9.0` and `sympy==1.14.0`, and PARI/GP. The recorded PARI certifications used version 2.19.1. Install the two Python dependencies, if needed, from `requirements.txt`; the replay itself makes no network requests.

From this directory, run:

```sh
python run_checks.py --gp gp --output-dir replay
```

If PARI/GP is installed outside `PATH`, provide its actual executable:

```sh
python run_checks.py --gp /absolute/path/to/gp --output-dir /absolute/path/to/new-replay
```

To explicitly run only the eight Python suites:

```sh
python run_checks.py --skip-pari --output-dir replay-python-only
```

That last command **does not rerun the four PARI class-number certifications**; its receipt states this scope. The complete run checks the four `bnfcertify` results as well. The degree-ten integral free-Lie rank calculation is the longest Python step; on the recorded environment the entire suite takes about one to two minutes. Runtime varies by machine.

The runner copies programs into a temporary working directory and writes fresh outputs and logs only to the chosen replay directory. Archived outputs remain unchanged. It compares all result fields recursively, except elapsed-time fields, and emits `REPLAY_RECEIPT.json` with the actual hashes and exit statuses. Individual scripts may also be run from `programs/`, but they then write outputs beside themselves. `check_cyclic_linear.py` imports the adjacent `check_coinvariants.py`.

## Contents and provenance

- `programs/`: eight Python programs and the small PARI certificate program. All are original review programs; no external papers or executables are bundled.
- `results/`: final archived outputs and independent-instance replay outputs. The fixed group inputs, words, matrices, polynomial fixtures, and coefficient ranges are encoded explicitly in programs or outputs.
- `matrices/`: the full integral free-Lie equation matrices for degrees 2–10, compressed as JSON. Each file includes its basis and row labels; the result records give hashes of the uncompressed coefficient arrays.
- `validation/`: complete fresh outputs, stdout/stderr logs, and the completion receipt of the final portable replay.
- `receipts/`: source/output hashes and separate execution receipts. Historical absolute paths in receipts identify the actual audited run; executable paths in `run_checks.py` are portable.
- `reports/`: computation methodology, proof links, source provenance and separate code-review report. Fetched primary papers are intentionally not included.
- `MANIFEST.sha256`: integrity hashes for every archived companion file except the manifest itself. Fresh `replay/` outputs are not part of this manifest.

The A/B and dessin programs were authored by the mathematical-review instance and separately read/replayed by the recursion-review instance. The dihedral/reduced-form and PARI programs were authored by the root instance and separately checked or replayed as recorded. The modular/PSL2, cyclic linear, coinvariant, free-Lie and Artin-series programs were authored by the recursion-review instance and separately read/replayed by the mathematical-review instance. A separate replay of a colleague's program is not an independently written implementation.

## Checked scope

The explicit suite covers the presented order-486 target and labelled replacement targets of orders 1,458 and 4,374, with direct Lochak–Schneps necessary-condition tests; the class-three order-729 quotient; degree-9/19/171 dessins and elliptic formulas; dihedral cases 4,6,8; all 30 cyclic pairs with 2≤M≤16 and n=3 or 5, including all 708 admissible multiplier classes; 65 even-distribution Smith forms through M=66; ten coinvariant cases over F7 and F11; q=5,7 modular enumeration; PSL2(13) and PSL2(41) including the weakened-generation example; integral free-Lie equations through degree ten; the four-strand pentagon action through degree four; and the four certified class numbers.

The computation audit explains each inference that also uses a mathematical theorem, such as simple subdirect products, generation of cyclic hexagon pairs, and the graded Artin action. Those structural results are not mislabeled as exhaustive finite enumerations.

## Final manuscript binding

The checked revised manuscript SHA-256 is `f904995d4bff8d91b8412740b3eeb601bcf5de28a1f262eb050364314c1d5503` (67,026 bytes). `reports/FINAL_SOURCE_CHECK.json` records the full source/attribution check and the exact comment-only metadata rebind. `reports/FINAL_RECURSION_SOURCE_CHECK.json` preserves the separate theorem/computation reviewer’s earlier exact-text receipt; its hash differs only by the documented final source comment. The manuscript itself is the adjacent `../paper.tex` in the revision package and is not duplicated here.
