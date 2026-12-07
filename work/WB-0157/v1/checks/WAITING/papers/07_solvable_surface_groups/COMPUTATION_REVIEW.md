# Computation review: solvable surface groups

**Decision:** PASS for the newly performed finite checks and their isolated replay, within the explicit finite scopes below. This is not a replay of the missing historical executable. No infinite centralizer theorem or compactness statement is accepted on numerical evidence alone.

**Reviewer/program author:** GPT-6 Astra Pro. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026. **Independence:** this worker did not write or edit the paper manuscript. This worker did write the replacement finite checker, inspect its logic against the definitions, and run it twice; no claim of a separate independent code author or formal verifier is made. The later whole-paper referee review is a separate task.

## 1. The supplied-file limitation and resolution

The named historical program `surface_centralizer_checks.py`, its paper-specific `input.json`, and `expected.json` are absent from the complete unpacked archive, including hidden/ignored files. The historical notes and ledger entries survive; their claimed 322-line program and expected hash are not executable evidence. The unrelated `tower_boundary_controls.py` was not substituted. `FRESH_CONTROLS.json` and `FINITE_SCOPE.json` are likewise absent. These facts and the searches are recorded in `deliverables/code/solvable_surface_groups/MISSING_SUPPLIED_PROGRAM.md`.

The coordinating worker authorized redoing the computations directly from the definitions. The result is `surface_centralizer_checks_reconstructed.py`, with explicit new `input.json` and newly generated `results.json`. The historical expected hash `c47e2333ec2a4cc71d4ccdf29c95defabcb796c904fc60012cab81562f08bc67` has not been reproduced. It must not be used as the new output's hash or as proof of this run.

The source definitions inspected were the supplied paper's `source/compactness.tex`, `modules.tex`, `centralizers.tex`, `boundary.tex`, `comparison.tex`, and the numerical scope in `closing.tex`. The computation package's `README.md` gives a full executable-to-definition account. The reconstruction was based on these definitions, not on guessing the missing old input or generating data to match the missing expected output.

## 2. Definition-based checks and exact results

### Cellular complexes: six cases from three distinct covers

The program constructs the finite graph with vertices `(Z/q)^(2g)` and oriented edges `v -> v+e_j`. It lifts the literal surface word from every vertex, rather than taking the Fox formula as its only definition. The lifted chains are then compared with a separately constructed Fox column. Incidence is computed from the actual endpoints. Thus the comparison is capable of detecting orientation or coefficient mistakes in the printed column.

For `(g,q)=(2,2),(2,3),(3,2)`, at each of coefficient primes 2 and 3, the vertex counts are 16, 81, 64; edge counts are 64, 324, 384; both nonzero boundary-map ranks are 15, 80, 63. The Betti vectors are `(1,34,1)`, `(1,164,1)`, `(1,258,1)`. These agree with the genus of a connected degree-`q^(2g)` cover. Every face has zero integral incidence boundary, and the lifted word and Fox column coincide integrally.

The code additionally constructs a full `a_1` orbit cycle and reduces it modulo the face-boundary span. It is translation fixed and nonzero in H1 in all six cases. This is an adverse control to any false claim that one finite cover already has no fixed homology class.

Omitting one edge breaks the chain identity in all six cases. A sign flip is detected in each prime-three case and is invisible in all three prime-two cases. The latter outcomes are retained, not counted as successful sign detection. The integer chain changes in every case. The manuscript may accurately call these six finite cellular complexes, or three covers at two coefficient primes, but not six distinct covers.

### Norm projections: sixteen cases

Inputs are `p=2,3`, coefficient modulus `p^s` with `s=1,2`, translation exponent `n=1,p`, and auxiliary finite-factor order `b=1,6`. The lower cyclic order is `M=p*n`. The program enumerates permutation orbits, builds every orbit-sum invariant basis vector, and projects from cyclic order `kM` by actual summation over fibers.

For every selected refinement, each projected upstairs orbit sum is exactly `k` times a lower orbit sum. At `k=p^s` all such images vanish modulo `p^s`. For `s=2`, the smaller refinement `k=p` gives nonzero images. Nonzero lower finite invariants are preserved in the record. Taking one fiber section instead of summing over the fiber produces a nonzero wrong answer at the killing refinement and is rejected in every case.

