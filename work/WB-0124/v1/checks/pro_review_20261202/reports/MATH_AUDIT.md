# Targeted structural and arithmetic audit: E_IA_00_GT2

**Reviewer:** GPT-6 Astra Pro (OpenAI), separate instance `/root/p08_math`. The runtime does not expose a separate mode or effort setting. **Date:** 2 December 2026. **Method:** targeted, step-by-step proof checking after reading the submitted statements and proofs. No check below is described as an independent re-proof before exposure to the proof.

**Input:** `input/E_IA_00_GT2/ours/paper.tex`, SHA-256 `683e5ec1d2fede069c07345096ddbad17d702f1679c9d4838290f5c219fe6418`. The task attachment, `review/OPEN_DECISIONS.md`, ITEM, all four CHANGES rows, and the entire manuscript were read. No Pro original was located by the supplied records; no inspection or reconstruction of an original is claimed.

**Assigned scope:** Theorems A and B; Propositions `gen` and `free`; Lemma `K`; Corollaries `relations`, `abvar`, `shadows`, `tower`, `nilpotent`, `quotients`; the group definitions, group-structure consequences, arithmetic prerequisites, and relevant unnumbered arguments. The coordinating reviewer owns detailed checks of `leading`, `low`, `jet`, `depth`, Theorem C, and Soulé normalization. The computation reviewer owns numerical reproduction. The source reviewer checks all cited locators. Dependencies on those tasks are explicit below rather than silently presented as this reviewer's separate proof checks.

## 1. Verdict and proposed clarification

Every assigned mathematical conclusion survives the targeted check. No structural or arithmetic counterexample, missing substantive hypothesis, or failed implication was found. The proof of Theorem A does not use Theorem B or the classical Markshaitis theorem. Theorem B then identifies the arithmetic group using only its quadratic characters, the already established Theorem A, and the standard unramifiedness of the prime-to-residue-characteristic outer action.

Two small expository clarifications are proposed in `PROPOSED_CLARIFICATIONS.tex`, to be separately checked before any insertion:

1. Establish that GT2 is pro-2 in the defining paragraph, before the universal property of a free pro-2 group is used in Proposition `free`. The submitted source establishes the same fact later, at the start of the proof of A. This is a sequencing improvement, not a new theorem or a change to the result.
2. In Corollary `tower`, explicitly derive the maximal abelian subextension of Q(2) from A and B, with the multiplier identified with the cyclotomic character. This makes the exact intersection used in the fibre product visible.

No manuscript source has been edited by this reviewer. A stronger change to any statement is not proposed. In particular, the hypothesis on a target of Corollary `nilpotent` and the qualifier “comes from an element of the profinite GT group” in Corollary `shadows` must remain: the proofs use them.

## 2. Group definition and action

The convention for a group commutator is `[a,b]=aba^{-1}b^{-1}`. For a pair `(lambda,f)` the automorphism sends `x` to `x^lambda` and `y` to `f^{-1}y^lambda f`. Composition therefore has second coordinate `f Phi_(lambda,f)(g)`, exactly as stated: applying the two automorphisms to y gives conjugation by that product. No opposite-group convention is being introduced in the proof of A.

The automorphism assertion requires that F be finitely generated pro-2 and lambda be a 2-adic unit. The induced map on its Frattini quotient is invertible, so the endomorphism is surjective; a finitely generated profinite group is Hopfian, giving injectivity. The pairing with Aut(F) is injective. If two pairs have the same action, their multipliers agree from abelianization, and the discrepancy of their f-coordinates centralizes y. The centralizer of a free generator in a free pro-2 group is its procyclic subgroup, which intersects the closed commutator subgroup trivially.

The solution locus of the GT relations is closed and compact. Drinfeld's composition rule makes it a submonoid of Aut(F). A closed submonoid of a profinite group containing the identity is a subgroup: the inverse of an element lies in the closure of its nonnegative powers, as one sees in every finite quotient. Thus no invertibility condition on the set of pairs has been lost.

All units of Z2 reduce to 1 modulo 2, and conjugation is trivial on abelianization. Consequently GT2 lies in the kernel of `Aut(F) -> Aut(F/Phi(F))`. The standard Frattini automorphism theorem says that this kernel is pro-2 for a finitely generated pro-2 group F. It follows that GT2 and M are pro-2 before Proposition `free` is applied. This also supplies the same local fact for every odd prime in Corollary `nilpotent`.

