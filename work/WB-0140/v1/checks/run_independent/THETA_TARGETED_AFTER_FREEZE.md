# Theta: checks after the statement-first freeze

3 December 2026. Checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode.

## Exposure and outcome

`THETA_STATEMENT_FIRST.md` was frozen at 10:25:46 UTC, before opening any Paper05 proof. Its SHA-256 is `f3253b4a1e3a566cb3444659ad11fcd7b5819cd2f611a95e36474f169606b2ea`; it remains unmodified. Subsequently I read the five principal theorem proofs in the current self-contained main source, including the monodromy and density argument and the complete supersingular-pencil, ordinary-quintic, and rank-one small-degree arguments. I also read the relevant adjacent corollaries while checking their use. This is a focused second review of those five principal results, not a claim to have repeated the root's full-paper review or all eight original program replays.

All five principal results pass this comparison. The field theorem, the generic and asymptotic pencil assertions, the quintic parametrization and its finite examples, and the rank-one multiplicity theorem agree with the complete independent calculations frozen above. The generic positive-rank torsion exclusion in the frozen notes uses an alternative deformation from the pencil; the manuscript instead uses simultaneous symplectic monodromy. Both arguments have their dependencies stated. The remaining monodromy interface in my density reconstruction has now been checked at the primary-source locators below. The special e=19 bound has now been checked by a separately written post-exposure enumeration and incidence count. No manuscript change is requested by this review.

## Exact monodromy and counting interfaces

Achter and Pries (2008), Theorem 4.5, explicitly allows g=2 provided f≠0 and gives both full mod-ℓ and full ℓ-adic symplectic monodromy for every ℓ≠p. I read its statement and its proof, including the low-genus base case and the Hecke-stable nonsupersingular locus argument. Its Lemma 5.2 identifies the monodromy after adding tricanonical frames: the connected frame fibre makes the induced map of fundamental groups surjective. Thus the restrictions g=2, characteristic two, f∈{1,2}, and ℓ odd are exactly within the cited scope. Supersingular rank-zero strata are explicitly outside this input, which is an important control.

Ozman and Pries, Proposition 4.3 and its proof, supplies the irreducibility of the full symplectic level-ℓ torsor in this setting before passing to the cyclic-cover moduli space. This is the interface used to pass to a nonempty smooth open of the framed component. It does not silently infer generic-point surjectivity from an arbitrary singular integral base. Once the torsor is irreducible, its pullback by the smooth geometrically integral frame family and then restriction to the stated open preserves irreducibility. The odd Tate modules of the relative Frobenius twist are identified by its two-power isogeny, up to a symplectic similitude, which leaves fullness unchanged.

Landesman et al. (2017), Theorem 1, applies to closed subgroups of Sp_(2g)(Z_ℓ) for g≥2, including ℓ=3; it promotes full residual image to full integral image. Proposition 1(b) makes Sp₄(Z/ℓ^a) perfect for all odd ℓ. I read these exact statements, the commutator proof, and the relevant odd-prime lifting proof interface. Its small-prime base case includes an external Magma computation; I have not claimed a fresh execution of that source computation. The source theorem, rather than a new computation of all its maximal subgroups, is the imported result. The manuscript's separate simple-quotient argument then correctly produces joint monodromy at distinct odd primes: each nonabelian simple quotient is PSp₄(F_ℓ), the orders distinguish the primes, and perfectness rules out a common abelian simple quotient.

The full monodromy argument in the manuscript therefore closes the explicitly conditional interface in Section 4 of the frozen reconstruction. My alternative density reduction needs only an open geometric image at each prime, not independence of different prime images. Its union bound is consequently valid as written.

