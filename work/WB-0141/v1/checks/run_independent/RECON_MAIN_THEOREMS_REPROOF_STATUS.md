# Paper04: completed independent proof of the principal arithmetic theorems

**Status: PASS, relative to the explicitly identified and freshly verified published inputs.**

Completed on 3 December 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent review_s6_123.

One independent proof chain covers the three overlapping formulations in the statement packet:

| Permanent statement label | Independently reconstructed conclusions |
|---|---|
| thm-recon-jardenreconstructionintro | Almost-everywhere scalar integrality and equality b=a^m for every finite extension and every nontorsion a; exact torsion exclusion; Kummer faithfulness; R(E). |
| thm-recon-two-line | The number-field instance of the same scalar conclusion and R(E), with the exact exclusion of torsion elements. |
| thm-recon-finitely-generated | The finitely generated characteristic-zero base-field formulation, including all finite extensions, Kummer faithfulness, R(E), and the exact range of (S). |

These are not three separate independent whole-paper reviews. They are three statements established by one separately reconstructed arithmetic-and-geometric argument.

## Evidence and exposure

The only Paper04 manuscript material opened was RECON_ARITHMETIC_STATEMENTS_ONLY.tex, SHA256 eccf03cd573242fbc74efa420a798fcf031d4725c0acff07e60cc5731425ae2c. It contains statements, definitions and published interfaces. **No Paper04 manuscript proof has been opened.**

The arithmetic argument was frozen at 10:27:37 UTC. The geometric argument was subsequently reconstructed and frozen at 10:43:58 UTC, before any manuscript-proof exposure. Exact hashes and timestamps remain in the two freeze JSON records. The arithmetic freeze accurately records R(E) as still open at its earlier timestamp; the later geometric record closes that independent-proof gate.

External literature was consulted during reconstruction. Its exact exposure and role are recorded in RECON_ARITHMETIC_POSTFREEZE.md and the eleven-row RECON_ARITHMETIC_SOURCE_AUDIT.tsv. The independent character of this check means independence from the Paper04 proofs; it does not mean that standard published inputs were re-proved without consulting their sources.

## Proof chain

For the arithmetic part, work over a finite Galois field M containing the finitely many elements at issue and over the full cyclotomic extension C=M(mu_infinity). Divisor theory and S-units give finite saturation of the relevant multiplicative lattice. An irreducible prime-degree radical extension cannot sit in the abelian extension C/M unless its degree and the cyclotomic degree are compatible; this gives the full Kummer translation kernel at every sufficiently large prime. The kernels at distinct primes are independent because they have coprime degrees.

After conditioning on the cyclotomic/base images of the two sampled generators, an explicit commutator has uniformly distributed Kummer translation and trivial cyclotomic action. At each suitable prime, the event that it kills the first multiplicative element and detects a multiplicatively independent second one has probability (ell-1)/ell^2. The divergent sum over primes and conditional independence rule out every scalar relation at once.

At each fixed coefficient prime, the elementary Sah cocycle identity bounds the restriction kernel uniformly through all powers. Finite saturation then makes the ell-adic Kummer translation image an open full-rank lattice. The same commutator gives nonzero rational ell-adic Kummer class for every nontorsion element almost surely. This provides a zero Zhat-annihilator, yields integral scalars, and, together with the direct cyclotomic torsion argument, gives the equality b=a^m. Countability handles all finite fields, elements and coefficient primes simultaneously.

The exact primary Jarden–Petersen theorem supplies the abelian-variety divisibility input. The semiabelian criterion is confirmed in Asayama–Taguchi and is also proved directly in the post-freeze notes using compatible finite sets of division points.

For the geometric part, Carlson–Haine–Wolf reduce reconstruction to pinned maps from a pointed regular affine source to G_m. The generalized Albanese finite-kernel theorem factors the geometric Kummer character through its Tate module. Kummer injectivity makes the pinned point values descend to a group map on all geometric Albanese points. Applying (S) over finite fields of representation forces integral coefficients on the torus.

The resulting algebraic torus character has an obstruction in the dual abelian variety. An explicit finite-level section formula identifies the torsion extension's descent cocycle with the Kummer class of this obstruction. The integral Tate retraction splits every torsion level, so Kummer faithfulness kills the obstruction. The remaining abelian Tate character is zero by Weil duality and compatible division. The algebraic character consequently induces exactly the original point function. The Carlson–Haine–Wolf criterion and rigidity yield R(E).

## Separate checks

The coordinator separately targeted-checked the arithmetic proof: cyclotomic radical independence, conditional Haar independence, the commutator witness, and the all-depth Sah argument all passed. The coordinator also supplied the direct infinite-cyclotomic-image observation used for torsion injectivity; that contribution is explicitly attributed in the arithmetic record.

Agent review_s6_45_aut separately read the frozen geometric proof and returned **PASS with no mathematical correction**. The check covered the generation of all Albanese points, finite representation fields, integral character descent, the finite-level extension/Kummer formula, vanishing of the remaining abelian character, and the exact reconstruction criterion. The checker also opened the relevant primary interfaces. The detailed attributed record is RECON_GEOMETRIC_TARGETED_CHECK.md.

The second check is a targeted review of a supplied proof, not another statement-first reproof. Neither reviewer claims to have independently certified all proofs of the imported external theorems.

## Deliverable records

- RECON_ARITHMETIC_BLIND_REVIEW.md and RECON_ARITHMETIC_FREEZE.json.
- RECON_GEOMETRIC_BLIND_REVIEW.md and RECON_GEOMETRIC_FREEZE.json.
- RECON_GEOMETRIC_TARGETED_CHECK.md.
- RECON_ARITHMETIC_POSTFREEZE.md.
- RECON_ARITHMETIC_SOURCE_AUDIT.tsv.
- RECON_ARITHMETIC_CHECK_EVENTS.tsv.
- RECON_MAIN_THEOREMS_REPROOF_STATUS.json.

No main paper source or PDF was changed by this independent check. No historical check is asserted as a fresh event.