For the injection into Out(F), an inner automorphism induces the identity on `F^ab=Z2^2`, forcing lambda=1. The conjugating element centralizes x, hence is `x^a`. The equation on y then forces `f=y^b x^{-a}` with the convention used in the manuscript. Since f has zero abelianization, a=b=0. Thus the kernel is trivial; no arithmetic faithfulness theorem is needed here.

The Galois action and its multiplier are imported from the cited GT construction. Complex conjugation maps to `c=(-1,1)` in the chosen tangential normalization, and the cyclotomic character onto `Z2^times` gives surjectivity of the multiplier. Existence of h with multiplier 5 modulo 8 is therefore available independently of B. For any such multiplier t, `v2(t-1)=2`, so t topologically generates `1+4Z2`; together with -1 it generates all of `Z2^times`.

## 3. Proposition `gen`: construction, integral bases, and exhaustion

This proof uses the exact characteristic-two theorem W, together with the leading-term, degree-three, and jet lemmas. The source reviewer has confirmed that Willwacher's Theorem 1.3 has the four defining equations and precisely the recursion used here. The detailed checks of the three local lemmas belong to the coordinating reviewer; the following checks every use of their conclusions.

1. The start `z3=[c,h]` lies in the multiplier kernel and, by `low`, starts in degree 3 with odd multiple of s3. Thus the claimed normalization modulo 2 holds.
2. Suppose the odd generators through z_n have been constructed, with n odd. Every Hall word of total weight n+1 uses only generators of weight at most n. Since n+1 is even, W has no generator of that weight. All such words are proper brackets. Empty Hall families in zero-dimensional weights cause no problem.
3. By `leading(ii)`, the corresponding group commutators have initial forms reducing to the Hall words. W makes these reductions a basis of the entire characteristic-two solution space in that weight. By `leading(iii)`, these integral initial forms are a basis of the saturated lattice L_(n+1), not merely a linearly independent sublattice of odd index.
4. The jet lemma places Delta(z_n) in filtration n+1 and makes its degree-(n+1) coefficient divisible by 2 in the ambient free Lie lattice. Saturation gives `L_(n+1) intersect 2 Lie_Z2 = 2 L_(n+1)`. Therefore every coordinate in the preceding basis is even. Choosing powers `w_i^(2k_i)` with the opposite coordinates cancels that entire homogeneous term exactly. There are finitely many Hall words of each fixed weight, so the product really is finite.
5. Each correcting w_i belongs to filtration n+1. Its `2k_i`-th power has degree-(n+1) coefficient `2k_i in(w_i)` and has no nonlinear power contribution before degree `2(n+1)`. That inequality is strict beyond n+2. Modulo 2, its whole contribution through degree n+2 is zero. The correction therefore preserves the degree-(n+2) residue supplied by the jet lemma, namely `{[S,T],s_n}=s_(n+2)`.
6. This constructs the next generator and gives the Hall basis in the next odd weight by the same reduction and saturation argument. Induction covers both parities. It also proves surjectivity of every associated graded quotient onto L_n, since the exhibited Hall commutators are actual group elements.
7. For a given element g in M, a finite product of powers of Hall commutators removes the coefficient at every next degree. The possible approximants in the compact group `U intersect M` form nonempty nested closed sets. Their intersection is nonempty, and the separated Magnus filtration makes an element in that intersection equal to g. Thus `M subset U`; no assertion about convergence of an arbitrarily reordered infinite product is required.
8. Finally the multiplier image of U is all of `Z2^times`, because it contains -1 and t. Together with `M subset U` this gives U=GT2.

The recursion retains the additional fact that every correction is a power of a proper commutator. This fact is essential both to the Frattini calculation in A and to the depth-one calculation in C. It is not lost in the integral cancellation step.

## 4. Proposition `free`: infinite rank and weighted Magnus expansion

The free pro-2 group on a sequence converging to the identity is the inverse limit of the finite-rank free pro-2 groups, with transition maps killing the final generators. This is the convergent-basis convention used throughout the manuscript. It is not the pro-2 completion of an abstract free group with an arbitrary discrete countable set of generators and unrestricted assignments.

The elements z_j converge to 1: the closed filtration subgroups F^nM are nested with intersection 1 in the compact group M, hence eventually lie in every open neighbourhood of 1. The universal property gives a continuous map P to M. The approximation argument in `gen` makes it surjective.

