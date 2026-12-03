# Reproducibility companion: The pro-2 Grothendieck–Teichmüller group

Paper: `E_IA_00_GT2`, reviewed version 2, 2 December 2026.
Source manuscript SHA256: `a12b43f424841b308c087b571752c62381cdce469b62368e9bf983f38e17e301`.

Programs and packaging: GPT-6 Astra Pro (OpenAI). A separate mode and effort
setting was not exposed by the runtime. The programs were written for this
review from the stated definitions. They are not the unidentified programs or
fixtures mentioned in the submitted manuscript's historical account.

## Run from any working directory

The reviewed environment used Python 3.12.16, python-flint 0.9.0, and SymPy
1.14.0. Install `requirements.txt` in the Python environment you will use.
All commands below use that same Python interpreter.

```sh
python -m pip install -r requirements.txt
python run_checks.py --verify-only --output-dir verification
python run_checks.py --output-dir full_replay
```

Use an absolute path to `run_checks.py` when invoking it from another directory.
The runner resolves all archived inputs relative to its own location. It writes
fresh outputs and logs to the selected directory and refuses protected archive
locations. It does not require network access or any third-party source PDF.
The default run executes all three programs and compares every mathematical
field with the archived result; execution timings are the only ignored fields.

For a short portability and series check:

```sh
python run_checks.py --quick --output-dir quick_replay
```

`--quick` does **not** rerun the large Lie computation. `--verify-only` does not
rerun any mathematical program: it checks the file manifest, compares the
separate complete execution outputs, and verifies the uncompressed matrix
payload hashes and dimensions. These scopes are stated explicitly in each
new `REPLAY_RECEIPT.json`.

The author full Lie execution took about 21 minutes in the reviewed environment;
weight 12 used most of that time. Individual programs also accept explicit
output paths, for example:

```sh
python programs/check_gt2_lie.py --output-dir separate_lie_run
python programs/check_gt2_series.py --output separate_series.json
python programs/check_depth_coordinates.py --output separate_depth.json
```

A partial Lie run with `--max-degree 9` is available but is not a substitute
for the complete weight-12 validation.

## Contents

- `programs/`: the three unchanged reviewed computation scripts.
- `results/`: author outputs and separately executed reviewer outputs.
- `matrices/`: one archived copy of each degree-2-through-12 integer matrix and
  witness payload. Both complete executions pin the same uncompressed payloads.
- `logs/`: available author and separate-reviewer execution logs.
- `receipts/`: original execution/code-review receipts and the companion
  completion receipt. Historical workspace paths in receipts identify their
  original executions; they are not runtime dependencies.
- `reports/`: computation/code-review and exact-source-check records.
- `validation/`: actual relocated packaging/quick-run outputs and receipt.
- `MANIFEST.sha256`: every bundled file except the manifest itself.

No source PDFs, source extractions, external packages, executables, bytecode,
development diagnostics, or partial-result files are included.

## Exact outputs

`results/series_results.json` contains symbolic degree-two and degree-three identities,
320 complete monomial-pair leading-bracket checks, the degree-seven series of
27 specified free-group-word parity fixtures, and 1,176 jet checks over complete
monomial bases in degrees needed for n=3,4,5. The multipliers are 5,13,-3; a
separate symbolic calculation establishes the binomial parity for every
multiplier 5+8k in the 2-adic integers. Generic formal units in the jet and
bilinear tests are not asserted to be GT elements.

`results/lie_results.json` contains the four-equation computations, the
primitive integral generators in weights 3,5,7,9 in both Lyndon and tensor
coordinates, and the bracket-lattice certificates. The compressed JSON files
in `matrices/` contain integer equation matrices, their row labels,
the ordered integral Lyndon bases, and exact or characteristic-two kernel
witnesses. The result record pins each uncompressed matrix-and-witness payload
by SHA-256; gzip timestamps are immaterial.

For weights 2 through 9 every pentagon row is retained. At higher weights,
deterministically selected pentagon rows suffice for the rank upper bound,
together with every antisymmetry, three-cycle and cabling row. The complete
pentagon is nevertheless evaluated, coefficient by coefficient, on every
claimed spanning witness. Thus a numerical rank over the prime field is used
only as an exact rank certificate; a modular nullity alone is never described
as a characteristic-zero kernel. Weight 11 is reported only in characteristic
two. The rational assertions in weights 10 and 12 are certified by matching
rank bounds and complete exact kernel witnesses.

All arithmetic is exact. The full pentagon is evaluated in the integral
semidirect-product description of the Drinfeld--Kohno Lie algebra on four
strands. Cabling is included explicitly, as required by the paper's definition
and Willwacher's characteristic-two theorem.

For the bracket lattice, the integer coordinate matrix is expressed in a
unimodular Lyndon basis. Its Smith invariant factors give the index in its
saturation. The rank and kernel checks establish that this saturation is the
entire integral GT Lie lattice in that weight. In weight 12 the gcd of all
maximal minors is also calculated independently of the Smith-form call.

## Verification standing

The author completed the full degree-12 run. A separate reviewer read the code
and executed the same full program; the packaged receipts identify both runs
and their comparison. This is a separate execution of one identified
implementation, not a claim of two independently written implementations.
The low-degree series and depth-coordinate programs also have separate reading
and execution receipts.

The packaging reviewer verified the relocated short runner path and all archived
matrix hashes and execution-result comparisons. A third full Lie run was not
started solely for packaging. The exact scope and evidence are recorded in
`receipts/COMPANION_COMPLETION.json`. The portable default runner nevertheless
provides the complete command needed to perform another full replay.
