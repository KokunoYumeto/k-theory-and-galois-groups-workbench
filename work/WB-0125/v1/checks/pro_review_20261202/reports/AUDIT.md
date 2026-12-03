# GPT-6 Astra Pro — targeted audit of Theorems E/F and computation links

**Paper:** `E_IA_00B_SHADOWS`, and no later paper. **Reviewer:** GPT-6 Astra Pro (OpenAI), instance `p01_recursion`. A separate mode and effort setting are not exposed by the runtime. **Date:** 2 December 2026.

## Provenance and scope

I read `ITEM.md`, `CHANGES.tsv`, and the submitted manuscript, including the proofs, before the checks described here. These are **targeted proof checks**, new exact computations, and separate-instance code checks. None is claimed as an independent mathematical re-proof conducted before seeing the manuscript. The supplied metadata identifies the manuscript as Claude-origin and identifies some earlier Pro contributions; those credits are retained.

My primary proof assignment is Theorems E and F. I also checked the exact new application D(v), supplied the computational implementations described in `../computations/COMPUTATION_AUDIT.md`, and separately read/replayed the other mathematical reviewer's A/B group and dessin/elliptic programs. The other reviewer owns the full A/B proof audit; root owns C/D. Fetched sources remain outside the return materials, under `sources/p07`.

## 1. Theorem E: boundary correction and complete matrix argument

### E.1. The literal boundary q=1 is false

The submitted statement permits an integer prime to six without explicitly excluding one. At q=1 its target is PB3, its quotient of PB3 is trivial, its `N_ord` is one, and it has one shadow. The proposed field is Q(zeta_4,2)=Q(i), of degree two. Thus the literal unrestricted statement fails. The refined statement **`thm:E-q-positive`** requires **an integer q>1 prime to six**. The parent reviewer separately checked this counterexample and precise repair. No further restriction on a positive composite q is needed.

### E.2. N_ord and the matrix calculation

For odd q>1, the unipotents U and V have order q; their squares also have order q. The central braid c maps to −I, of order two. Thus N_ord=2q. Write lambda=2m+1 and let (v1,v2) be the second column of phi(f)^{-1}. Direct conjugation gives the printed rank-one formula for T(sigma2), and the trace of W=T(sigma1 sigma2) is t=2−lambda²v2². The central relation is W³=−I because lambda is odd. Cayley–Hamilton gives

`(t²−1) W = (t−1) I`.

The inference over the possibly nonreduced ring Z/q deserves a sentence: modulo every prime divisor p of q, W is nonscalar. Otherwise T(sigma1),T(sigma2) commute, the braid relation forces them equal, and W=U^{2lambda} would be nonscalar because p is odd and lambda is a unit. The off-diagonal entries and the difference of the diagonal entries of W therefore generate the unit ideal of Z/q. Comparing those entries in the displayed equation forces t²−1=0 in Z/q, not merely modulo its radical; the diagonal equation then gives t=1. Hence lambda²v2²=1 and v2 is invertible.

With beta=v1/v2 and D=[[lambda,beta],[0,1]], direct multiplication gives T(sigma_i)=D phi(sigma_i) D^{-1}. This is valid for arbitrary q prime to six, with no field-only diagonalization step.

### E.3. Passing from SL2 back to the full marked quotient

The matrix calculation alone concerns the SL2 projection. To finish the asserted statement about B3/N, use perfectness. Elementary matrices generate SL2(Z/q); the commutator with diag(2,1/2) sends U(t) to U(3t), and 3 is invertible. The corresponding lower elementary matrices are also commutators. Thus SL2(Z/q) is perfect. It has no common nontrivial quotient with the solvable group S3. Goursat's lemma identifies the image of the two surjections from B3 with their full product:

`B3/N = S3 × SL2(Z/q)`.

Since lambda is odd and f is pure, T induces the identity on the S3 factor and D-conjugation on SL2. It is consequently onto and has kernel N. This both proves that every such hexagon pair is a shadow and proves isolation. The exact proposed insertion is `PROPOSED_E_PRECISION.tex`; root separately checked it before insertion.

### E.4. Injectivity of parameters and the arithmetic image

The relation T(Delta)=f^{-1} Delta c^m determines f from T and m. The data are lambda modulo 4q, equivalently m modulo 2q, and beta modulo q. Thus the order is bounded above by q phi(4q). Composition of the upper triangular D matrices gives the ordinary affine semidirect law.