For a nontrivial w in P, some finite-rank projection is nontrivial. The finite-rank Magnus embedding detects that projection, so the weighted Magnus expansion of w-1 has a nonzero term of finite weight. All variable weights are positive and strictly increase with j. There are therefore only finitely many monomials in any given weight; a least-weight term R is an actual finite polynomial. The group-like identity makes R primitive for the usual primitive coproduct. Over Q2 it is a free Lie polynomial, and saturation of the integral free Lie lattice makes it a Lie polynomial over Z2. The use of characteristic zero here matters: no extra restricted-power primitives in characteristic 2 are being mistaken for ordinary Lie words.

Each substitution operator `Phi_(z_j)-1` raises degrees by at least j, with homogeneous leading part D_(P_j). Substituting these operators into the Magnus expression is continuous in every finite degree and modulo every power of 2. Its first possible component is exactly `R(D_(P_3),D_(P_5),...)`; higher weighted terms cannot contribute to that component. The Ihara bracket identity identifies this operator with D_A, where `A=R(P_3,P_5,...)`.

Write R in an integral Hall basis, and divide by the highest common power of 2 of its finitely many coefficients. Its reduction is nonzero. By the free-Lie assertion W, evaluation at the s_j is injective; consequently the corresponding divided A has nonzero reduction. Thus A is nonzero. Its homogeneous degree is at least 3. If `[T,A]=0`, the elementary centralizer calculation in the free associative algebra puts A in the one-variable algebra in T. A Lie polynomial of degree at least 2 in that algebra is zero. Hence D_A is nonzero and w acts nontrivially on F. This proves injectivity of P to M.

Neither the argument nor its topology uses A or B. It derives freeness from the actual leading forms and the characteristic-two free Lie theorem.

## 5. Lemma `K`: the explicit basis of the abstract kernel

Let `E=C2 *_pro2 Z2`, with generators s and tau. Let A be free pro-2 on tau and kappa, and let the involution interchange those generators. The universal properties give inverse continuous homomorphisms between E and `A semidirect C2`, taking kappa to `s tau s`. The first assertion of the lemma follows. Replacing the second free generator by `b0=kappa tau^{-1}` is a Nielsen change of basis. The commutator kernel K is therefore the kernel of the map from the free pro-2 group on tau,b0 to Z2, with tau sent to 1 and b0 to 0.

For the next step, let P' have the convergent free basis beta_0,beta_1,... . On its finite-rank quotient with final generator beta_N, the map

`beta_j -> beta_(j+1) beta_j` for j<N, and `beta_N -> beta_N`

induces an invertible unipotent matrix on the Frattini quotient. It is therefore an automorphism. These automorphisms commute with the transition maps, so they define an automorphism alpha of P'. The closure of the cyclic group generated by the finite-stage automorphism is pro-2: its image on the Frattini quotient has 2-power order, and the kernel of the automorphism action there is pro-2. Thus its integer powers extend continuously to Z2. The extensions are compatible, giving the asserted continuous Z2-action on P'. This justifies the topological assertion, not merely the formal triangular formula.

In `P' semidirect Z2`, the formula for alpha gives `[tau,beta_j]=beta_(j+1)` exactly in the paper's commutator convention. In the free pro-2 group on tau,b0, the words `b_(j+1)=[tau,b_j]` tend to 1, because their commutator lengths tend to infinity and every finite 2-group is nilpotent. Hence the assignment beta_j to b_j is continuous on the convergent basis. It is equivariant for the action of tau. The resulting homomorphisms between the semidirect product and the free pro-2 group are inverse on tau and every beta_j/b_j. This identifies K with P' and proves the full basis assertion.

## 6. Theorem A: the Frattini argument including its continuity step

The free product E maps onto GT2 by `gen`; the multiplier identifies its abelian target `C2 x Z2` with `Z2^times` through s to -1 and tau to t. Restriction gives a surjection K to M. There is no issue of an undetected abelian relation: -1 and t give a topological isomorphism of the stated abelian groups.

The first generator b0 maps exactly to z3. For every odd n, the recursion and

`Delta(z_n)=[h,z_n] z_n^(1-t^n)`

show that `z_(n+2)` equals `[h,z_n]` modulo Phi(M). Indeed 1-t^n is even, so the extra power is in the square subgroup; every correcting factor is in the closed commutator subgroup. Conjugation by h preserves Phi(M), since it is characteristic in the normal subgroup M. Induction therefore sends b_j to z_(3+2j) modulo Phi(M). For the convergent free bases, the Frattini quotients are products of copies of F2 with the indicated coordinate bases; this assignment is a continuous isomorphism.