Poonen (2017), Theorem 7.7.1(i)–(ii), gives a uniform finite-field estimate for fibres of a finite-type family over Z, with constants depending on that family. I read the exact statement and the proof sketch. The manuscript constructs bounded-complexity equivariant affine embeddings for the finitely many level-j twists, so those twists fit such a family for fixed j. The multiplier can vary with m without altering the finite-level constant. The order of limits is correct: first m tends to infinity for fixed j, then j tends to infinity. The decreasing continuous Haar probabilities tend uniformly to zero on the compact multiplier space because the determinant polynomial is not identically zero on any similitude coset. The same proof on a finite étale cover can be replaced by the simpler fibre-degree bound used in the manuscript; its geometrically integral dense opens still have the required main term.

### Current source receipts used in this second check

The bytes were retrieved in this stage by the root and read at the above locators by this checker. The arXiv primary pages and PDFs for AP and LSTX were additionally opened during this check. These are source verifications, not independently re-proved external theorems.

| Source | Locator checked | Current representation SHA-256 |
|---|---|---|
| Achter & Pries (2008) | Theorem 4.5 and proof, low-genus base case; Lemma 5.2 and proof | TeX source archive `0588f1990bccee3a99953030b5977e33ac1c25ecf8bd7827df16fd076df9f858` |
| Landesman, Swaminathan, Tao, & Xu (2017) | Theorem 1; Proposition 1(b); relevant odd-prime proof interface | TeX source archive `31786723321e90ca9c27f25eee100bd6710c972d99432c4b79c72491b8184c37` |
| Ozman & Pries | Proposition 4.3 and proof; preceding Theorem 4.2 | PDF `cca7da36fc5c1c572f136f0d26bded41a5b229b942efba743fb5924facf8c28f` |
| Poonen (2017) | Theorem 7.7.1(i)–(ii), pp. 222–223, statement and proof sketch | PDF `42e92ce4599420f6b72139e78cb9f5230e4bf81258c202e7cee4716887353579` |

## Separate check of the sharper degree-nineteen count

This computation was written **after** reading the manuscript proof, so it is a separate implementation and targeted check, not a blind derivation of the sharp count. It reads no original checker or supplied result matrix. The program `theta_statement_first/pencil_e19.py` factors every odd n<68,590, computes ord_n(2) by modular powering, applies the necessary difference bound, and reconstructs the packet search from sets of residue classes.

The initial admissible list is exactly

    191,229,361,419,457,571,573,647,687,955,1083,1257,1371.

For U=〈2,−1〉 and H=〈2^19,−1〉 in (Z/n)×, primitive rank zero forces theta to contain at least one full H-coset in every U-coset. Normalize one primitive theta point to one, so H is the first packet. The program enumerates the remaining choices recursively and rejects a partial union whenever any nonzero difference has more than two ordered representations. This rejection is monotone under adjoining packets, and every necessary choice is examined. It leaves precisely 191 and 229. The largest rejected search, at 457, visits 26,316 nodes. Saved witnesses for the two survivors are independently checked for symmetry, Frobenius stability, occupancy of every U-coset, and the difference condition. The three explicit representations of difference two at n=419 provide a rejecting control.

The final incidence bound was also checked algebraically, independently of the integer evaluation. For a surviving prime ℓ, write N=ℓ²−1. There are N/2 nonzero elliptic abscissas, hence N(N−2)/8 unordered pairs of distinct abscissas. If h_ℓ counts a²=−1 in F_ℓ, exactly Nh_ℓ/8 pairs are special pairs represented by (R,aR): two signs in each coordinate and swapping give eight distinct ordered representatives. The remaining N(N−2−h_ℓ)/8 pairs are ordinary.

For a cyclic subgroup generated by (R,S), equality of ordered abscissas for two primitive multiples gives only the two common-sign choices. Swapping the coordinates can add two more only when S=aR and a²=−1; a²=1 would make the two abscissas equal and is excluded. Thus a bad parameter using M primitive theta points consumes at least ceil(M/2) ordinary pairs or ceil(M/4) special pairs. A pair determines the parameter uniquely by its sum. Choosing one offending subgroup for each bad parameter suffices for the bound even if it admits others.

The exact counts are:

| ℓ | M | h_ℓ | Ordinary pairs | Special pairs | Bad-parameter bound |
|---|---:|---:|---:|---:|---:|
| 191 | 10 | 0 | 166,339,680 | 0 | 33,267,936 |
| 229 | 12 | 2 | 343,717,980 | 13,110 | 57,290,700 |

Their sum is 90,558,636. Therefore

    4^19 − 4 − 90,558,636 = 274,787,348,304.

The program ran twice in new empty directories containing only its own source. Both outputs agree; receipts and hashes are preserved in `theta_statement_first/pencil_e19_runs.json`. The executable and output are new review material; no external source or unchanged original program is copied into this directory.

## Comparison of the divisor calculations

The quintic norm in the frozen proof uses D=W₀+W₁+3W∞ and h=α+βx+(x+d)y, whereas the manuscript writes a function for the linearly equivalent divisor 5B directly with denominators x(x+1). Multiplication by the explicit principal divisor connecting these representatives explains the difference. Their coefficient equations, excluded roots, and parametrization agree exactly. The new geometric F₄ eliminant uses a squared rational parameter equation and a larger explicit forbidden factor, while the original uses its unsquared coefficient auxiliary variables before eliminating. Both are legitimate over the algebraic closure, because squaring is injective there. The new program's 27 saturated gcds equal one, with the F₈ positive case retained.

The rank-one proof likewise agrees after x↦1/x. The independent norm gives t=a⁻⁴ in the original x-coordinate; the manuscript's pole coordinate u=1/x gives r=a⁴. Both yield ba^16=1 and two opposite nonzero theta points generating exactly one of the 156 quintic lines. The cubic gap argument is identical in content and correctly uses the computed Raynaud point.

## Separate targeted check of the root's Fermat reconstruction

After freezing the theta attempt, I read `FERMAT_ROOT_BLIND_ATTEMPT.md`. Its independent proof of integral localization for T_p Jac(X_(p^r)), p an odd regular prime, passes a targeted check. The potentially delicate action interface is valid in coordinates a=−X/Z, b=−Y/Z with a^n+b^n=1 and the cover u=a^n. The compatible lifted unit tangential fibre is a=u^(1/n), b=(1−u)^(1/n). Its geometric group has the full induced pro-p topology: intersecting the finitely many deck conjugates of a p-power-index normal subgroup gives a p-group extension by the p-power deck group. The based action on the ambient free pro-p Frattini quotient is χ_p mod p, hence trivial over Q(ζ_p); the kernel in the automorphism group is pro-p. Restriction to the stable cover subgroup and any deck/path conjugations retain a pro-p image. Changing to the signed manuscript tangent multiplies its leading coefficient by −1, whose p-primary Kummer class is zero for odd p.

The remaining steps also pass: good reduction gives trivial inertia action; the weight-one Tate module has no Frobenius eigenvalue N(v), so every continuous cocycle is unramified away from p; regularity and the unique prime over p make the local decomposition image all of the maximal unramified-outside-p pro-p source; the cocycle graph factors through that source; and restriction-corestriction across the degree-p−1 cyclotomic extension is injective integrally. This is a targeted check of the root's fresh independent proof, not another blind reconstruction by this checker.

## References

Achter, J. D., & Pries, R. (2008). Monodromy of the p-rank strata of the moduli space of curves. *International Mathematics Research Notices*, 2008, rnn053. https://arxiv.org/abs/0707.2110

Landesman, A., Swaminathan, A. A., Tao, J., & Xu, Y. (2017). Lifting subgroups of symplectic groups over Z/ℓZ. *Research in Number Theory, 3*, Article 14. https://arxiv.org/abs/1607.04698

Ozman, E., & Pries, R. Ordinary and almost ordinary Prym varieties. Primary author version, Proposition 4.3. https://arxiv.org/abs/1502.05959

Poonen, B. (2017). *Rational points on varieties*. Graduate Studies in Mathematics, 186. American Mathematical Society. https://math.mit.edu/~poonen/papers/Qpoints.pdf