These computations validate the selected finite projection factors. They do not prove cofinality, compact exactness, or inverse-limit vanishing; those steps must be read in the proof.

### Boundary classes: two cases

The once-punctured torus graph covers at `(q,p)=(2,2),(3,3)` have four and nine boundary loops. Their literal lifted commutator chains have ranks three and eight, their integer sum is zero, and each chain is primitive. The pairs tested are all six pairs in the first case and all thirty-six in the second; each pair has rank two over the selected field. Rank `D-1` modulo p and the primitive all-ones relation imply that the integer relation module has that sole generator, so the recorded integral relation claim is supported.

The adverse two-boundary homology model has vectors `(1),(-1)` and rank one: the proposed line separation fails, as required. A nonzero boundary-vector difference multiplied by p vanishes modulo p but remains nonzero over the integers and modulo `p^2`. This records why an argument cannot cancel p using one mod-p observation.

### Crossed cocycles: two cases

The program uses genuine affine multiplication and inversion and evaluates the literal surface relator. It checks all generator assignments modulo p for genus two, valuation two, `alpha=(1,0)`, `beta=(0,1)`. At p=2, 8 of 16 assignments satisfy the linear obstruction and 8 violate it; at p=3, 27 of 81 satisfy it and 54 violate it. For the explicit residue assignment `(0,0,1,0)`, all 256 lifts modulo 8 and all 6,561 lifts modulo 27 have nonzero relator values, respectively 4 and 18. Every coboundary considered reduces to zero and satisfies the relator.

Changing the action to the trivial action makes the same witness satisfy the relator; that wrong simplification is rejected. The checks verify the obstruction algebra and a concrete failure of lifting. They do not prove the passage to a suitable open subgroup for an arbitrary nontrivial orientation. The new prime-three input has valuation two, unlike the historical notes' valuation-one example; no historical case reproduction is claimed.

### Alternating form: four cases

For p=2,3 and g=1,2, the group is built using the upper-triangular bilinear map into the exterior square modulo the surface form, with no division by two. Multiplication and inversion determine the commutator, which is independently compared with the exterior wedge. The surface relator is evaluated directly and is the identity.

In genus two, the possible abelian images centralizing `a_1` are exactly its scalar line, with 2 or 3 elements. In genus one the exterior-square quotient is zero, so all 4 or 9 abelian images centralize `a_1`: the closed-genus-one extension is rejected. In each finite quotient the p-th power of `a_1` is the identity, and its centralizer is therefore the whole group. This rejects cancellation of p within a single finite-field quotient. The output is about abelian images; it does not falsely assert that the entire finite class-two centralizer lacks central-coordinate elements.

### UT4 matrices: three cases

For p=2,3,5 the adjacent elementary transvections generate groups of order `p^6`, namely 64, 729, 15,625. The kernel of the first-superdiagonal map has order `p^3`, namely 8, 27, 125; every pair of its elements commutes. Additivity of the first-superdiagonal map is checked along every generator edge during enumeration, and the generating commutators lie in that kernel. Together these establish metabelianity for the enumerated groups.

For `x=I+E12+E23` and `y=I+E34`, direct matrix operations give `[x,y]=I+E24` and its conjugate by x as `I+E24+E14`. These commute, but the conjugate is outside the cyclic subgroup generated by `[x,y]` in each of the three cases. Its inequality with `[x,y]` also rejects the false assertion that metabelianity makes the derived subgroup central. This verifies the matrix witness used to distinguish the metabelian boundary phenomenon; the universal boundary centralizer equality still needs its mathematical proof.

### Additional orbit-growth illustrations: two cases

The compatible residues represent `p^s/(1-p^2)` for `(p,s)=(2,2),(3,1)`, through level six. Actual orbit enumeration gives orbit size `p^max(r-s,0)` and, after level s, projection multiplier p for the orbit norms. For a zero p-component, a delta vector is fixed and its projections remain unchanged. The examples distinguish nonzero-component orbit growth from a zero component. They are illustrative finite cases, not a proof of the new arbitrary regular-exponent extension or a classification at higher derived depth.

## 3. Execution and reproducibility

The completed checker ran once in its package directory and once in a genuinely fresh temporary directory. Both executions were successful on their first run. There was no failing mathematical execution discarded from this record. The minimum-version comment in `requirements.txt` was corrected from 3.8 to 3.9 before execution, because the program uses variadic `math.gcd`; it was a documentation adjustment, not an output-driven mathematical change.