The quotient map K to M has a continuous section because a free pro-2 group is projective in the category of pro-2 groups. Write its kernel as J, so `K=J semidirect M`. If J were nontrivial, it would have a nonzero continuous F2-character: a nontrivial finite 2-group quotient has a nontrivial quotient of order 2.

The orbit of this character under M is finite. To justify the point sometimes hidden in this argument, continuity of the conjugation action and compactness of J imply that a sufficiently small open neighbourhood of the identity in M fixes the character at every point of J. Equivalently its stabilizer is open. The orbit spans a finite-dimensional F2-space on which M has finite 2-group image. A nonzero module for a finite 2-group in characteristic 2 has a nonzero invariant vector. This vector is a nonzero M-invariant continuous character of J. In a split semidirect product it extends to K by assigning zero to the chosen copy of M. The resulting character cannot be pulled back from M, contradicting the isomorphism of Frattini quotients. Thus J=1.

The abelianization of E is its coproduct abelianization `C2 x Z2`. Under the established isomorphism it is exactly the multiplier. Combining this with `free` gives all assertions of A, including the convergent basis of the multiplier kernel.

The use of projectivity is not an assumption that infinite-rank free pro-2 groups are Hopfian. That generally unsuitable shortcut is absent from the manuscript. The character argument is sufficient and works for this countable rank.

## 7. Theorem B: every arithmetic hypothesis

At an odd residue prime p, the marked curve `(P1;0,1,infinity)` has a smooth model with disjoint marked sections over Z_p. The prime-to-p geometric fundamental group and its pro-2 quotient have unramified outer Galois action by the cited specialization theorem. This is an outer statement; the previously checked injection `GT2 -> Out(F)` is exactly what allows the paper to infer unramifiedness of the map into GT2. Together with the pro-2 property it factors the map through G=`Gal(Q(2)/Q)`.

The only quadratic extensions of Q unramified at all finite odd primes are those associated to the nontrivial squareclasses -1, 2, and -2. Indeed a squarefree representative cannot have an odd prime divisor. Thus `Hom_cont(G,F2)` has dimension 2, with basis given by the characters of Q(i) and Q(sqrt(2)). This classification includes possible ramification at infinity, as Q(2) is defined to do.

Complex conjugation c' moves i and fixes the positive real sqrt(2). An element h' with cyclotomic character 5 modulo 8 fixes i and sends `zeta8+zeta8^{-1}=sqrt(2)` to its negative. Such h' exists because `Q(mu_(2^infinity)) subset Q(2)` and cyclotomic restriction is surjective. Their two images form a basis of the Frattini quotient of G. The pro-2 Burnside basis theorem makes c',h' topological generators. Also c' has order exactly 2, since it moves i.

There is consequently a surjection E to G. Its composite with G to GT2 is the isomorphism of A for the image of h'. An injective composite makes the first map injective; its surjectivity then makes both maps isomorphisms. This establishes B without importing Markshaitis's classification. The following remark correctly credits that classification as a known theorem which this argument recovers.

## 8. Corollaries and accompanying consequences

### `relations` (Corollary 1.1)

By B every element of GT2 is the image of a Galois element, not merely a limit of such images. Any relation evaluated on its pair, or on the corresponding pro-2 mapping-class action, therefore transfers directly. No density argument or restriction to finite words is needed. The application to the named subgroups of the profinite GT group also uses their containing the Galois image, as asserted in the cited sources.

### `abvar` (Corollary 1.2)

All three hypotheses matter: k lies inside Q(2), A has good reduction outside 2, and the mod-2 torsion field has 2-power degree over k. Good reduction gives unramified 2-adic torsion action at primes not dividing 2. The principal congruence kernel in `GL_(2g)(Z2)` is pro-2, and the finite mod-2 image is a 2-group by hypothesis. Thus the full torsion extension L/k is pro-2 and unramified away from 2 and infinity.

Because Q(2)/Q is Galois, the finite Galois closure k' of k lies inside Q(2), and its Galois group over Q is a finite 2-group. After base change, k'L/k' remains pro-2 and unramified at all primes away from 2. Let T be the maximal such extension of k'. Its defining property is stable under every automorphism over Q, so T/Q is Galois. Its group is an extension of a pro-2 group by the finite 2-group `Gal(k'/Q)`, hence pro-2. It is unramified away from 2, so T lies in Q(2). Conversely Q(2)/k' is an admissible pro-2 extension, giving T=Q(2). Therefore L lies in Q(2)=M^2. The base-change step is implicit but valid in the submitted proof.

