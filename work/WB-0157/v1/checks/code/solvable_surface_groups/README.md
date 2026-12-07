# Finite checks for solvable surface groups

## Status and provenance

PASS, 7 December 2026. This is a newly written, definition-based program, with newly selected explicit inputs. The historical `surface_centralizer_checks.py`, its input and its expected output are absent from the supplied archive. This package does not reproduce those missing bytes or their historical output hash. See `MISSING_SUPPLIED_PROGRAM.md`.

Author and computation reviewer: GPT-6 Astra Pro. Effort: inherited from the coordinating session; the exact effort setting is not exposed by the runtime. No human verification. This worker did not write or edit the paper's manuscript. The same worker wrote this replacement checker and executed its baseline and isolated replay; no independent code authorship is claimed.

The checker uses Python's standard library only. Minimum Python version: 3.9. The recorded execution used CPython 3.12.16.

## Reproduce

From this directory, run:

```bash
python -I -B surface_centralizer_checks_reconstructed.py --input input.json --output results.json
```

To repeat both the baseline execution and the isolated replay with a fresh process record:

```bash
python -I -B replay.py
```

The second command regenerates `results.json`, `isolated_results.json`, the captured streams, and `REPLAY.json`. It copies only `surface_centralizer_checks_reconstructed.py`, `input.json`, and `requirements.txt` to an initially empty temporary directory. It supplies no expected output to the program. It records that directory's actual path and initial/final inventories, then removes the directory after capturing its output. The replay compares against the **new baseline**, not against the absent historical expected output.

The recorded invocation used `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3.12` with the arguments printed above. Baseline: 2026-12-07 00:12:02.428622 to 00:12:03.206012 UTC. Isolated replay: 00:12:03.206863 to 00:12:04.026945 UTC, in `/tmp/solvable-surface-replay-wzmh2881`. Both exited zero with empty stderr. The initial isolated inventory contained exactly the three delivered input files; the final inventory added only `results.json`. Every input hash was unchanged. Output and stdout matched byte for byte.

## Exact case scope

There are **33 core cases**, covering all six advertised families, plus **two additional orbit-growth illustrations**. Six cellular complexes mean three distinct finite covers, each computed at two coefficient primes; they do not mean six distinct covers.

| Family | Explicit inputs | Count |
|---|---|---:|
| Cellular chains | `(g,q)=(2,2),(2,3),(3,2)`, each over F2 and F3 | 6 |
| Norm projections | `p=2,3`, coefficient power `s=1,2`, exponent `n=1,p`, auxiliary factor order `b=1,6` | 16 |
| Boundary classes | Once-punctured torus abelian covers with `(q,p)=(2,2),(3,3)` | 2 |
| Crossed cocycles | `p=2,3`, valuation `s=2`, genus 2, `alpha=(1,0)`, `beta=(0,1)` | 2 |
| Alternating form | `p=2,3`, genus `g=1,2` | 4 |
| UT4 | `p=2,3,5` | 3 |
| Additional orbit growth | `p=2,s=2` and `p=3,s=1`, levels 1 through 6 | 2 |

All inputs and all outcomes are retained, including negative outcomes of false controls. No input was selected by testing for a preferred output. The baseline and isolated executions were the first two executions of the completed mathematical checker and both passed; no failing run was discarded.

## What is computed from definitions

### Cellular chains

Vertices are `(Z/q)^(2g)`. An oriented generator edge runs from `v` to `v+e_j`. The program lifts the literal word `product_i a_i b_i a_i^-1 b_i^-1` from every vertex, then separately constructs the printed Fox column. These integer edge chains agree. Their incidence boundaries vanish integrally. Gaussian elimination over F2 or F3 gives Betti vectors `(1,34,1)`, `(1,164,1)`, and `(1,258,1)` for the three covers, at both coefficient primes, agreeing with the covering Euler characteristic.

In each case an entire `a_1` orbit is a translation-fixed cycle whose class remains nonzero after quotienting by the span of face boundaries. Thus the finite-level analogue of the inverse-limit fixed-point assertion is explicitly false. Omitting one oriented edge breaks the boundary identity in all six cases. Flipping its sign breaks the identity at prime 3, but is invisible at prime 2; all three invisible outcomes are retained. The altered integer chain is different even when its reduction modulo 2 agrees.

### Norm projections

The program constructs actual orbits of translation by `n` on a cyclic group of order `M=p*n`, with `b` separate copies. Orbit sums are a basis of finite fixed vectors. It projects from order `k*M` by summing coefficients over fibers, for `k=p` and `k=p^s` (one distinct refinement when `s=1`). Each projected orbit sum is exactly `k` times a downstairs orbit sum. At coefficient modulus `p^s`, the `p^s` refinement kills the image; for `s=2` the smaller `p` refinement does not. Replacing the sum over fibers by taking one section gives a nonzero, incorrect image and is rejected. This tests the finite divisibility mechanism, not the passage to an inverse limit.

### Boundary classes

For a once-punctured torus the graph cover has no attached surface 2-cell. Its lifted commutator chains are the boundary loops. There are four boundary vectors of rank three in the first case, and nine of rank eight in the second. Their sum vanishes over the integers, each vector is primitive, and every pair is independent over the coefficient field: six and thirty-six pairs respectively. Rank `D-1` modulo a prime together with the primitive diagonal relation also verifies that the integer relation module has that sole generator. The artificial two-boundary model `(1),(-1)` has rank one; its line-separation claim is correctly rejected.

Multiplying a nonzero difference of boundary vectors by the coefficient prime makes it disappear modulo that prime and reappear modulo its square. This rejects cancellation of a nonzero integer from a single mod-prime observation. It is not a counterexample to cancellation in the integral profinite module.