Exact command argv in both runs:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3.12
-I
-B
surface_centralizer_checks_reconstructed.py
--input
input.json
--output
results.json
```

Baseline cwd: `/workspace/scratch/8c71f5d0f6c2/audit_rebuilt/deliverables/code/solvable_surface_groups`. Time: 2026-12-07 00:12:02.428622–00:12:03.206012 UTC. Isolated cwd: `/tmp/solvable-surface-replay-wzmh2881`. Time: 00:12:03.206863–00:12:04.026945 UTC. Interpreter: CPython 3.12.16.

The isolated initial inventory was exactly the program, `input.json`, and `requirements.txt`. The final inventory added only `results.json`; no expected-output file was present. Inputs were hash-identical before and after each run. Both exit statuses were zero and both stderr streams were empty. The two generated JSON files and stdout streams matched byte for byte. The temporary directory was removed only after the actual path, inventory, streams and output were captured. The complete process record is `REPLAY.json`, generated by delivered `replay.py`.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Program | 21870 | `3f4bffcb0d07ab07f79de85c389c788302f2f976aba6cb49897dcef081354861` |
| Input | 3526 | `5af9bfb1769378ac1b446cf051075ba8c4a7479cf4834b0b45de4d75cc126350` |
| Requirements | 113 | `50d5fe791280432e652870747706392fe80afab46b5369ab1d964f03d0d69e47` |
| Replay runner | 5706 | `b4e255e68b48c1f1b1e10d51bfeeaaa182503a5ba371c17a6e33c059df3bf813` |
| Baseline and isolated output, each | 27412 | `189f9c4606b35b8d6baa82a0bc19fc2889a6de2cf7ab600da673b83c38ebfb7b` |
| Replay record | 4967 | `ccb394d5d4c87fa6bac58869679f05c3a24ad99d316880377429dad0aacfb011` |

## 4. Acceptance conditions for manuscript reporting

The paper may report 33 **new** finite cases in the six families, plus two additional orbit-growth examples, and a byte-identical isolated replay of this replacement suite. It must preserve the absence of the old code in the audit record, use the new hashes, and state three covers at two coefficient primes if describing distinct covers. It must not say this run reproduced the missing historical program or output. The closing note must retain the distinction between finite controls and the compactness, cofinality, all-prime, regular-exponent and all-derived-depth proofs.

All actual false-control outcomes above are acceptable and informative. In particular, invisibility of a sign change modulo two and enlargement of a power centralizer in a finite quotient are deliberate retained outcomes. They do not invalidate the integral or inverse-limit proof. Subject to this accurate reporting, no computation blocker remains. The later independent whole-paper review will check that the mathematical text makes no stronger inference from these finite computations.

## 5. Required fresh-directory execution of the delivered replay driver

The audit instruction applies to every executable, including `replay.py`. That driver was therefore executed independently of its first package-directory run, from `/tmp/solvable-surface-driver-vvwt71_u`, whose initial inventory was exactly `replay.py`, `surface_centralizer_checks_reconstructed.py`, `input.json`, and `requirements.txt`. The command was `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3.12 -I -B replay.py`. UTC start/end: 2026-12-07 00:17:26.709422 and 00:17:28.542431. Exit status zero; stderr empty; all four input hashes unchanged.

The driver's new baseline and its new internally isolated output both matched the first baseline mathematical output byte for byte, SHA-256 `189f9c4606b35b8d6baa82a0bc19fc2889a6de2cf7ab600da673b83c38ebfb7b`. The printed counts remained 33 core cases plus 2 illustrations. The stdout fields for temporary path and timestamped replay-record hash necessarily vary; both were verified against the actual generated inner record, not compared as a false claim of deterministic bytes. The exact outer process record is `DRIVER_REPLAY.json`, SHA-256 `ba0a53722201ac43abbbcc9312bd210a87dbc004d49daef25930259defa529a7`; the captured inner record is `DRIVER_GENERATED_REPLAY.json`, SHA-256 `e9f8da62676bd64cabde39b633504f3959bb0122f4adb961b15f7c4ed86b7061`. The actual directory name is retained even though the directory was removed after capture. All delivered executable-file replay gates are now satisfied. No mathematical program or input changed after the initial passing runs.
