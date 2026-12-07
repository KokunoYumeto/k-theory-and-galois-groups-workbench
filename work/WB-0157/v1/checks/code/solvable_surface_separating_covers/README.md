# Separating-curve cover incidence: finite definition-based checks

This separate package checks the geometric step used for separating curves in paper07. It leaves the earlier `solvable_surface_groups` computation package unchanged. The program and replay driver were written by GPT-6 Astra Pro, with inherited effort whose exact setting is not exposed by the runtime, on 7 December 2026. The program author did not write or edit the mathematical manuscript. No human or formal verification is asserted.

## What is actually constructed

The input gives a closed genus-g surface, a cut into genera h and g-h, and the images of its 2g handle generators in a finite deck group `(Z/q)^d`. The program checks surjectivity of that deck map by subgroup enumeration and follows the actual commutator words for the two pieces and the complete surface relation. The separating boundary has trivial deck image in the declared cases.

It then enumerates the images L and R of the two piece groups. Connected components above the pieces are the actual cosets D/L and D/R. Boundary lifts are cosets of the boundary-image subgroup. A lift labeled a is glued between its containing left and right piece cosets. The graph is therefore generated from the covering data; a complete bipartite graph is **not** constructed by assuming the theorem.

Every labeled edge is deleted and connected components are recomputed. For each nonbridge, a path through the remaining edges supplies an integral cycle with coefficient one on the distinguished edge. Its incidence boundary is checked to be exactly zero over the integers. Every vertex-pair edge multiplicity is also recorded. The output retains the failure of the claim that every adjacent pair has at least two edges.

## Declared finite cases and outcomes

| Input case | Graph derived from cosets | Edges | Bridges | Integral four-cycle certificates | Edges per adjacent pair |
|---|---|---:|---:|---:|---:|
| Full genus 2, h=1, q=2 | K(4,4) | 16 | 0 | 16 | 1 |
| Full genus 3, h=1, q=2 | K(16,4) | 64 | 0 | 64 | 1 |
| Genus 2, h=1, q=2, quotient killing the right piece | K(1,4) | 4 | 4 | 0 | 1 |

All three cases were specified before the first execution. Every outcome is retained. The star is the adverse control: arbitrary abelian quotients cannot replace the full abelian quotients in the proof. The one-edge-per-pair counts refute the relevant intermediate multiplicity claim in Boggi's proof of Lemma 3.10, arXiv:1111.2372v4, PDF page 14, while the full-cover nonbridge conclusion remains valid. No claim is made here to have checked every case of that external lemma.

The finite calculation does not prove the all-genus, all-modulus, all-prime, mixed-prime-exponent, compact-intersection, or unbounded-derived-depth assertions. Those require the mathematical proof. It also does not test the surface-module metabelian centralizer argument numerically.

## Reproduce

Python 3.9 or later and its standard library suffice. No package installation or network connection is required.

```bash
python3 -I -B separating_cover_incidence.py --input input.json --output results.json
python3 -I -B replay.py
```

The second command performs a baseline run, copies only the checker, input and requirements into a newly created temporary directory, runs there, and compares generated output bytes. It writes `REPLAY.json`, captured stdout/stderr, and the isolated output. It records actual temporary paths before deleting them. Existing generated records will be replaced if the command is rerun; the new mathematical output should have the same hash, whereas timestamps and temporary paths necessarily change.

The delivered `replay.py` itself was additionally executed from a fresh directory containing only that driver and its three declared inputs. That outer execution is recorded in `DRIVER_REPLAY.json`; its generated inner metadata is retained as `DRIVER_GENERATED_REPLAY.json`. All executions returned zero with empty stderr, unchanged input hashes, and matching mathematical outputs. There was no failed mathematical execution discarded from this record.

## Delivered artifact hashes

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `separating_cover_incidence.py` | 13096 | `8b5d88951b68a1d40d4aec5e60864bab482524a65f2a15cc6d13afe90e4edd55` |
| `input.json` | 1315 | `a665fc0d974d8f4c2959d4051a82f92d7b7537b13cbbc7511fffad91b37a4e1e` |
| `requirements.txt` | 110 | `ac0346b3fc04128d21dd8bc50a95adca3ad2e715944047e668695979e9105864` |
| `replay.py` | 4824 | `b478bb01f82be7180f0a0e87f28e3a3c2623008441b33807d37df308b0d9ca96` |
| Each mathematical output | 177186 | `ead7e635e39207e572b607a19a9e18c7270673728b5b23b51adbeb0275620aea` |
| `REPLAY.json` | 5220 | `3edc3ff83f5647d0cd9feb02aef874f2cfb569734f103d5b4bb518e101ae4041` |
| `DRIVER_REPLAY.json` | 3973 | `bcb2b8401805bc9060e438506e88ceb606179718986e885274a93c48df161841` |
| `DRIVER_GENERATED_REPLAY.json` | 5161 | `163c1ebe2327404ce46ff30da687f6f63beda4d3d510c0b4292b2d2933924744` |

The mathematical output contains every coset, boundary-word trace, gluing incidence, edge-deletion component list, vertex-pair multiplicity, and integral cycle certificate, rather than only aggregate counts. Exact process commands and times are in the replay records and in paper07's `COMPUTATION_REVIEW_SEPARATING.md`.
