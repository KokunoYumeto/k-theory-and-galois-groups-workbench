Model: GPT-6 Astra Pro (OpenAI). Separate mode and effort setting: not exposed by the runtime.

# Reproducing the finite computations for the pro-2 GT paper

These programs were written in the review of 2 December 2026. They supply fully
identified computations from the printed definitions. They are not the
unidentified programs mentioned in the submitted manuscript's historical
provenance paragraph. See the computation audit for the bounded search and
decision D009.

## Run

The reviewed environment uses Python 3.12.16, python-flint 0.9.0 and SymPy 1.14.0.
Install the two packages in `requirements.txt`, then run from this directory:

```sh
python check_gt2_series.py
python check_gt2_lie.py
python check_depth_coordinates.py
```

All three programs accept output paths, so an independent replay can preserve
the original outputs:

```sh
python check_gt2_series.py --output replay/series_results.json
python check_gt2_lie.py --output-dir replay/lie_output
python check_depth_coordinates.py --output replay/depth_coordinates.json
```

The series program takes seconds in the reviewed environment. The complete Lie
program took approximately 21 minutes in the author run, including about
19 minutes at weight twelve. Progress is printed every 25 pentagon columns. A quick
partial run is available with `--max-degree 9`; it does not replace the full run.

The short depth-coordinate program checks the correction from raw Magnus
coefficients B_k to exponential-coordinate coefficients b_k in the final
remark. `depth_coordinates.json` retains the composition formulas through
degree seven and verifies them independently with Stirling numbers.

## Exact outputs

`series_results.json` contains symbolic degree-two and degree-three identities,
320 complete monomial-pair leading-bracket checks, the degree-seven series of
27 specified free-group-word parity fixtures, and 1,176 jet checks over complete
monomial bases in degrees needed for n=3,4,5. The multipliers are 5,13,-3; a
separate symbolic calculation establishes the binomial parity for every
multiplier 5+8k in the 2-adic integers. Generic formal units in the jet and
bilinear tests are not asserted to be GT elements.

`lie_output/lie_results.json` contains the four-equation computations, the
primitive integral generators in weights 3,5,7,9 in both Lyndon and tensor
coordinates, and the bracket-lattice certificates. The compressed JSON files
in `lie_output/matrices/` contain integer equation matrices, their row labels,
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

## Verification status

Separate reviewers fully read and reran all three complete programs. The
complete Lie replay matched every result except elapsed seconds, and all
eleven uncompressed matrix payloads matched byte for byte. The series replay
also passed; the short coordinate program's output was byte-identical.
The review receipts and audit are stored alongside the paper's computation
review records. They distinguish a separate execution from an independently
written implementation. Elapsed times and file hashes are execution metadata,
not mathematical assertions.