The prose about an odd prime must be understood with the standard heavenly-at-ell base `Q(mu_ell)`; the literal mod-2 hypothesis is not a proposed odd-prime hypothesis over Q. The source reviewer is checking the historical heavenly terminology and the exact prior cases. No odd-prime theorem is inferred here from the mod-2 congruence kernel alone.

### `shadows` (Corollary 1.3)

The target assumptions are N normal in B4, N contained in PB4, and `[PB4:N]` a power of 2. In the exact DLL definition, `N_PB3` is the intersection of the preimages of N under five homomorphisms, so `PB3/N_PB3` embeds into `(PB4/N)^5`. Similarly, `PB2/N_PB2` embeds into `(PB3/N_PB3)^4`. Both are finite 2-groups, and `N_ord=[PB2:N_PB2]` is a power of 2. These are DLL, Section 2.2, equations (2-4)–(2-5), printed p.2729, and Proposition 2.3, printed p.2730; the source reviewer supplied the exact locators, and this reviewer subsequently opened the corresponding source pages too.

The coordinate f in a genuine shadow factors through a finite 2-group quotient, hence through the pro-2 free group. The coordinate `(lambda-1)/2 modulo 2^a` depends on the 2-adic multiplier modulo `2^(a+1)`. The full 2-adic pair therefore determines both coordinates; the division by 2 loses no information at the stated input precision. By B the pair has a Galois preimage, which gives the same shadow. This proves precisely the qualified assertion about genuine shadows. It does not promote arbitrary charming shadows to genuine ones.

The image on a finite target is generated by the images of c and h, because those elements topologically generate GT2 and a dense subgroup of a finite group is the whole group. The subsequent comparisons with the companion paper and the dihedral result are citation questions, not additional general lifting assertions.

### `tower` (Corollary 1.4; substantive CHANGES c03)

The universal GT formulas on all the pro-2 pure genus-zero mapping class groups depend only on the pro-2 pair; the exact source scope is being checked separately. B gives an element of `Gal(Q(2)/Q)` with the desired pair.

By A the multiplier kernel is the closed commutator subgroup. By B the multiplier is cyclotomic restriction. Therefore the fixed field of the commutator subgroup in Q(2) is exactly `Q(mu_(2^infinity))`; this is the largest abelian subfield of Q(2). In particular `Q(2) intersect Q^ab = Q(mu_(2^infinity))`. The standard compositum description then identifies its Galois group with the fibre product of `Gal(Q(2)/Q)` and `Gal(Q^ab/Q)` over the 2-adic cyclotomic group. Kronecker–Weber identifies the second factor with `Zhat^times`.

The desired pair and the full multiplier of the original profinite GT element have the same 2-component, so they give an element of that fibre product. Restriction from G_Q to the compositum is surjective. Any lift has simultaneously the requested full cyclotomic character and the same action on every listed pro-2 tower. The lift is chosen once for all n. Thus the added full multiplier is justified, not merely the 2-adic multiplier.

### `nilpotent` (Corollary 1.5; substantive CHANGES c03)

Let R be the kernel of the pronilpotent action. The stated hypothesis is exactly `R subset ker(phi)`. For `J=ker(widehatGT -> GT2 x Zhat^times)`, its F2-action is trivial and its action on each odd-prime F_l is in the kernel of `Aut(F_l) -> Aut(F_l/Phi(F_l))`. The latter is pro-l because F_l has finite rank. Thus the compact image of J in the product of the odd-prime automorphism groups is a closed subgroup of a product of pro-l groups with l odd.

Every finite continuous quotient of such a subgroup has odd order. One can see this by putting the kernel of a finite quotient inside a basic open normal subgroup of the product: only finitely many odd-prime finite factors remain. The quotient is a quotient of a subgroup of their product. Because phi kills the action kernel, its restriction to J factors continuously through precisely this compact image. Its image is also pro-2, so all finite quotients are trivial and phi(J)=1.