I opened Nakamura–Schneps' actual author PDF, Theorem 2.5 on author/PDF page 11, and visually inspected the formula. Its inputs are exactly upper(2) and lower(−2), matching x and y here. The sign is positive for lambda=1 mod4 and negative for lambda=−1 mod4. Inverting the symmetric displayed matrix makes beta=8rho. The exact q=5,7 enumeration checks this sign and normalization for every accepted pair.

For each odd prime p dividing q, 2 cannot be a p-th power in L=Q(zeta_{4q}). If a p-th root lay in L, so would its positive real conjugate, since zeta_p lies in L. But Q(2^{1/p}) is nonnormal over Q, whereas every subfield of the abelian extension L/Q is normal. The standard odd-exponent binomial/Kummer criterion therefore gives [L(2^{1/q}):L]=q. The arithmetic image reaches the upper bound and its kernel is exactly the stated field stabilizer. This proves E in the repaired range.

Xia's original thesis was independently retrieved from Temple. Theorem 4.2, printed p.42/PDF49, gives the prime-power charming-pair classification; Conjecture 4.5, printed p.46/PDF53, asks that these be all shadows and that the target be isolated. Both passages were read as text and visually. E genuinely addresses that stated conjecture, with the broader composite-q hypothesis as proved above.

## 2. Theorem F: trace classification, component count, and weakened generation

### F.1. Operative sources and the unavailable original

The original Macbeath chapter could not be retrieved: the publisher's chapter and volume endpoints returned HTTP403. Bibliographic metadata and the chapter's identity were verified, but **the original chapter is not claimed as read**. Exact operative results were instead inspected in primary research articles which explicitly credit Macbeath:

- Chen (2024), Lemma 5.2.9 and Theorem 5.2.10, printed pp.398–399/PDF98–99: the nonsingularity discriminant, existence of all trace triples, and one GL2-conjugacy class for a nonsingular triple.
- Garion, actual inspected file arXiv:1003.2792v3 (25 July 2013), §2.3 pp.8–9/Table3 and §3.3 p.12: the subgroup classification and the nonsingular/structural distinction.
- Chen, Definition5.2.12 and Proposition5.2.13 pp.400–401, and the explicit descent to the full outer automorphism group of PSL2(Fp) on p.419/PDF119: for a prime field the required automorphisms are the diagonal ones, represented by GL2 conjugation.

The replacement keeps Macbeath's credit and states the exact modern locators. See `PROPOSED_F_SOURCE_PRECISION.tex` and `SOURCE_RECEIPTS.json`. The broader and unneeded Proposition6.4.1 of Chen is not an operative import here.

### F.2. Existence and full generation

For the proposed traces (0,1,t), t=zeta+zeta^{-1}, the nonsingularity discriminant is t²−3. If it vanished, u=zeta² would satisfy u²−u+1=0, hence u^6=1. The projective order of the product would divide six, contrary to k≥7. Thus the trace triple is nonsingular and is realized uniquely up to GL2(Fp) conjugation.

Its projective subgroup is not structural. The finite groups A4,S4,A5 have no element of order at least seven. In a dihedral group, an element of order three is a rotation; multiplying it by an involution gives order two if the involution is a reflection, and order at most six if it is a rotation. Hence the group is not dihedral. Finally, a prime field has no proper subfield, and the PGL subfield case requires a proper square extension. The projective image is PSL2(p). The trace-zero lift squares to −I, so the two SL2 lifts in fact generate the full SL2(p), though only projective generation is used.

### F.3. Counting marked kernels

Changing lifts in SL2 changes t to −t; simultaneous PGL2 conjugacy preserves t². Since every automorphism of PSL2(p) is induced by PGL2(p), two epimorphisms with the fixed free-product marking have the same kernel exactly when their trace squares agree. For primitive 2k-th roots, inversion identifies zeta with zeta^{-1}. If k is odd, negation changes the lift order from 2k to k; if k is even it remains in the primitive2k set and supplies a second identification. In either case there are phi(k)/2 trace squares.

The product statement B3/N=PSL2(p)×S3 again follows from the absence of a common nontrivial quotient. N_ord is the order of phi(sigma1)², namely k/gcd(k,2). An odd multiplier prime to N_ord is prime to k and takes the trace square to (zeta^lambda+zeta^{-lambda})². Conversely cyclotomic multipliers realize all unit exponents. Thus the component has exactly phi(k)/2 objects.