### Crossed cocycles

The program evaluates the surface word in the affine semidirect product `(theta,f)(eta,h)=(theta*eta,f+theta*h)` modulo `p^(s+1)`. It compares that evaluation against the linear obstruction, using all 16 or 81 mod-prime assignments. There are 8 or 27 assignments satisfying the obstruction, and 8 or 54 violating it. For the explicit residue witness `(0,0,1,0)`, every lift is enumerated: 256 lifts modulo 8, and 6,561 lifts modulo 27. Every lift has nonzero relator value, respectively 4 and 18. Every coboundary reduces to zero and satisfies the relator. Replacing the orientation by the trivial action incorrectly removes the witness's obstruction and is rejected. These are valuation-two examples at both primes; they do not reproduce the historical prime-three valuation-one sample.

### Alternating form

The code constructs the class-two group from an upper-triangular bilinear map into the exterior square modulo the surface form, without dividing by two. It evaluates actual multiplication, inverses, commutators and the surface relator. In genus two, the abelian images centralizing `a_1` are exactly its scalar line, with 2 or 3 elements. In genus one the quotient exterior square has dimension zero and all 4 or 9 abelian images centralize `a_1`, rejecting the false genus-one extension. In all four finite groups `a_1^p` is the identity, so its centralizer is the entire finite group. This rejects any attempt to cancel the coefficient prime inside that one finite quotient.

### UT4

The program generates the entire upper-unitriangular matrix group from the three adjacent elementary transvections: orders 64, 729 and 15,625. The kernel of the first-superdiagonal map has orders 8, 27 and 125; every pair in that kernel commutes, and the quotient map is verified on every generator edge. This verifies metabelianity of these finite groups. For `x=I+E12+E23` and `y=I+E34`, direct matrix multiplication gives `[x,y]=I+E24` and `x[x,y]x^-1=I+E24+E14`. The two elements commute, but the latter is outside the cyclic subgroup generated by the former, for each prime. They are unequal, rejecting the false claim that a metabelian derived subgroup must be central.

### Additional orbit-growth illustrations

The compatible residues represent `p^s/(1-p^2)` in Z_p; this has nonzero p-component and valuation `s`. Explicit orbit enumeration through level six gives orbit lengths `p^max(r-s,0)` and, after level `s`, a factor `p` under projection of orbit norms. For the identically zero component, the delta vector remains fixed and projects unchanged. These two examples distinguish the mechanisms in the regular and zero-component cases. They prove no universal assertion about arbitrary prime sets, arbitrary regular profinite exponents, or higher derived quotients.

## Limits

No numerical part proves compact inverse-limit exactness, the all-prime conclusion, all derived depths, centralizer equality in an infinite profinite group, or the absence of all nonregular exponents at higher depth. Those conclusions require the manuscript's mathematical arguments. The code checks only the explicit finite objects and algebraic identities described above. Finite quotients can have larger centralizers, and the output deliberately records examples where they do.

## Integrity

| File | Bytes | SHA-256 |
|---|---:|---|
| `surface_centralizer_checks_reconstructed.py` | 21870 | `3f4bffcb0d07ab07f79de85c389c788302f2f976aba6cb49897dcef081354861` |
| `input.json` | 3526 | `5af9bfb1769378ac1b446cf051075ba8c4a7479cf4834b0b45de4d75cc126350` |
| `requirements.txt` | 113 | `50d5fe791280432e652870747706392fe80afab46b5369ab1d964f03d0d69e47` |
| `replay.py` | 5706 | `b4e255e68b48c1f1b1e10d51bfeeaaa182503a5ba371c17a6e33c059df3bf813` |
| `results.json` | 27412 | `189f9c4606b35b8d6baa82a0bc19fc2889a6de2cf7ab600da673b83c38ebfb7b` |
| `isolated_results.json` | 27412 | `189f9c4606b35b8d6baa82a0bc19fc2889a6de2cf7ab600da673b83c38ebfb7b` |
| `REPLAY.json` | 4967 | `ccb394d5d4c87fa6bac58869679f05c3a24ad99d316880377429dad0aacfb011` |

The result includes the Python version, so byte-for-byte equality across different interpreter versions is not promised. The recorded isolated replay used the same interpreter as the baseline. No third-party dependency is needed or installed.

## Fresh execution of the replay driver itself

The delivered `replay.py` was also executed from an initially empty directory containing exactly the four delivered files: that driver, the mathematical checker, `input.json`, and `requirements.txt`. The command was `/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3.12 -I -B replay.py`, cwd `/tmp/solvable-surface-driver-vvwt71_u`, at 2026-12-07 00:17:26.709422–00:17:28.542431 UTC. It exited zero with empty stderr. Its two generated mathematical outputs matched the first baseline byte for byte, and its own internal isolated replay passed. Thus every delivered executable has an input-only fresh-directory execution.

The driver's stdout contains a fresh temporary path and the hash of a timestamped process record, so those two fields vary. They were checked against the actual generated record; deterministic result hashes and counts agreed. `DRIVER_REPLAY.json` contains the exact command, inventories, input hashes, streams, times, nested process record and comparison outcomes; its SHA-256 is `ba0a53722201ac43abbbcc9312bd210a87dbc004d49daef25930259defa529a7`. The inner generated record is also preserved as `DRIVER_GENERATED_REPLAY.json`, SHA-256 `e9f8da62676bd64cabde39b633504f3959bb0122f4adb961b15f7c4ed86b7061`. The fresh directory was removed after capture. No mathematical code or input changed after the first successful executions.