Corollary `tower` gives, for every element of the profinite GT group, a Galois element with the same image modulo J. Hence the image of G_Q surjects onto the quotient by J and consequently onto the image under phi. The reverse inclusion is automatic. This proves equality of images for arbitrary pro-2 target groups, not only for F2-valued characters. Removing the factorization hypothesis would invalidate this argument and is not proposed.

### `quotients` (Corollary 1.6)

For a finite 2-group generated by a and b with a of order at most 2, the universal property of the free pro-2 product maps s to a and tau to b and gives a continuous surjection. Conversely every finite quotient of E has such a generating pair. The quotient of GT2 pulls back to a quotient of the profinite GT group. Its restriction to G_Q remains surjective by B. Both the involution condition and the surjectivity condition stated in the corollary are therefore exact.

### Other group-structure assertions

The index-two subgroup with multiplier 1 modulo 4 is the kernel of `E -> C2`, so Lemma K gives its free pro-2 basis h,chc. The cited torsion theorem for a free pro-2 product puts every finite-order nontrivial element into a conjugate of the C2 factor, since Z2 has no torsion. The cited centralizer theorem then gives centralizer `{1,c}`. The separate source audit verifies the exact Herfort–Ribes statements and applicability. A finite-order profinite GT element has finite-order image in GT2 and hence acts on the pro-2 tower either trivially or as a conjugate of c. By B that conjugate is represented by a Galois element.

Remark 1.7 correctly leaves the full profinite abelianization question open: A only identifies the pro-2 group GT2, and `nilpotent` only controls homomorphisms with the stated action-kernel hypothesis. The source reviewer handles the precise claims about the gentle group and its quadratic characters. The following Markshaitis remark is a correct historical attribution provided the cited source locator is supplied; this proof itself does not rely on it.

## 9. Change-row proposals and remaining coordination

| Change row | Structural verdict proposal | Reason |
|---|---|---|
| E_IA_00_GT2-c03 | accept | The stronger full-multiplier tower assertion and the pro-2 target form of the pronilpotent corollary both follow with all hypotheses as written; Sections 8 tower/nilpotent above check the complete arguments. |
| E_IA_00_GT2-c04 | assigned elsewhere | Soulé normalization and the introduction sentence are owned by the coordinating reviewer, with the source reviewer checking IKY/Sharifi. No independent clearance is claimed here. |
| E_IA_00_GT2-diff | provenance recorded | No original Pro source or automatic diff was supplied; the entire submitted source is the correct review object. |
| E_IA_00_GT2-fullreview | accept assigned scope, subject to separate local/source/computation coverage | A/B, gen/free/K and all assigned corollaries pass. Exact dependency coverage and any numerical/source corrections are supplied by the other reviewers. |

The two proposed clarifications received the coordinating reviewer's separate pre-insertion PASS, recorded in `root_checks/MATH_PROPOSALS_CHECK.json`. This reviewer separately checked the coordinator's complete augmentation/PBW and Soulé normalization repairs before insertion; the exact text, source pages, necessary B-to-b correction, and restricted odd-prime scope are certified in `ROOT_PROPOSAL_CHECK.md` and its receipt. The assembled corrected manuscript received a final scoped mathematical PASS in `FINAL_SOURCE_CHECK.md` and `.json`, bound to source SHA-256 `a12b43f424841b308c087b571752c62381cdce469b62368e9bf983f38e17e301`.

All computation code assigned to this reviewer was read in full and separately executed. The degree-seven series run passed 320 leading-term basis pairs, 27 integral word fixtures, and 1,176 jet tests. The full Lie replay through weight 12 passed and exactly matched the author's results after ignoring only timing fields; all 11 actual decompressed matrix payloads are identical. It recovers coefficients `1,2,-16,144`, the stated characteristic-two dimensions through 11, and indices `1,1,691`. The weight-12 full kernel has dimension 2, with rank 333 of 335 modulo 1,000,003, full exact equation checks on both witnesses, Smith invariants `[1,691]`, and gcd of all maximal minors 691. The code reviews and exact execution/comparison receipts are `CODE_CHECK_BY_MATH.md`, `SERIES_CHECK_RECEIPT.json`, and `LIE_CHECK_RECEIPT.json`. Historical programs were not recovered; these are newly specified reproductions, with no false historical-replay claim.

**All assigned structural/arithmetic proof, correction-check, source, and numerical-replay gates are closed.** Global bibliography coverage, final PDF construction/visual inspection, and package assembly belong to the coordinator and source reviewer. This audit does not claim another reviewer's work as a personal source inspection or a blind re-proof.