For the full four-strand targets, the forgetting lemma gives the restriction quotient PSL2(p)×(Z/N_ord)^3. A homomorphism from this product onto PSL2(p) kills the abelian factor: its image commutes with the image of the perfect factor, which must be the full simple group. Thus that quotient has only one normal subgroup with quotient PSL2(p). This recovers N from N4 and preserves the count of distinct objects. No assumption that the four-strand component has no additional objects is made; F(i) only asserts the appropriate lower bound there.

### F.4. The weakened-generation construction

Let k=k'lambda with k'≥7 and odd lambda>1. The element phi(sigma1)^lambda has order k'. The same trace theorem gives a surjection psi whose first braid image is exactly this element: begin with the required conjugacy class and conjugate by PGL2 to fix the chosen representative. With f=phi(Delta)psi(Delta)^{-1}, all three printed matrix identities follow from Delta²=c and the standard conjugation identities. I checked the order and inversion conventions, then verified the identities exactly in the p=41,k=21,lambda=3 example.

Because phi(F2)=PSL2(p) is perfect, f has a representative in [F2,F2]. In the forgetting lemma, the unit condition is needed for generation, not for lifting the two hexagons and pentagon identities. Thus the pair gives the asserted homomorphism of PB4. Each forgetting projection composed with T is onto the simple factor, because its three-strand action is psi up to strand permutation and conjugation.

The four kernels are distinct: a suitable pure generator is killed when one of its strands is forgotten but has a nontrivial lambda-th-power image under another projection. For a subdirect product of copies of a nonabelian simple group, distinct projection kernels force the full product. This proves surjectivity on PB4. The implementation records all six distinguishing witnesses and separately enumerates each simple projection; it does not pretend to enumerate the enormous product group.

Finally lambda divides k and is odd, hence is a nonunit modulo k/gcd(k,2)=N_ord. It fails on PB2 and on the (Z/N_ord)^3 abelian quotient of the PB3 restriction. There is no conflict with the onto forgetting projections: those projections discard this abelian quotient.

## 3. Exact added application D(v)

Root's exact `root_checks/proposed_D_application.tex` was read separately before insertion. The algebra is correct. If Gamma is the free real S-unit lattice modulo signs, Delta is the circular subgroup lattice, and G=Gamma/Delta, then multiplication by n identifies

`G[n] ≅ (Delta ∩ n Gamma)/n Delta`.

Surjectivity follows by writing an element of the intersection as n gamma; injectivity uses torsion-freeness of Gamma. The arithmetic multiplier-one kernel therefore has order n^r/|G[n]|, and comparison with the full kernel gives index |G[n]|. The odd parts of the class numbers in the imported table are one except for 11 at191 and3 at229; the value4 at163 contributes no odd n-torsion. This yields exactly the stated gcd indices.

The odd-radical step holds even for composite odd n: in a totally real subfield of an abelian cyclotomic extension, all conjugates of a real radical are real, whereas X^n−a has only one real root. It must already be in the base field. A root of an S-unit is an S-unit. Modding out signs causes no problem for odd n.

For the quadratic divisibilities, K+/Q is totally ramified at M and contains Q(sqrt(M)) for the three displayed M. Its intersection with the ordinary Hilbert class field of that quadratic field is therefore the quadratic field itself. Unramified base change, including the real places, supplies the asserted unramified abelian extension of K+ and the class-number divisibility. I also read and separately replayed root's PARI code; all four `bnfcertify` calls returned one. The detailed receipt is in computations.

The formalized totally-real zeta theorem and its external inputs are used at the explicitly stated standing inspected by the source reviewer. This event is not a new verification of that formal library or of Miller's original computational files.

## 4. Computation-to-proof links and separate checks

The free-Lie program uses exactly antisymmetry, the three-cycle relation, and the pentagon. It adds no small-characteristic cabling equation. An integral Lyndon basis is evaluated in the tensor algebra. The t4 calculation uses the integral split free-Lie description t4=t3 semidirect Lie(t14,t24,t34); the explicit generator derivations and the three inner-action substitutions are recorded in the code and computation report. The integral kernel of an integer matrix is a saturated lattice, so its reduction has dimension equal to its rational dimension. A modular nullity increase is therefore precisely a failure to lift to the p-adic integral kernel. This is the appropriate test for the assertion in Remark p.

For the final paragraph of B, the new integer Artin/Magnus calculation gives identical actions of the two displayed pentagon words through total degree four. The inference to gamma4 uses injectivity of the associated graded Artin action. This can be seen with the same split pure-braid/free-Lie description: after projecting away the fourth strand, the remaining free factor acts on the fourth free generator, and its part containing that generator exactly once is the bracket with the corresponding free-Lie word in the other generators. This is injective. Induction on the forgotten strand proves the required graded injectivity. Thus vanishing through degree four rules out nonzero degrees1–3 of the braid difference.

I separately read both A/B scripts completely and replayed them in isolated temporary directories. I found a precision issue in the elliptic nonvanishing verification: a nonzero residue in the coordinate algebra need not be nonzero at every point. The author corrected each denominator and contact nonvanishing check to the unit-ideal test `(curve, cubic, denominator)=(1)`. I read the correction and replayed the final program successfully. This was an implementation-verification repair; it did not refute the elliptic statement.

## 5. Outcomes and remaining finalization

Theorem E passes in the refined range q>1, with the full-quotient step made explicit. Theorem F and the exact D(v) application pass the targeted checks above. All newly implemented numerical suites have completed successfully. Historical programs and unnamed fixtures have not been recovered and are not represented as historical replays. The original Macbeath chapter remains unread, with its operative results checked through the named primary replacements while preserving credit.

All five final programs have now received separate full-code checks and isolated passing replays; see `../computations/CODE_CHECK_BY_MATH.md` and the five peer receipts. The final revised-source hash will be appended when the parent assembles the final text. No manuscript edit was made by this reviewer.

## References for this targeted audit

Chen, W. Y. (2024). Nonabelian level structures, Nielsen equivalence, and Markoff triples. *Annals of Mathematics, 199*(1), 301–443. https://doi.org/10.4007/annals.2024.199.1.5 . Actual author-posted published PDF inspected; exact passages above.

Dolgushev, V. A., & Guynee, J. J. (2024). *GT-shadows for the gentle version of the Grothendieck–Teichmüller group* (arXiv:2401.06870v2). https://arxiv.org/abs/2401.06870v2 . Exact original braid hexagons (3.3)–(3.4) inspected in the retrieved version.

Garion, S. (2013). *On Beauville structures for PSL2(q)* (arXiv:1003.2792v3). https://arxiv.org/abs/1003.2792v3 . The inspected institutional copy is this versioned manuscript; §2.3/Table3 and §3.3 are the operative locators.

Macbeath, A. M. (1969). Generators of the linear fractional groups. In W. J. LeVeque & E. G. Straus (Eds.), *Number theory* (Proceedings of Symposia in Pure Mathematics, Vol.12, pp.14–32). American Mathematical Society. https://doi.org/10.1090/pspum/012/0262379 . Attribution preserved; original full text not retrieved. The exact operative results were inspected through Chen and Garion as detailed above.

Nakamura, H., & Schneps, L. (2000). On a subgroup of the Grothendieck–Teichmüller group acting on the tower of profinite Teichmüller modular groups. *Inventiones Mathematicae, 141*, 503–560. Author version: https://webusers.imj-prg.fr/~leila.schneps/newGT.pdf . Theorem2.5 on author/PDF p.11 inspected.

Xia, J. (2021). *GT-shadows related to finite quotients of the full modular group* [Master's thesis, Temple University]. Temple ScholarShare. https://scholarshare.temple.edu/items/10c29757-bd72-4982-a31b-796ece44ef12 . Theorem4.2 and Conjecture4.5 inspected in the actual deposited PDF.

## Final assembled-source receipt

The exact candidate manuscript SHA-256 `e33efb03ca90b32ba90ec9068b2d1aa53e26404ee7fd0284b8fab9d44f3dd759` (66,980 bytes) was checked after assembly. The final E/F clauses, new D(v) and quadratic paragraph, complete numerical paragraph and provenance were read against the completed source/code receipts. The explicit K-plus definition and prime-field automorphism citation were checked in their actual inserted wording. **PASS**; no remaining gate in this reviewer's assigned source scope. The previous candidate `20af17c116db1353f0f3740fb3ae73b709d2d4cb26fbebbfcbfe446a6ba10a03` had also passed with those two explicitness suggestions. `FINAL_SOURCE_CHECK.json` records both events.

The final A/B program additionally exhausts the exact Lochak–Schneps conditions of BDHP v3, Corollary 1.8, p.7. I inspected that source passage, read the final added equations and reran the program; the survivor sets have sizes 6, 6, 18 and equal the already computed genuine sets in the three explicit targets. The refreshed peer receipt binds source `d7ab34a7462703c71d1335018acc562e16c80f24d66dc0451138659ba7f6abf7`.
