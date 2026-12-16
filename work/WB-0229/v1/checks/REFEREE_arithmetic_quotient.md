# Referee report: arithmetic quotient manuscript, core checkpoint

## Current status at 12:05 UTC, 2 December 2026

This is an evolving report. The initial findings below are retained as a record of what was found, then resolved. R1 is resolved by the inserted, freshly checked normalized Fox proof. R2--R5 have been corrected and their changes reread. R6 is resolved by the complete integral cubic comparison on N. The later addenda record full readings of the radical-intersection proof, elliptic frames, cubic comparison, primary normalization, exact joint odd CM image, quadratic normalization, all three higher CM files, product/relative-cohomology arguments, Ewing comparison, and revised main statements. No unresolved mathematical defect remains in those presently reviewed sections. The initial finite conductor-163 text, through its metabelian theorem and simultaneous distribution, has now been read in full. Its subsequent class-two and third-layer additions are queued for exact-text review and are not certified by that earlier reading. The entire odd-survival section, including the author's repaired full-G Alexander definition, has been checked. The checker has subsequently authored harmonic_comparison.tex and radical_cm_compatibility.tex at the root author's request; those files require the separate nonauthor reading identified below.

The original Ihara gamma-factorization article remains unopened; the exact published input is read in Furusho's explicit statement and attribution. The original Anderson multiplication article also remains unopened, and the current arithmetic cubic-condition proof now avoids it by a direct CM/Kummer argument. These access disclosures remain in force.

## Scope and disclosure

This is a mathematical referee report on the current core manuscript authored by the root agent. I freshly read every line of its twelve TeX files, comprising 3,222 lines and 115 labels. The exact files, line counts, labels, and SHA-256 hashes at the checkpoint are recorded in `audits/arithmetic/CORE_REFEREE_MANIFEST.json`. The reviewed files are `paper.tex`, `introduction.tex`, `arithmetic_characters.tex`, `boundary_cubic.tex`, `quadratic_target.tex`, `odd_pair_lifts.tex`, `dyadic_pair_lifts.tex`, `companion.tex`, `restriction.tex`, `odd_target.tex`, `closing.tex`, and `references.tex`.

That initial checkpoint did not include the higher CM sections. Their subsequent exact-text readings are documented in the later addenda and the expanded manifest. Before drafting, their statements were supplied to the Ihara reader without the corresponding GT-cover source proofs. This report must not be used to certify future text that has not been read.

I previously audited the source arithmetic material, constructed finite normalizer checks, and contributed convention and comparison notes. This fresh reading is therefore an independent referee reading of the root's new text, but not a source-blind reconstruction. Recorded checks were not treated as proofs. I re-derived the group, cohomological, normalizer, and local-carry calculations and ran new computations from definitions. The published Furusho proof was opened, read through Theorem 3.1 and Lemmas 4.1–4.6, and the two relevant printed pages were inspected visually. That examination found errors which have been repaired below and in a separate complete derivation.

## Initial assessment before the recorded repairs

The structural affine quotient, invariant-character gluing, canonical abelian splitting, quadratic target computation, both families of normalizer lifts, the explicit quadratic section, and the complete odd-prime arithmetic targets have coherent proofs in the reviewed text. I found no counterexample to those statements. There is one material dependency problem in the current text: the normalized duplication identity is invoked through a printed Fox proof containing errors that survive the normalization. I have supplied a direct repaired proof for both coefficient rings actually used by the manuscript. That proof needs to be inserted or incorporated by a precise lemma before this core can be marked mathematically checked.

The proof of the additional equality between the cubic normalizer lift and the corrected frame lift is also now available on the whole group `N`. It is needed for identifying the old and new named section images in the proposed CM continuation. It is not needed to define or prove the existing uniform section using `nu_3`.

## Required repairs

### R1. Replace the appeal to the printed normalized duplication proof

Location: `boundary_cubic.tex`, equations and text surrounding `eq-aq-measure-duplication`; `companion.tex`, the duplication step used to identify the companion with the rational Kummer character; the literature description in `introduction.tex`.

The displayed Fox chain rule in Furusho, *Geometric and arithmetic subgroups of the Grothendieck–Teichmüller group*, Math. Res. Lett. 10 (2003), Lemma 4.3(8), printed p.106, contains a coefficient `2x` where the derivative of `x^2` is `1+x`. The same coefficient appears in Lemma 4.4(10). These differ already in the abelianized Fox module. In Lemma 4.5(14), printed p.107, the last derivative term is printed with a plus sign where differentiation of the inverse relation requires a minus sign. These discrepancies remain when the Kummer coordinate is zero. The separate Kummer-power sign discrepancy at Lemma 4.1 does disappear in that normalized case.

The exact replacement is saved in `audits/arithmetic/FURUSHO_NORMALIZED_PROOF_REPAIR.md`. It gives the actual index-two free-group maps, normalized dihedral and four-cycle identities, corrected derivatives, and a complete elimination. In abbreviated notation, for the rank-three word `F` and its abelianized derivatives `A,B,C`, the correct chain rule is

\[
 f_x(x,y)=(1-y)A(y,x^2,y)+(1+x)B(y,x^2,y).
\]

The normalized dihedral identity, with `Z=(WXY)^{-1}`, yields

\[
 A(W,X,Y)=X^{-1}W^{-1}A(Z,Y,X),
\]
\[
 B(W,X,Y)=X^{-1}A(Z,Y,X)-C(Z,Y,X),
\]
\[
 C(W,X,Y)=Z A(Z,Y,X)-B(Z,Y,X).
\]

The four-cycle derivative and the already established boundary reflection then give, at
`P=(1,x,x^{-2})` and `Q=(x,1,x)`,

\[
 A_P=A_Q,\qquad B_P=2A_Q.
\]

Consequently

\[
 f_x(x,x^{-2})=2A_Q,\qquad f_x(-1,x)=(1-x)A_Q,
\]

and the beta cocycle and unitarity give the required identity

\[
 B_g(x,x)=B_g(-1,x)\qquad(g\in N).
\]

The cancellation arguments are justified in `Z_2[[x-1]]`, a domain, and at a nontrivial odd root of unity in the appropriate unramified dyadic coefficient ring, where `x-1` and `x+1` are units. The argument does not assert unjustified cancellation in a full completed group algebra with arbitrary finite-order factors. These are precisely the two specializations needed for the boundary measure and the companion theorem.

The paper should cite Furusho as the source of the geometric identity and earlier argument, explicitly supply the corrected normalized calculation, and avoid saying the printed proof was verified as written. The original source was opened at the author's public PDF URL; exact page images are outside the deliverable.

### R2. Define the completed coefficient algebra and its specialization maps

Locations: `boundary_cubic.tex` and `companion.tex`.

The text uses both the full completed metabelian coefficient algebra and its dyadic formal specialization. Those are related by actual quotient maps and should be named. For each coefficient prime `l`, start with the completed group algebra `Z_l[[Zhat^2]]`. At coefficient two, projection of the two profinite exponent groups to `Z_2` induces the dyadic formal quotient `Z_2[[Z_2^2]]`, identified with `Z_2[[X-1,Y-1]]`. The degree-`p` cyclic homology specialization instead factors through the finite exponent quotient `Zhat^2 -> (Z/p)^2` and a deck-character idempotent after extending coefficients. Evaluation at an odd root of unity uses this latter finite-order quotient; it is not substitution of a non-topologically-nilpotent number into an arbitrary formal power series in `X-1,Y-1`.

The existing arguments admit these maps, and the repaired duplication proof explicitly proves the identity in both target rings. The maps should be stated once to make the Fourier calculation and the integral-measure calculation reviewable without an implicit identification of different completions.

### R3. Correct the undefined quadratic-symbol notation

Locations: `quadratic_target.tex` and `odd_pair_lifts.tex`, formulas using `ell_p(d)` or its prime-subscript variant.

The stated common notation is `L_p(d)`, the additive residue-symbol character. Use that notation throughout, or explicitly define the alternative. The formulas themselves have the required Hilbert-symbol coefficients after this typographical correction.

### R4. Remove statements made obsolete by the later companion theorem

The last discussion in `dyadic_pair_lifts.tex` still describes the full-`N` companion comparison as undetermined, although `companion.tex` proves it. The final discussion of `quadratic_target.tex` likewise describes extension to the invariant source as a separate problem without pointing to the sections which solve it. Update these transitions to state the actual later result. This matters when the section is referred to in the CM continuation.

### R5. Make the arithmetic specialization of the generic normalizer theorem explicit

The generic normalizer-extension argument in `odd_pair_lifts.tex` is valid for the specified group `G_0`. Its arithmetic restriction statement uses an inclusion of the relevant absolute Galois group. Either include that inclusion among the data for the arithmetic clause or state that clause for the application `G_0=G`. This is a scope clarification, not a change to the normalizer calculation.

### R6. Incorporate the exact cubic comparison before identifying the CM section

The proof in `audits/arithmetic/CUBIC_NORMALIZED_COMPARISON.md` establishes

\[
 \nu_3=\tau+\psi_3\quad\hbox{on all of }N.
\]

It uses an integral action comparison from H17 Proposition 18, the normalized full-GT frame identity `D_g=I`, and H17 Lemma 15. The exact comparison sends the degree-three homology scalar `z=B_g(omega,omega)` to `T_g=epsilon_g z` or `epsilon_g bar z` in transported integral bases. Both normalizer characters take value one on `-1`, while `beta_1` vanishes on the level-four norm-one group and `alpha_1` restricts to its logarithmic parity `tau`. Thus the sum is independent of the displayed sign and conjugation, and the normalized companion theorem gives the claimed equality. This is a comparison on `N` itself; equality only on the arithmetic subgroup would not have justified the claimed identification of section images.

The introduction's list of exact H17 inputs must be expanded to include the specific proposition and lemma once this proof is inserted. No unnormalized duplication identity on `M` is required.

## Detailed proof assessment by section

### Affine arithmetic quotient and abelian splitting

Reviewed labels: `prop-aq-arithmetic-affine`, `prop-aq-arithmetic-commutators`, `lem-aq-character-gluing`, `thm-aq-abelian-splitting`, `prop-aq-transgression-comparison`, `thm-aq-arithmetic-target-dimension`, and the related main structural theorem.

The closed Kummer image over `Q^ab` is proved to be `2 Zhat`: containment in `d Zhat` is equivalent to membership of the coherent `d`-th root in the base field; Eisenstein irreducibility and the nonreal conjugate exclude all `d>2`. The passage from the finite divisibility tests to equality of the closed subgroup uses the actual classification of closed ideals of `Zhat` and is valid. The coherent positive-root normalization agrees with the Nakamura–Schneps convention after the explicit inversion map recorded in the manuscript.

The affine commutator calculation gives the even translation group and its next commutator subgroup exactly. The image of complex conjugation has multiplier `-1` and zero positive-root translation, so conjugation is inversion on the translation subgroup. The pro-odd quotient and class-two pro-two assertions follow with the claimed exponents. These are calculations in the displayed semidirect product, not an informal transfer from an abstract model.

The gluing lemma uses a well-defined map from the compact product `N x H` onto `G`; its descent is continuous because the source is compact and the target Hausdorff. The resulting section and quotient maps in the abelian splitting are explicit. The character-separation argument uses continuous finite characters of compact abelian groups; it is valid for the possibly infinite quotient. The central pushout used to compare transgressions is a closed graph quotient and preserves continuity. Its arithmetic splitting and the claimed injectivity are checked by the actual maps in the diagram.

Minor correction: the opening display in `arithmetic_characters.tex` contains the tautology `N=N`; replace it by the intended definition or delete it.

### Cyclic covers, rational Kummer coordinates, and dimensions

Reviewed labels: `lem-aq-ihara-cocycle`, `lem-aq-cyclic-cover-symmetry`, `thm-aq-all-kummer-parity`, `thm-aq-quadratic-dimension`.

The cocycle identity is transported by the generator inversion map, not by an unsupported change of sign. The Schreier coefficient under inversion changes sign exactly. The class-two cyclic-cover proof of symmetry gives the required coefficient identity; the parity argument uses the order-two class represented by the commutator and works for every cover degree. On `M`, the rational Kummer coordinates are even, giving the half-coordinate characters. The arithmetic quartic-root characters are independent, and their countable family together with the countable upper bound proves the stated dimension. The finite-source argument for the upper bound is compatible with continuity.

### Boundary measure and cubic character

Reviewed labels: `lem-aq-integral-boundary-measure`, `lem-aq-uniform-odd-coordinate-bound`, `prop-aq-cubic-magnus-eight`, `eq-aq-cubic-scalar-conjugation`, `lem-aq-rho2-cubic-modfour`, `prop-aq-cubic-arithmetic-witness`.

After R1, the measure proof is complete. The topology used for the moments is cofinal in the integral measure topology; reflection gives an even measure, and the doubling relation gives the stated parity restrictions. The polynomial factorization in the uniform divisibility argument is an integral identity with the required coefficients. The coefficient-eight cubic collection was re-derived in a free noncommutative truncated algebra; the essential degree-five correction is present. The conjugation law has the stated scalar weight. In the positive-root NS coordinates the boundary congruence is `rho_2 congruent +2 m_3 mod 4`; the sign is opposite to the transported Ihara coordinate, as the exact inversion morphism requires. The arithmetic commutator witness gives the claimed factor `24 m_3(sigma)` and does not assume an abstract leading coefficient is arithmetically realized.

### Complete quadratic arithmetic target

Reviewed labels: `thm-aq-fr-Y2-complete` and every displayed basis, extension, edge, and transgression equation in `quadratic_target.tex`.

The Lyndon–Hochschild–Serre calculation starts from the actual affine extension with transgression `d_2(z)=a b`. The kernel of multiplication by `ab` in degree one is exactly the line spanned by `a`, and the supplied character has the required nonzero edge value. The diagonal classes map to the quaternion Brauer classes with precisely the listed supports, so the kernel has the claimed corrected cup-product basis. The local Hilbert formulas supply the displayed correction coefficients. The transgressions of the half-Kummer characters are checked using a carry function on the finite cyclic quotient. The construction of the dihedral example at the indicated primes is consistent with the classical embedding problem. I found no lost edge term or unsupported inflation/restriction step.

### Odd-coefficient cyclic-cover normalizers for quadratic cross cups

Reviewed labels: `thm-aq-all-odd-cross-cup-lifts` and equations (cover-1) through (cover-17) under their actual `eq-aq-all-odd-cross-cup-*` labels.

The rank and integral symplectic structure come from the compact cyclic-cover homology. The multiplier is the cyclotomic one; the deck action has the stated order. Both even and odd Frobenius-order cases have the correct norm-one tori. The lift powers and commutators determine every coefficient of the central extension; in particular `J^m=-I` is retained. The character of this central element supplies the required cyclic correction. The pullback-to-GT map is exact, with no omitted affine translation term. The Hilbert-symbol comparison therefore identifies the transgression with the advertised corrected cup. Finite tests using fields and groups built directly from the definitions reproduce all required coefficients, and deliberate omission of the deck-power correction fails those tests.

### Coefficient-two normalizers

Reviewed labels: `thm-aq-coefficient-two-cross-cups`, `lem-aq-two-norm-one-coinvariants`, `cor-aq-all-arithmetic-quadratic-targets-lift`, and all intermediate `eq-aq-coefficient-two-cross-*` and Hilbert norm-squareclass formulas.

The map from local square classes to norm-one coinvariants is an isomorphism: the proof uses the norm equation and Hilbert 90 with the appropriate unramified quadratic extension. The logarithm is applied only on the level-four subgroup; the `-1` torsion and norm-minus-one choices are treated separately. The resulting two characters have the stated values on principal units, on `-1`, and on squares. Both normalizer extension classes include every required term: the first contains its cyclic `epsilon_p` contribution; the second contains the coefficient `p(p-1)/2`. The five degree-two coefficients are determined by actual lift commutators and powers. Exact enumeration modulo eight in three cover degrees confirms the finite assertions and detects omission controls.

The closing discussion needs R4. The proof of the lifts themselves does not depend on resolving the companion equality beforehand.

### Companion equality and the explicit section

Reviewed labels: `thm-aq-companion-kummer-equality`, `lem-aq-companion-first-layer`, `lem-aq-cyclic-kummer-fourier`, `thm-aq-quadratic-section`, `prop-aq-reversed-cover-character`.

The Fourier coefficient `c_0` equals the positive NS Schreier coefficient, with the displayed sign. Reflection and the degree-`p` distribution relation give the cyclic coefficient sums. The first-layer torus calculation identifies the companion parity with the same half-coordinate. The only substantive external dependency in this part needing repair is the normalized duplication identity covered by R1, and its coefficient-ring interpretation is R2. With those supplied, this is an identity of characters on all of `N`.

The section is defined on a proven basis of the entire arithmetic target, not a selected family. Its transgression agrees with that basis term by term, giving the asserted right inverse and the equality of inflation kernels. The kernel consists exactly of relative characters by the established gluing theorem. Reversing covers gives a relative difference character, but the manuscript correctly makes no unsupported nonvanishing assertion about that difference.

### Complete odd-prime targets

Reviewed labels: `thm-aq-odd-full-galois-target`, all affine and cyclic extensions, unit cohomology equations, Brauer eigenspace and localization equations, and `eq-aq-odd-target-local-cyclic-cup`.

The pro-odd affine cohomology reduction and the continuous unit-group cohomology have the claimed dimensions. The Brauer-group eigenspace carries the stated inverse cyclotomic twist; changing that twist would alter the localization statement. Local invariants at primes with the indicated congruence give the entire direct sum, with no hidden global relation because the nontrivial eigenspace kills the invariant-sum term. The cyclic carry cocycle and its local cup coefficient were independently checked in four finite tame semidirect groups. The exact identity is `delta - a gamma cup eta = d(a gamma eta - carry)`. The opposite sign fails thousands of pairs in each applicable example, so the computation genuinely tests the sign. The correction at a second place is then valid by reciprocity. The infinitude argument for the required congruence primes is the explicit elementary construction in the text, not an uncited appeal to a stronger density theorem.

## New computations and their scope

`audits/arithmetic/check_core_referee.py` imports no source proof code. Its output is saved in `audits/arithmetic/core_referee_output.json`.

The local-carry checks cover `(p,v,ell)=(3,1,7),(3,2,19),(5,1,11),(3,2,37)`, with respectively 729, 6,561, 15,625, and 6,561 ordered pairs. Every pair satisfies the corrected cochain identity. The wrong-sign controls fail on 324, 2,916, 10,000, and 2,916 pairs respectively.

The cubic comparison check enumerates all 48 units and the 12 norm-one units of `(Z/8)[omega]/(omega^2+omega+1)`. It computes the two intrinsic normalizer parities and the level-four correction from definitions. The four principal torus classes give `(alpha,beta,tau)=(0,0,0),(0,1,1),(1,0,1),(1,1,0)`, verifying `alpha+beta=tau`. Omitting the companion parity fails. This computation is a finite falsification attempt, not a replacement for the integral comparison proof.

Earlier fresh arithmetic audit programs separately cover odd normalizers, dyadic normalizers, free noncommutative cubic collection, the exact generator-inversion sign map, and the CM cases 29, 113, and 163. Their exact ranges and outputs remain in the audit directory. No finite range is claimed to prove an infinite statement.

## Literature audit and remaining exact-source work

Furusho's author PDF has been publicly opened, the normalized theorem and Lemmas 4.1–4.6 have been read through, and the printed formulas on pp.106–107 were visually checked. The repaired proof described above is required. Nakamura–Schneps's author PDF has been publicly opened; its generator-inversion relation immediately after (2.1), its positive-root Kummer convention, and the relevant modular relation proof were freshly checked. The convention audit supplies the actual map between the two actions.

The root supplied hash-recorded primary copies of Hochschild–Serre, Milne's class field theory notes, Lochak–Schneps, and Enriquez. Exact independent locator checking of every secondary body citation is being completed in a supplementary pass; this working snapshot does not claim that merely seeing a bibliography entry checks its theorem or proof. The group-cohomology arguments in the paper have been directly derived and read above. The appendix to this report will record the completed locator audit rather than silently promote citations from inherited status.

The current bibliography for Milne is too narrowly described if it lists only a single proposition while the body uses local reciprocity, Brauer invariants, continuous cohomology, and global reciprocity at several distinct locators. A general edition citation together with the accurate body locators is preferable.

The final methods paragraph says the current programs and proof records are available at the repository URLs. That public availability has not been verified by this reader. The supplied checkpoint can contain the files, but the paper should not claim they are publicly posted until that external state is verified.

## Higher CM integration boundary

The higher CM statement-only packet and independent reconstruction are separate from this core report. Two interfaces matter for the upcoming integration:

1. The equality `nu_3=tau+psi_3` above identifies the two previously named sections by an exact integral comparison on `N`.
2. In the transported signed Legendre bases, the earlier corrected-frame theorem gives `W_sigma=rho_4(sigma)` and `T_sigma=kappa(sigma)rho_3(sigma)` on `H^cyc`, where `kappa(sigma)=sigma(3^(1/4))/3^(1/4)`. On `D cap H`, the rational Kummer coordinates vanish, hence `kappa=1` exactly. Thus vanishing complete elliptic Tate actions imply vanishing corrected frames. The precise path map is `q(c_sigma)^(-1) D_sigma=M_p(sigma)`. There is no unrecorded finite deck factor in this interface.

The mixed-inertia kernel word permits arbitrary `b in G_{F_p}`. The square-class evaluation formula uses `b in G_{F_p(i)}`. The full local `Q_p P_p` axis must retain the former domain: restricting every local witness to the latter loses first-layer classes already at `p=5`. For the Frobenius witnesses at 59 and 227, multiplication by a suitable dyadic inertia element repairs the `i`-fixing condition without changing the residual class modulo `Q_p P_p`; squaring the Frobenius would erase the class and is not an admissible replacement. These scope statements should appear where their maps are first used.

## Recommended editorial repairs

Keep the theorem on the actual arithmetic image and the theorem on the relative character kernel next to their exact quotient maps. Avoid adding unnormalized `M` statements from the older draft unless their convention transfer is separately supplied. The normalized `N` statements now suffice for the entire core and for the cubic section comparison.

Replace the tautological opening notation, reconcile the transition paragraphs with later results, and update the advertised list of external H17 inputs as proofs are integrated. The finite computation paragraph should name its bounded ranges and link to files actually delivered or published. These changes improve verifiability without weakening any proved statement.

This remains a working referee record. The normalized Fox repair is proved and ready for insertion; the exact-source locator appendix and a reread of the eventual CM integration remain separate tasks.

## Addendum: inserted duplication proof and subsequent repairs

After the original core checkpoint, I freshly read the new `duplication.tex` in full. Its proof uses a second elimination, independently derived by the foundations reader, obtained by differentiating the four-cycle with respect to the middle Schreier generator. I checked this calculation directly; it proves the same normalized identity without the auxiliary substitution `f_x(t^{-1},t)=0` used in my first repair.

The noncommutative order matters. In the four-cycle the actual word is `Z=Y^{-1}X^{-1}W^{-1}`; its Fox derivative with respect to `X` is `-Y^{-1}X^{-1}`, which evaluates to `-t` at `P=(1,t,t^{-2})`. The first argument in the dihedral identity is instead `X^{-1}W^{-1}Y^{-1}`. Those words have the same abelian image, but their Fox derivatives must be computed before abelianization. With the displayed orders, the new proof's derivative is correct:

\[
b_P+c_Q+a_S-t(a_Q+b_R+c_S)=0.
\]

The fundamental and dihedral identities give
`c_Q=-a_Q`, `a_R=t a_Q`, `b_R=(1+t^{-1})a_Q`, `a_S=t a_P`, `c_S=a_P-b_P`. Substitution gives `(1+t)(b_P-2a_Q)=0`, with the same justified cancellation domains as before.

I also checked the three four-cycle substitutions in the free group, before abelianization. Writing `A_0=f(x,y)`, `B_0=f(y^{-1}x^{-1},y)`, one has

\[
B_0=F(Y^{-1}X^{-1}WXY,Z,Y),
\]

and the dihedral identity gives exactly `B_0^{-1}=F(X,Y,Z)`, `xA_0^{-1}x^{-1}=F(Z,W,X)`, and `xyB_0(xy)^{-1}=F(Y,Z,W)`. The two successive index-two subgroup constructions prove the rank-three injection. The braid subgroup used to reach the quotient has the Reidemeister–Schreier presentation `J=<u,v^2 | (uv^2)^2=(v^2u)^2>`; quotienting by this common central element is the same free product `Zhat*C_2` used in the proof. Thus the quotient relation is being pulled back along an actual isomorphism, not inferred from a map with an unchecked kernel.

Enriquez's primary TeX source, §8 from `sec:ih` through its proof and following remarks, has now been read directly. The distribution map sends the Schreier generator `x^N` to `x`, the zero-index conjugate of `y` to `y`, and the other conjugates to one. Its equation (50), label `distf`, gives precisely the substitution in the manuscript when the Kummer exponent vanishes. Enriquez writes the action `(x,y)->(f x^lambda f^{-1},y^lambda)`, which is the inner conjugate by `f` of the manuscript's action. The parameter word `f` is identical, so this citation introduces no unrecorded generator inversion.

R1 is therefore resolved by the newly inserted proof, subject only to retaining its exact word order and coefficient-domain explanations. The author has also corrected the undefined residue-symbol notation in R3. The snapshot manifest for the original twelve files remains unchanged, so the new file and these edits are explicitly additional scope.

## Addendum: direct radical intersection and saturation proof

I freshly read every line of the newly written `radical_normalization.tex`. Its direct free-product argument is valid and removes the need to import the old weight-by-weight or Frattini-generator development into this manuscript.

The joint rational Kummer image is proved by the annihilator of the compact image, with finite characters represented by actual positive radicals. The condition that a positive radical generate a real Galois field forces its square to be rational, yielding precisely the even translation product. Matching the multiplier and translations gives the exact quotient `G/D=Gal(L_rad/Q)`.

For `E=C_2*_{pro-2} Z_2`, choose `c,h` with affine images `(-1,0),(5,1)` and put `b=[c,h]`. The index-two free subgroup has basis `h,d=chc`; replacing `d` by `bh` gives basis `h,b`. The kernel of its exponent map to `Z_2` is `E'`, and its abelianization is the free completed module `Lambda b`, where `Lambda=Z_2[[gamma-1]]`. The map of the free group to `Lambda semidirect Z_2` taking `h` to the group-ring variable and `b` to one provides the required left inverse, so there is no unproved assertion of integral module saturation. Conjugation by `c` acts by minus one: `cbc=b^{-1}`, and `chc=bh` acts as `h` on this abelianized kernel.

For the intersection field, the kernel over the dyadic cyclotomic field is abelian and the multiplier acts scalarly. Hence its module map kills `(gamma-5)Lambda b`. The quotient is `Z_2 b`, and the affine map sends `b` to `-2`, an injective map onto `2Z_2`. It follows that its kernel is exactly `E''` together with the inverse image of that closed ideal, proving `L_rad cap Q(2)=L_2`. The opposite inclusion uses the actual dyadic radical and cyclotomic fields, all unramified outside two and infinity. This argument proves an equality of fields through their restriction maps.

The resulting arithmetic image on the compositum is the fiber product `E x_{D_2} A_rad`. The full-GT image lies in the same fiber product by the exact index-two Schreier quotient, and the arithmetic image fills it. Thus `G=R_D H`, and the displayed direct-product description of `N/R_D` is correct. The normal-factor replacement lemma has the exact kernel and gives a topological isomorphism of relative quotients.

For the character kernel, the affine extension for `D_2` has `d_2(z)=ab`. Its degree-two spectral sequence has exactly `b^2` and the surviving edge class with base coordinate `a`; the alternative edge class maps to `ab^2`. Hence `dim H^2(D_2,F_2)=2`. A central extension of the free product `E` is determined by its restriction to the order-two factor, because the free procyclic factor lifts; conversely inflation from the factor realizes the nonzero class. Thus `H^2(E,F_2)=F_2 b^2`, and the kernel has dimension one. The five-term sequence identifies that kernel with `H^1(E_0,F_2)^E`.

The explicit cubic witness is correct: `b_0` has affine translation `-2`, so its cubic coefficient is odd by the positive-root boundary congruence. The element `e=h b_0 h^{-1} b_0^{-5}` has zero affine translation and cubic coefficient `(125-5)m_3(b_0)=120m_3(b_0)`. Dividing by eight gives odd parity. This proves that the one-dimensional space is the stated `eta_3`, without transferring nonvanishing from an abstract leading lattice to arithmetic elements. The remaining even translation factors give exactly the half-Kummer characters; odd-prime invariant characters of that quotient vanish by complex conjugation. All assertions of the new section pass this reading.

The auxiliary Frattini route in earlier notes remains mathematically consistent, but is no longer a dependency of this manuscript's direct intersection proof.

## Addendum: full elliptic frames

I freshly read all 722 lines of the first `elliptic_frames.tex` insertion and re-derived its decisive integral and arithmetic comparisons. The accidental replacement of mathematical colons by a label prefix was reported immediately and corrected by the author; that was a transcription defect, not part of the mathematical formulas being approved here.

The normalized intertwiner is exactly `D_g=(lambda_g,8 rho_2(g);0,1)` in the positive-root NS coordinates. Duality first makes `q(f_g)` symmetric. The braid covariance determines its entries up to an independent local sign at each coefficient prime, and evaluation of relation (IV) with `J=diag(1,2)` gives the shear `8 rho_2` with its sign. The calculation works in the finite adeles and then lies in the integral lattice; no cancellation of two in a finite residue ring is used.

The pure frame cocycles give the homomorphisms `T=q(A)^{-1}D` and `W=q(beta)^{-1}D` in the stated order. Squaring or cubing their braid lifts eliminates the central ambiguity because multiplication by two or three is injective on the profinite central copy of `Zhat`. The level-four calculation uses the actual four-group image of the pure free group. The cubic kernel-normality formula is an explicit conjugation by `Q_g^{-1}D_g`, obtained from the unique pure frame, so it proves normality on all of `G`.

For the CM images, the rational small torsion fixes exact complements to the geometric units: the `pi_4^3` kernel for `E_4` and the `2 pi_3` kernel for `E_3`. CM reciprocity modulo geometric automorphisms then gives the full indicated unit congruence groups. Passing to the cyclotomic Galois subgroup uses the actual derived subgroup and the map `u -> u/bar u`. The local Hilbert-90 calculations preserve the required congruences, including the ramified coefficient primes. The explicit four-division formula gives `k(E_3[4])=k(3^(1/4))`, and the sign multiplication `M_3 -> N_3(4)` has the stated inverse using the residue at three. The two representations therefore have the same kernel.

The intersection proof is exact: two distinct abelian index-two subgroups force the derived group of the common quotient to have order at most two; the splitting field of `X^4-3` supplies the nontrivial common extension. The harmonic three-division polynomial then identifies the same quadratic quotient in the displayed `S`-coordinate. Hence the joint cyclotomic image is exactly the stated parity fiber product.

The signed Legendre comparison uses the primitive Tate filtration at the tangential base point. Both graded characters are trivial on `H^cyc`, so the tangential matrix and `D_sigma` are upper unipotent intertwiners of the same two monodromies. Their quotient is the identity even at coefficient two. The path identity `q(c_sigma)^{-1}D_sigma=M_p(sigma)` has the correct order. The harmonic fiber is the twist by `1/2`; the equianharmonic fiber is the twist by `1/sqrt(-3)`. The quotient of its twisting square root by `(3/4)^(1/4)` has square `-2i/3` and lies in `Q^ab`, giving exactly `T=kappa varrho_3`, `W=varrho_4`. No unaccounted sign or finite deck factor remains.

The extension from the normalized subgroup to all of `M` uses the proven decomposition `M=N H^cyc`, equality of the two frame parities on `N` from H17 Theorem 3, and the just-computed arithmetic image. This proves equality of full and arithmetic images without an unnormalized beta identity.

One final map should be made explicit in the text: `C_CM` need not be contained in `N`, so the earlier replacement lemma stated with `L subset N` is not literally its reference. Put `Q=G/overline([G,G]H)`. The decomposition `G=NH` identifies `B` with `Q`, and `G=C_CM H` identifies `B(C_CM)` with the same `Q`, by inclusion followed by the quotient map. This supplies the claimed canonical relative-quotient isomorphism. The equation for the ratio image should also use `varrho_j`, not the already reserved Kummer symbol `rho_j`.

The H17 Proposition 18 proof has now been freshly read in full, including its torus-three-torsion construction, double-cover comparison, explicit quartic-to-cubic map, and final centralizer argument. I found no missing scope restriction preventing its integral, element-by-element use in the cubic comparison. The proof invokes its named mapping-class and profinite rigidity inputs; those are not silently re-proved by this reading.

The exact-source locator pass is recorded in `audits/arithmetic/LITERATURE_ACCESS.md`. In particular Herfort–Ribes Theorem B′ has been publicly opened in the full primary article reproduction at §4 p.159, and Hain–Matsumoto §8.5 p.151 has been opened in the publisher PDF with its explicit based `Aut` action.

## Addendum: cubic comparison and the exact change of section

I freshly read every line of `cubic_comparison.tex`, including the pointwise geometric comparison and all integral specializations. The logarithm is an isomorphism from the norm-one group in `1+4 Z_2[omega]` to `4(1+2 omega) Z_2`. Its trace calculation is exact: `Tr(a+b omega)=2a-b`. Reducing the exponential modulo eight makes its parity scalar, so the integral similarity law proves the invariance of `tau` and normality of the full coefficient-two kernel. An odd logarithmic coordinate generates the entire one-dimensional compact group.

The triangle-lattice map is explicit. With `zeta=1+omega`, the affine images of `u,v` are `(0,zeta),(1,zeta)`, those of `x,y` are `(0,omega),(2+omega,omega)`, and the image of their commutator is translation `-3`. The metabelian commutator module therefore acts through the scalar `B_g(omega,omega)` on this integral lattice. Cancelling multiplication by three is legitimate over the full profinite integer lattice, including at the coefficient prime three; it is not cancellation in a residue field.

On the other side, the action on the free rank-two kernel has homology matrix commuting with both elementary matrices. It is scalar. The displayed element `P_g` lies in that kernel because its two images after forgetting commute, and it commutes with the first braid generator. Hence the scalar fixes the primitive class of `ca^{-1}` and is the identity. The corrected action is exactly `T_g`. The pointwise discrete isomorphism supplied by H17 Proposition 18 may depend on `g`, as the text now explicitly says. Its lattice map transports the order-six rotation to its indicated generator or inverse. The residual inner action is a rotation; level four determines it as the sign `(-1)^{a_2(g)}`.

The sign bit is then identified by the actual homology characters, not just by arithmetic restriction. On the dyadic norm-one torus, `beta_1` detects the modulo-four sign and `alpha_1+beta_1` kills both the sign and inversion. The full-`N` companion theorem gives `beta_1(z_g)=psi_3(g)`. On the level-four subgroup `alpha_1=tau`. Thus the equation of functions `nu_3=tau+psi_3` follows on all of `N`, and the scalar comparison on `D` has sign one. This closes R6 and identifies the two previously named section images by an explicit linear change of basis.

## Addendum: primary normalization and arithmetic cubic conditions

I freshly read all of `primary_normalization.tex`, including the replacement CM/Kummer proof of arithmetic cubic vanishing. The coprime extension lemma has the exact required hypotheses and maps. For a finite central extension, summing its normalized two-cocycle over the prime-to-`r` quotient gives the stated averaging coboundary. The complement is unique because the quotient has no nonzero homomorphism to a finite abelian `r`-group. The inverse-limit construction is through a cofinal set of open normal subgroups meeting the finite central kernel trivially; it gives a continuous, unique invariant extension. Its restriction to the arithmetic intersection is zero because that restriction factors through a pro-`r'` group. Compact descent then gives the extension on `G=RH`.

The normalized pro-`p` action is pro-`p`: the finite truncated noncommutative mod-`p` Magnus algebras give upper-unitriangular images and separate the action. The quotient `R_D/E_r` consequently has only finite quotients of order prime to `r`. Finite-character separation proves the injectivity of the inclusion-induced relative map, and its cokernel is simultaneously pro-`r` and pro-`r'`. This proves the claimed isomorphism without asserting the unproved stronger factorization `G=E_r H`.

The strictness proof uses only a nonzero arithmetic degree-three outer class from Hain–Matsumoto, Remark 8.6. For `u=1+p`, the two successive commutator corrections multiply that class by `(u^3-1)` and `(u^3-u)`, both nonzero, while the full adelic Kummer coordinates cancel exactly. The primary power eliminates every other normalized primary action. Thus this witness is arithmetic, belongs to the required rational-radical and primary kernels, and has an infinite `p`-adic graded image. No integral leading-lattice saturation or transfer from an abstract GT class is used.

For the cubic conditions, let `A=Gal(K_3^ab/K_3)` and let complex conjugation act by `c`. The actual derived subgroup of `A semidirect <c>` is `B=(c-1)A=Gal(K_3^ab/Q^ab)`, since the image of `c-1` is compact. It has `c=-1`. Every exponent-three character of `B` extends to `A` by composing with `(1-c)/2` on its pro-three component. This is the identity on `B` and is anti-invariant under `c`.

Kummer theory identifies those anti-invariant characters with invariant elements of `K_3^*/(K_3^*)^3`: the sign changes because `c` acts by minus one on `mu_3`. Restriction and norm, whose composites are multiplication by two on the invariant part, identify that invariant part with `Q^*/(Q^*)^3`. Consequently the maximal exponent-three extension in `K_3^ab/Q^ab` is exactly `Q^ab(q^{1/3}: q a rational prime)`. It lies in the rational radical field. The signed Tate/frame comparison identifies the same Galois quotient with the cubic norm-one image and preserves its kernel. Thus `D cap H` maps into cubes, and every component of `d_(3)` vanishes there. The division by two, action sign, and restriction map are all explicit. The previously proposed appeal to the unopened Anderson multiplication article is no longer a dependency.

All successive quotients from `R_D` to `V_D` are pro-odd, for the reasons stated in the text, and the coprime lemma therefore preserves exactly the maximal pro-two relative quotient and the original quadratic restriction kernel.

## Addendum: exact joint odd CM image

I freshly read all 328 lines of `odd_cm_images.tex`. Its upper bound includes the ramified coefficient prime three. On the primary kernel the pro-three beta series is the constant one, and evaluation at `omega` is continuous because `omega-1` is topologically nilpotent in the ramified three-adic ring. The integral comparison just checked then makes the entire coefficient-three frame equal to one. For every other odd coefficient prime the cube condition is precisely the condition on the finite three-primary residue factor; cubing is an automorphism on its principal pro-prime subgroup.

The local inertia construction is exact. The CM congruence group is a complement to the six geometric units, so local units supported away from six already have that exact representative. At a split coefficient prime, taking the commutator with complex conjugation sends a local three-primary generator to the ratio `(zeta^{-1},zeta)`; at an inert prime it sends it to the inverse square in the norm-one group. Both generate the full finite three-Sylow subgroup. Its three-primary power kills the normalized action at the coefficient prime, while good reduction outside that prime kills the other based primary actions. The Hain–Matsumoto input is the based `Aut` action at the specified tangential base point, not just an outer action.

For the part of odd primary order prime to three, the chosen pro-two arithmetic element with multiplier `-1` only at three commutes with the harmonic CM torus and inverts the cubic one. Its commutator with the complementary primary power of a multiplier-one arithmetic lift kills every primary action. The Kummer values vanish because their primary support is where that conjugator has multiplier one. The resulting cubic value is the inverse square, an automorphism on this odd group. The existence of the prescribed pro-two lift follows by taking a pro-two Sylow subgroup in the preimage of its order-two cyclotomic subgroup.

For each residual three-primary axis, the element with multiplier four only at three supplies the exact correction `h_4 x h_4^{-1} x^{-lambda(h_4)}`. All Kummer values cancel, and its cubic value is `zeta^{-3}`. The subsequent conjugation at three yields `zeta^6`, which generates the permitted cube subgroup. Every finite product of these supported axes occurs; closedness of the arithmetic image then gives the full product. No ordered infinite noncommutative product is used.

The harmonic separation uses the opposite multiplier: `-1` at two and one at all odd primes. Its commutator with an odd primary lift kills the cubic value, realizes the inverse square of the prescribed harmonic value, and has zero rational Kummer coordinates and every primary action. Thus the joint full and arithmetic images coincide with the displayed direct product. The quotient and internal factorization conclusions follow by their exact kernels.

The final Heisenberg example is correct and is a useful safeguard on scope. With `T=<b,c>`, `V=<c>`, `H=<b>` and `[a,b]=c`, one has `T=V(T cap H)` but the two relative abelian quotients are respectively trivial and `C_p`. Thus the manuscript properly retains only the already proved maximal pro-two comparison here; it does not infer a full relative-quotient isomorphism from an insufficient factorization.

## Addendum: simultaneous quadratic normalization

I freshly read all of `quadratic_normalization.tex`. Its first arithmetic surjectivity argument is an exact annihilator calculation. The restriction kernel on `R_D` is the specified `Sigma_0`; the complete basis makes `kappa_(2,3)` independent of its arithmetic image. Since `G=R_D H`, the relative normal-factor lemma turns that independence into a nonzero value on `R_D cap H`. The equality `nu_3=tau` on `D` then produces a cubic logarithmic generator, and compactness supplies the full coefficient-two cubic image.

After killing that image, the new character kernel is exactly `Sigma_0 + F_2 tau`. The remaining basis classes stay independent on the corresponding arithmetic intersection. A proper closed subgroup of the product of their `F_2` targets has a nonzero finite-coordinate annihilator, so their joint arithmetic image is the entire product. Matching the cubic value first and those finite coordinates second proves the full joint surjectivity.

The same map on `V_D cap H` is surjective: the quotient by its compact image is both a pro-two quotient of the target and a pro-odd quotient of `(R_D cap H)/(V_D cap H)`. The latter embeds into the previously established pro-odd quotient. Hence the quotient is trivial. This argument proves the needed simultaneous arithmetic surjectivity directly and does not require extending arbitrary finite characters from a closed subgroup.

Matching those coordinates gives exactly `R_D=R_quad (V_D cap H)`. It proves `G=R_quad H`, the inclusion-induced isomorphism `R_quad/V_quad -> R_D/V_D`, and preservation of the arithmetic images by the same matching argument applied inside `H`. The full relative quotient for `R_quad` and maximal pro-two relative quotient for `V_quad` follow from the previously proved replacement and coprime lemmas. Finally `nu_3=tau+psi_3` identifies the kernel on both groups with the originally specified section image `S`, and the canonical relative summand gives the asserted image of restriction. The one-dimensional cubic logarithmic factor proves both infinite-index statements.

## Addendum: the general cyclotomic CM section

I freshly read all 772 lines of the first full `cm_general.tex` draft. I had earlier audited the source proofs and supplied the statement packet; the independently reconstructed packet proof is the Ihara reader's separate work. This exact-text referee pass re-derived the calculations below without treating either earlier record as proof. Minor missing TeX backslashes and a reference to the primary theorem where the cubic-condition lemma is intended were sent to the author; these do not change the mathematical arguments.

The operator identity is integral in the entire group ring. The half-type indicator satisfies `phi_(k+h)=1-phi_k`; differencing its two halves gives `(s-1)Phi*=(c-1)Q`, and the kernel of `c-1` is exactly the image of `1+c`. Telescoping gives `Q(1)=+1` or `-1`. The norm-one principal units equal `(c-1)U` on both internal quadratic factors and pairs exchanged by `c`. The explicit quadratic Hilbert-90 expression is `a+u^{-1}c(a)`; removing a common valuation and then a fixed Teichmuller lift retains the principal-unit condition. These arguments preserve all finite signs.

The lattice `O^-` has the signed cyclic basis `zeta^(g^k)-zeta^(-g^k)`, because the nonzero powers of `zeta` themselves are an integral basis. Hence the logarithmic rational representation is the cyclic algebra `Z_2[s]/(s^h+1)`. A surjective `Q` on the compact torus must have unit determinant on its torsion-free quotient and therefore on this commensurable lattice. Conversely a unit of the cyclic algebra acts invertibly on the entire torus. This proves the equivalence with the mod-two gcd test without assuming an integral leading lattice is saturated.

The map from `Z_2^*/(Z_2^*)^2` to `T/(s-1)T` is proved through norm lifts. Field Hilbert 90, applied around the factor cycle, gives a lift with equal valuations; after removing a rational power of two, its invariant residue is one. The norm is then rational. Two such lifts differ by a norm-one element, and the kernel consists exactly of rational squares. This proves the claimed isomorphism, including continuity by compactness. The componentwise sign module has dimension `e_p`, and `s-1` has sign image dimension `e_p-1`. If its value were torsion on any further element, the logarithm would be an `s`-fixed, anti-invariant vector, hence zero. Thus the displayed torsion and rank formulas are complete.

I also checked the identification of both quadratic characters under this isomorphism. In the internally conjugate factors, the final Frobenius transition has odd exponent. In the paired-factor case its norm exponent is the odd residue degree. Therefore the same two rational square-class characters occur in both descriptions. The full companion equality identifies the second with `psi_p`, so the scalar image of `R_quad` lies in `P_p` by the actual defining characters.

The primitive CM-type argument uses its nonzero residue sum `-1/8`; an induced type would have a nontrivial stabilizer. The two displayed affine charts give a finite proper cover of the projective line and are smooth at two: on the first chart the `t` derivative is a unit; on the second, the only potentially vanishing `v` derivative forces the `u` derivative to be `-1`. Exact local inertia follows from CM reciprocity with its quasi-isogeny correction. At an auxiliary odd Tate coefficient both the inertia action and the supported reflex norm are one, so faithfulness of the endomorphism realization makes that correction the identity. Thus the local image is the full reflex image, with no unspecified finite factor.

For the mixed word `z=[a,b]^{e_2}`, `w=[a,z]`, the rational Kummer calculation uses the full affine commutator formula before taking the primary power. At coefficient two, the inertia element `a` fixes the cyclotomic and two-radical towers; the odd components are then removed by `e_2`. Thus `z` lies in `N`, and the second commutator kills every rational Kummer coordinate. The based pro-two action of `a` is trivial; every other normalized primary action of the pro-two element `z` is trivial by the Frattini-kernel argument. The two elliptic Tate actions of `a,z` commute in their CM algebras. The exact signed frame/Tate interface has twist one on `D cap H`. Every original invariant quadratic character vanishes on the outer commutator. This verifies every condition of `V_quad`, rather than merely the visible elliptic and radical ones.

For a different cover prime, both elements centralize its deck action and their scalars commute. At the selected prime, the full scalar is acted on twice by `s-1`. The based-cover versus Jacobian discrepancy has odd deck order; its value on the pro-two intermediate element is one, and principal projection removes it in the general scalar comparison. The local family therefore gives exactly `(s-1)^2 Phi*(U)=Q P`. The domain remains all of `G_(K_p)`. The displayed `p=5` negative control correctly shows that requiring every input to fix `i` would erase its first-layer image.

The first-layer index proof includes the sign contribution. Its exact sequence gives the order `2^(v_2(D_p)+t_p)`, and the Smith form gives `v_2(D_p)>=b_p`. The first-layer map is surjective because traces of the basis powers give every fixed residue basis vector. Its source and target orders prove precisely the stated criterion for being an isomorphism. Both the map induced by `s-1` and the separate map induced by inclusion identify the two cokernels; these maps are not silently equated. Inclusion is an isomorphism because `Q` acts by the odd scalar `Q(1)` on `T/P`.

The proof that `1+[2]` is invertible on the residual cokernel uses the Fitting decomposition and therefore remains valid when the cyclic group algebra in characteristic two is not semisimple. Its kernel is exactly the sign subspace. `Q` is invertible on that subspace, and a nonzero kernel vector on the nilpotent Fitting summand would have a last nonzero iterate in it, a contradiction. The logarithm identity `log(1+2a)/2=a+a^2 mod 2` gives the second residual isomorphism with its exact operator.

For the global image, I checked the square-class descent and the Jacobi-sum parity calculation. The two quadratic subfields of `K_p(i)/K_p^+` other than the `i` subfield have radicands of odd valuation at `p`, so a real unit becomes a square exactly when it is a signed square in the real unit group. On Frobenius, the quotient of the Fermat curve retains precisely components `(a,a)`, and the cited homology convention gives the negative Jacobi sum with the stated residue character. Pairing `y` with `-y` after `y=2x-1` identifies its principal first layer. For each nonzero exponent the even number of roots makes the parity of the square count equal to the quadratic character of their product `1-zeta^a`. The leftover scalar maps to zero because `Q(1)` is odd. This proves the exact Kummer character formula.

The actual unit identity then gives inverse reindexing `d^{-2}(1+d)`, not `d^2(1+d)`. The coefficient at exponent `a` comes from `a/4` and `a/2`. The Kummer kernel is stable under the cyclic action; the already proved operator automorphisms and their polynomial inverses preserve it. Hence the two square-class kernels agree. Finite Kummer duality gives exactly `W_p`, and the mixed-word residual value under the inclusion identification is `(s-1)^2 pi_p(v_b)`. This invertible operator preserves `W_p`; unrestricted local words fill `Q_pP_p`. Their products prove the stated exact arithmetic image, including an arbitrary infinite set of other scalar kernels, because each constructed word already kills every other coordinate. No density claim is substituted for an absent arithmetic witness.

The primary Milne CM and Otsubo passages used here have been publicly reopened in this referee pass. The exact locators and scope are recorded in `audits/arithmetic/LITERATURE_ACCESS.md`. Numerical examples and product arguments remain for the following insertions.

## Addendum: the complete examples in degrees 29, 113 and 163

I freshly read all 523 lines of `cm_examples.tex`. Its finite certificates were then checked by a new independent, self-contained program, `audits/arithmetic/check_inserted_cm_certificates.py`. This program reconstructs every `Q_p` from the half-type definition; it reads no source, manuscript, program or previous check output. Its assertions test the displayed gcd multipliers, the integral and modulo-four identities, both full Frobenius count tables and residual supports, and the complete integer period convolution. All assertions passed. A false control replacing signed cyclic multiplication by cyclic multiplication is detected. The computation corroborates the exact finite identities used in the proof; their algebraic consequences are checked below.

The order calculations certify each primitive residue and the required order of two at 113. Each finite gcd certificate proves both divisibilities: the stated irreducible factor divides `Q` and `X^h+1`, and the displayed multiple of `Q` reduces to that factor. At 29 the exact integral identity gives `Q A=-2(1+2X^13)`. At 113 it gives `Q A=2(1+2C)` in the signed cyclic ring. The parenthesized elements are units in their complete two-adic rings. Thus each integral cokernel is killed by two, and its three-dimensional mod-two quotient proves nonzero determinant with valuation three. At 163 the actual factor `X^2-X+1` of `X^81+1` is relatively prime to its complement over `Z_2`; `Q=2(X+1)` on that quadratic factor and is a unit on the complement. This proves valuation two and its exact `F_4` cokernel. The explicit sign inverse at 113, and the odd scalar on the single sign at the other two primes, show that no additional sign cokernel was omitted.

The Frobenius count formula is exact: the two possible nonzero values with a fixed order-`p` residue character are `2^j` and `-2^j`, and the quadratic discriminants give the printed formula for `n_j`. I independently compared this formula with direct counts of `x(1-x)` in both finite fields, then verified the printed zero/four lists. Subtracting the common coefficient two gives the displayed integral Jacobi sum; multiplication by `zeta^2` removes its exact odd Teichmuller component. The 29 first-layer calculation and the 113 logarithmic calculation give the stated residual vectors. The three conjugates form bases of the irreducible three-dimensional modules.

The two Frobenius lifts initially do not fix `i`. The manuscript corrects this by a product of dyadic inertia elements whose norm is three modulo four. Surjectivity of the residue trace gives the required norm. The resulting difference of mixed-word scalars lies in `Q_pP_p`, so the residual vectors are preserved. This closes the precise interface with the real-unit criterion without squaring away their first-layer values. Local words fill the entire kernel subgroup and the conjugate Frobenius words fill its finite quotient; all these elements already kill every other prime scalar and every original invariant quadratic character. Hence the full arithmetic axes at 29 and 113, and the corresponding full-GT images, are proved after every collection of other scalar kernels. Their real-unit maps are consequently injective.

At 163 the listed 27 residues, their negatives and the other two cosets give a complete integer certificate. Direct cyclic convolution reproduces the three multiplication-table rows and the product coefficients `823364,823427,823413,823426`. Subtracting the common cyclotomic relation reduces the product to `-62+vartheta_0-13vartheta_1`, which the period table identifies with `-(5+vartheta_1)^2`. Its square root is a real unit because its square is a unit. The two conjugate identities give the other classes. All linear functionals on the two-dimensional residual quotient have period-three exponents, so these identities make the entire real-unit map zero. The global criterion therefore gives exactly the arithmetic image `Q_163P_163`, of index four, after all other scalar kernels. The text correctly keeps this arithmetic statement separate from the still-undetermined full-GT residual image.

The final stable lattice pair is also proved integrally. On the torsion-free `P_163`, the operator `t=-s` has order 81 and the rational regular representation. The integral group ring is a product of unramified valuation rings; every idempotent component of this lattice is rank one and free over its factor. The quadratic factor gives the rank-two summand on which `Q` is twice a unit. The remaining rank-79 summand has unit `Q`. This proves the claimed pair `P_163=B_2+L_79`, `Q_163P_163=2B_2+L_79` through the same actual operator.

## Addendum: credit for the existing abelian splitting

The author found the existing canonical splitting in the public gentle paper `hexagon:2612.00010v1`, Corollary 4.23, printed pp.28–29. I independently opened the public PDF and read that corollary and its complete proof. It already gives the cyclotomic section, the marked product decomposition, and the pullback bijection for finite characters killing the Galois subgroup. Those results should be credited there.

I then reread the current revised introduction and `prop-aq-abelian-splitting`. They now explicitly cite the prior result and formulate the present structural statement as a proposition identifying its second factor with `B`. The map is induced by `N -> G^ab`; it lands in `K_G` since `lambda(N)=1`. Its inverse is obtained from the well-defined compact descent `nh -> (lambda(h),[n])`. The two composites agree on the images of both `N` and `H`, and hence everywhere. This is the exact identification required for the restriction calculation. The mathematical map and the revised credit are correct.

## Addendum: simultaneous products and all-prime relative restriction

I freshly read every line of `cm_products.tex`, including the full continuous conjugation-cohomology and relative-central-extension arguments. The global-prime theorem has the required actual preimages: each single-coordinate axis is realized inside `V_quad cap H`, with all other coordinates and every original invariant quadratic character killed. Finite products of these axes are dense, and the whole arithmetic image is compact, so the infinite product is attained. Matching an arbitrary element by an arithmetic element in `V_quad` proves the stated internal factorization, the inclusion-induced pro-odd quotient isomorphism, and preservation of its arithmetic image.

The relative full-abelian comparison uses the exact compact descent `lh -> f(l)` under `G=LH`. This proves well-definedness, multiplication and continuity rather than assuming an extension. The pro-two comparison uses the unique invariant character extension across a pro-odd quotient. Vanishing on the arithmetic intersection is preserved because the remaining arithmetic quotient is pro-odd. The original section kernel stays exactly `S`: a character factoring through the scalar product vanishes on all arithmetic axes, hence on the entire product. The positive rank of each `P_p` proves the infinite-index assertion after any selection of other kernels.

The arbitrary-prime product theorem uses the integral identity `Q_p=epsilon_p+(s_p-1)F_p`, with `epsilon_p=+1` or `-1`. On the entire product the formula

`epsilon_p i_p(x_p)=i_p(Q_p x_p)-(S_p-1)F_p(S_p)x`

is exact: the second operator has zero value away from coordinate p, while the first is an already realized arithmetic axis. Thus both the full and arithmetic images contain every coordinate projection of each of their elements. Compactness proves both product equalities. The same formula proves `C=C_ar+closure[G,C]`. Equality of the images on `R_0,V_0` uses a quotient which is simultaneously pro-two and pro-odd, for the arithmetic intersections as well as the full groups.

For all primes, equality of these images gives `R_0=R_all V_0` and the quotient isomorphism. The coprime extension is explicitly performed inside `R_all`; no unproved assertion `G=R_all H` is used. An original relative character killed on `R_all` descends to `C`, kills `C_ar`, and is invariant, so the preceding coinvariant identity makes it zero. This proves the exact original restriction kernel. Compact abelian pro-two character separation then proves the stated surjection onto `B_max2`, without upgrading it to an unsupported isomorphism.

## Addendum: continuous conjugation-cohomology vanishing

The actual scalar groups are finitely generated abelian pro-two groups: their intersections with `1+4O_p` identify with closed submodules of a finite free `Z_2`-module. Thus each local character module `U_p` is finite. The arithmetic axes give `Q_p C_p subset C_p_ar`; the augmentation identity therefore supplies an actual inverse `-epsilon_p F_p(s_p)` of `s_p-1` on `E_p=C_p/C_p_ar`. On duals its transpose is `s_p^{-1}-1`, again invertible. Continuous characters of the product have finite support, proving the direct sum description and continuity of its coordinatewise action.

The construction of the odd normal subgroup is complete. `L_0/R_0` is central pro-two because the omitted defining coordinates are invariant quadratic characters. An odd-primary part of arithmetic inertia has multiplier in the isolated odd-order subgroup at p. The full based pro-two action kills it since that automorphism image is pro-two. The coefficient-two cubic Tate action and the field generated by `mu_4` and `3^(1/4)` are unramified at p. Consequently its closed arithmetic normal closure intersects `D` inside `L_0`, by the exact signed frame/Tate comparison on that intersection.

The full affine radical quotient gives a concrete normal pro-odd subgroup: its multiplier lies in the isolated odd subgroup at p and every dyadic translation is zero. The affine conjugation formula `t -> w t+(1-v)z` preserves those zero coordinates because `v_2=1`. Thus the normal closure modulo `D`, and then modulo `L_0`, is pro-odd. There is no unjustified passage from the arithmetic normal closure to the full one: the already proved factorization `G=L_0 H` identifies their images in that quotient.

Lifting across `L_0/R_0` also works. In every finite quotient, the relevant preimage is a central extension of a finite odd group by a finite abelian two-group. Summing its central cocycle gives the displayed splitting cochain. The odd complement is unique since there are no homomorphisms from the odd group to the two-group; it is therefore characteristic in the preimage and normal in the ambient finite group. The odd-order image of the inertia element lies in it. All its conjugates, and hence the whole finite image of the normal closure, lie in that odd complement. This proves the full profinite normal closure is pro-odd.

The fixed space of the local module under this subgroup is zero: after taking invariants under the odd part, the residual `s_p` has two-power order, so `s_p-1` is nilpotent there and is also invertible. Averaging gives all positive cohomology groups of the pro-odd subgroup zero. Every row of continuous Hochschild–Serre vanishes, proving the claimed cohomology vanishing in all degrees. For the direct sum, a continuous cochain has finite image and thus finite coordinate support; those coordinate summands are stable. Its complex is the filtered union of the finite-sum complexes, so the all-degree assertion follows with the stated discrete topology.

## Addendum: relative central classes and primewise decomposition

I checked the relative cochain model and its splitting interpretation directly. Restriction of finite-valued continuous cochains onto a closed profinite subgroup is surjective by clopen extension. A finite-kernel profinite extension has a continuous set section: an open normal subgroup disjoint from the kernel maps homeomorphically to its open image, and finite coset representatives supply a global section. Its discrepancy with the prescribed arithmetic splitting extends as a finite-valued cochain, so the section can be made to agree there. Its cocycle is then a genuine relative cocycle. Changes preserving that splitting give exactly relative coboundaries.

For a nonzero invariant character on `J`, its kernel is normal in `G` and `R_0/ker(kappa)` has central kernel `F_2`. The arithmetic image maps isomorphically and continuously onto `C_ar`, because the character kills `J cap H`. Pushout and Baer sum preserve these specified splittings, proving that the obstruction is linear, including at the zero character. Vanishing gives an actual continuous homomorphic section extending the arithmetic one and therefore a character of `R_0` extending `kappa` and zero on `H_0`; the converse follows from its kernel.

These extensions form a torsor under `Hom(C/C_ar,F_2)`. Conjugation by `H` preserves the arithmetic condition, and inner conjugation by `R_0` acts trivially on characters. Thus the action factors through `G/R_0`. Its continuity is proved by an open normal subgroup `W` with `W cap R_0` in the character kernel; then `[W,R_0]` lies in that kernel. The previously proved `H^1=0` gives a fixed extension, and `H^0=0` gives uniqueness. Compact descent under `G=R_0H` then extends it to `G`, zero on `H`. This proves the exact sequence and its injective first map. Arithmetic conjugation also proves invariance of the relative class itself. Coprime extension from `V_0 cap J` is performed in the actual pro-odd quotient of `J`.

For finitely many prime factors, a relative central extension restricts to each individual pair; its cross-coordinate commutator is a continuous bilinear form. The arithmetic splitting forces that form to vanish on the product of the arithmetic coordinate groups. The tensor kernel formula requires only factorization through the images of the restriction maps, not surjectivity of restriction. Conversely the cocycle `f(x,y)=b(x_p,y_q)` realizes each mixed form and is zero on the arithmetic product. When all individual classes and all mixed forms vanish, the compatible coordinate sections commute and their finite product is a compatible global section. This proves the decomposition in both directions. Infinite products follow from finite coordinate support of continuous finite-valued cochains and the actual projection/inclusion retractions of profinite pairs.

Finally, independent odd-order averaging at p and q kills every invariant mixed tensor. It kills the first tensor summand through the p-relative module and the second through the q-relative module, while it acts identically on an invariant vector. The invariant mixed term is therefore zero. Only the finite-support individual relative classes remain. This is exactly the obstruction stated in the current introduction; the proof does not claim that those remaining local classes vanish.

## Addendum: classical operator and real-unit comparison

The literature search found Ewing's exact exceptional cyclotomic quotients. The newly inserted `prop-aq-cm-stickelberger-comparison` was freshly read and checked. Its coefficient calculation gives `([2]-2)Theta=Phi*-N_Gamma`; the signed identity gives `Q=([2]-2)(1-s)Theta/2`, with a unit first factor. The parity lattice is `VR v_1`, the fraction lattice is `iota(Theta)R v_1`, and `V iota(J_St)=-s^{-1}iota(Theta)`. Hence the displayed map `r -> V iota(r)v_1` has exactly the asserted kernel, image and inverse twist. It is an actual integral quotient isomorphism. The text correctly passes to the torus quotient only through the separately proved first-layer bridge.

I also derived the full-real-unit comparison in `audits/arithmetic/STICKELBERGER_COMPARISON.md`. The generator relation `u_a=U_(2a)/U_a` gives `K(ell)=j U((1+[2])m_ell)`, with `m_ell` in `ker Q*`. Signature differences identify `ker Q` with positive circular units modulo squares. The involution `s -> s^{-1}` is indispensable in comparing these spaces. At 29 and 113 their reciprocal factors are distinct; at 163 the quadratic factor is self-reciprocal. These formulas explain the substantial prior unit-theoretic overlap and avoid identifying different residual subspaces by their dimensions. The manuscript's isolated arithmetic witnesses remain part of the proof of its simultaneous image assertions.

## Addendum: revised front statements

I read the current title, abstract, and the introduction through all three new main statements: arithmetic normalization, exact arithmetic CM images, and products/individual-prime obstruction. Their subgroup definitions, directions of inclusion maps, pro-two restrictions, and arithmetic/full image scopes agree with the body proofs. The degree-163 statement gives the arithmetic index and stable lattice pair; it does not assert an unproved full-GT image. The all-prime statement gives a relative surjection and the global-prime statement the proved isomorphisms. The abstract credits the existing cyclotomic quotient calculations and explicitly leaves the relative abelian factor undetermined. The subsequent full-unit comparison has now received the exact-text check recorded below. The finite conductor-163 continuation requires its own check after insertion.


## Addendum: inserted unit map and covariant homology scalar

I read the actual inserted `prop-aq-cm-circular-unit-comparison` and its proof in `cm_general.tex`. This paragraph incorporates a comparison fragment contributed by this referee; the independent derivation and computational controls are disclosed separately, so this is not represented as a source-blind second proof. The sine-generator formulas give both inclusions of the circular-unit generators. The nontrivial U_a form a basis modulo signs, and restricting the full coefficient space to the augmentation kernel removes exactly the identity generator. Galois translation introduces a denominator with an even exponent, proving equivariance in square classes. The printed signature-difference formula and transpose operator have the correct index directions. The positive representatives are unique modulo circular squares; full real-unit squares enter only through the specified inclusion map. The reciprocal-factor assertions at 29,113 and the self-reciprocal quadratic at 163 agree with the explicit certificates and the independent operator program.

The new Fox calculation in `companion.tex` also passes. The two columns of the chain map are the abelianized derivatives of x and f^{-1}yf, respectively. Their entries are exactly 1,0 and (Y-1)f_x, 1+(Y-1)f_y. With f_x=(1-Y)R and f_y=(X-1)R, the cycle (1,-1) at X=Y=zeta has eigenvalue 1+(zeta-1)^2R. This is the displayed B(zeta,zeta), with the covariant rather than inverse action. Each puncture's peripheral contribution has trivial deck character because its ramification index is p; hence the nontrivial eigenspace survives compactification. This proves the claimed scalar direction on compact homology.

I also reread the updated explicit definition of V_D in the introduction. Substitution of the successive definitions in `primary_normalization.tex` gives exactly the same subgroup. The proof of `thm-aq-quadratic-normalization` proves every assertion of `thm-aq-main-normalization`; the global image theorem, the three degree calculations and the stable-lattice proposition prove `thm-aq-main-cm`; the seven results of `cm_products.tex` prove the products/obstruction statement with the displayed inclusion maps. A short formal proof-pointer paragraph would help readers locate these assembled proofs, although no missing mathematical implication was found.

## Addendum: primary division-field and radical credit

The complete elementary proof of Siksek–Visser, Lemma 33, printed p.137, was reopened and read. Its descent map evaluates each branch divisor at every other branch root, so adjoining all root-difference square roots is exactly the field over which every two-torsion generator can be halved. Their own attribution points to Yelton's 2015 Theorem 1.2.2. The original author-hosted thesis was then found and opened: Theorem 1.2.2(a), p.7, and its complete odd-degree argument in §2.4.1, pp.33–35, were read. The latter uses earlier monodromy and braid facts, which this source check does not claim to reconstruct. Siksek–Visser supplies the direct statement and complete argument for the actual curve used here. The proposed manuscript fragment gives both root-difference field inclusions and the exact deck-twisted covariant Tate transport; it awaits an actual-text check after insertion.

Palenstijn's 2014 thesis, Theorem 3.1 and Example 3.4, gives a classical exact antecedent for the joint rational-radical affine image. The positive-root change of coordinates was derived explicitly, including the factor from i at primes congruent to three modulo four. Its common kernel is precisely A_rad. The new optional credit fragment and corrected bibliography use the actual author; Stevenhagen was supervisor. The source theorem invokes earlier Chapter 2 results, so the primary reading is bounded to the located theorem, example and pp.48–50 proof. The manuscript's independent character argument already proves the required affine image and its later module argument proves the specified field intersection.


## Addendum: initial finite conductor-163 section

Before the later class-two and third-layer insertions, I read the entire finite_detection.tex through the actual-image criterion, formal coefficient, exact trace-to-CM isomorphism, metabelian pentagon, charming-shadow statement, involutive quotient automorphism, and simultaneous distribution theorem. This was an exact-text reading of the initial approximately 780-line section. I found no mathematical defect in those proofs. It was not a check of the subsequently inserted class-two pentagon or cubic correction theorem.

The definition-based program check_finite163_interfaces.py independently reconstructs the eleven pure-braid relators, their free foldings, and the finite-field three-cycle expression. It reads no source, manuscript, program, or previous output file. All eleven relators and all 26,569 finite-character three-cycle coefficients pass. Omitting the conjugation in the A24 folding fails five relators; omitting the weighting in the three-cycle expression fails 19,278 coefficients. The 27-term trace of the displayed formal coefficient is nonzero. These are interface checks, not a purported check of the full class-two pentagon. The output is finite163_interfaces_output.json.

I publicly opened Matei--Suciu, Example 9.1, author p.26, and its cohomological interpretation in Remark 5.4; its statement applies over any field and gives exactly the five components and their dimensions needed here. I opened Cohen--Suciu, Section 3, printed p.52, and checked the exact Burau presentation. I opened DLL's Definitions 2.9 and 2.19 and read the complete proof of Proposition 2.10, checking the precise surjectivity and charming-shadow hypotheses. Those theorem inputs retain their original scope; a finite shadow has not been identified with an actual full-GT lift.

## Addendum: independent compact cup coefficient reconstruction

At Ihara's request I read COMPACT_CUP_STATEMENT_ONLY.md while preserving blindness to its compact proof, the source class-two proof, and the 151-chart certificate. I independently proved Assertion C geometrically and saved the complete argument in audits/arithmetic/COMPACT_CUP_REPROOF.md before opening any such proof. Root and Ihara then read that saved argument and reported no defect.

The proof supplies an actual product Conf4(C) = C times C-star times M0,5, identifies the central full twist and the component pullbacks, and uses explicit normal-circle residues. A dominating zero edge has an exact zero graph consisting of a singleton, an adjacent pair, or the middle of a three-edge path. The own-divisor residue is zero; an adjacent divisor detects the cup with nonzero residue; the opposite path-end residue is zero because both factor systems have nontrivial normal monodromy. The singleton cup is the restriction of a nonzero external product on M0,4 squared, and injectivity follows from the vanishing H0 of the total local system on the diagonal. Every local-system restriction and exponent is written in the saved proof. This independent reconstruction certifies Assertion C, not the additional total-character and trivial-factor cases in the full pentagon cup statement. Those additional cases remain in the exact-text referee queue.

## Addendum: odd targets on the common realization kernel

I read every line of odd_survival.tex. Its construction gives actual arithmetic elements, with the exact evaluation 2 delta on every ordered target basis coordinate. The lifted central extensions on the cyclotomic Galois subgroup use the vanishing arithmetic inflation and Kronecker--Weber to make their restrictions independent of the lift. The correction classes have zero alternating commutator form. Inertia choices are at distinct rational primes, and every based pro-r action kills at least one of the two inputs. The imposed condition at coefficient three fixes the cubic CM field. Both Tate actions commute over their CM fields. Multiplication by the conjugate under complex conjugation cancels every rational Kummer coordinate, after which the quartic signed-frame twist is exactly one.

The integral Alexander unitarity proof also works. Boundary character lines are fixed: the peripheral conjugator of the third puncture has equal abelian coordinates, as seen in the class-two quotient. On the compact homology, the surface presentation with each positive peripheral exponent one preserves the intersection form. Opposite deck-character lines therefore have reciprocal eigenvalues. Character separation over characteristic-zero splitting fields, followed by injection of each integral group ring, proves the full completed identity even when the coefficient prime divides the deck order. The deck-invariant summand is fixed by transfer, and torsion-free integral homology injects into rational homology. A second transfer covers every finite abelian cover.

I requested one exact definition repair. The initial text introduced B only on multiplier one but used its conjugation formula on all G. The author now defines the same Alexander coefficient for every g and prints the full chain multiplier P_lambda(X) P_lambda(Y) B_g, where P_lambda is the continuous geometric-sum element. The identity P_(lambda mu) = P_lambda times P_mu(X^lambda), with explicit inverse P_(lambda inverse)(X^lambda), proves the normalization and the full semilinear cocycle. I reread this inserted repair. The final restriction assertion follows from the independently proved basis detection; no assertion about an unspecified joint realization image is needed.

## Authorship and new referee boundary at 12:00 UTC

The root author explicitly asked this checker to coauthor two additional first-paper files: harmonic_comparison.tex and radical_cm_compatibility.tex. They were saved as complete drafts and handed back for root's nonauthor review. Consequently this report does not call its checker an independent referee of those two authored files. Source proofs had previously been read in full, and statement-only packets were then sent to the foundations reader before that reader opened the corresponding source proofs.

The short harmonic and joint-field packets are HARMONIC_SHORT_STATEMENT_ONLY.md and JOINT_RADICAL_CM_STATEMENT_ONLY.md. Foundations has reported independent reconstructions of the short word identity, intersection, exceptional coordinates, finite interchange, and remaining tame reduction, with the exact prior cubic-scalar inputs disclosed. Its cleaner mixed-finite-difference proof of the wild-three cube statement is incorporated in the authored joint section and is credited in the check events. Root also requested a separate independent reconstruction of the stronger fixed marked-cover equivariance and all-coefficient harmonic scalar statement. Its packet is HARMONIC_SCALAR_STATEMENT_ONLY.md; that reconstruction is pending at this checkpoint.

The authored joint section proves the exact common field and the exact crossed compatibility map, eliminates the complete coordinate of two and the exceptional eighth root of three, and identifies the remaining tame cubic and quadratic tests. It does not claim their universal vanishing or full joint radical--CM factorization. The harmonic relative-character arithmetic normalization is obtained through the local CM/Kummer map, without relying on the unopened original Anderson multiplication article.

The full source-scope inventory is in audits/arithmetic/SOURCE_SCOPE_DELTA_TOWER.md. Root has now advised that the order-five full adelic relative-frame result and the genus-ten/Anderson scope candidate have been separately authored, independently reconstructed, and reviewed by Ihara. They are therefore no longer omissions, but this checker has not yet read their new manuscript text. The queued nonauthor tasks are the newly inserted finite E/H arguments and cubic_nonabelian.tex, followed by any changed front statements.

## Addendum at 12:22 UTC: the complete printed class-two cup proof

I have now read the exact inserted text from `lem-aq-finite-dominating-cup` through `thm-aq-finite-class-two-pentagon`, including all formerly queued exceptional cases. The earlier independent geometric Assertion C record remains preserved; this subsequent reading is a referee check of the authors' different, printed algebraic proof.

The five free quotients are actual homomorphisms, with the fifth obtained through the already checked folding map. The ten balanced exponents give a five-dimensional space in odd characteristic. Two component planes intersect only at zero, and their sum is exactly the zero-edge hyperplane. The displayed four rational transformations are the adjacent label transpositions on M0,5. Together with the product decomposition of Conf4 and the section of its central quotient, they give the actual cup-compatible permutation maps used in the proof.

I independently multiplied the singleton lifts in the printed Heisenberg law. Normalizing the central coordinate at D is permitted because its total character is b, with b different from one. The two triple-product commutations first force the coordinates at A and B to vanish. The C,D relation then forces the C coordinate to be nonzero, while the CEA commutations force its nonzero central coordinate to vanish. The assumed nonzero heads are exactly those supplied by the singleton zero graph. For adjacent edges, direct multiplication gives all four printed relator equations. In the path case the additional column contributes zero to the first, second, and seventh relators; thus it cannot cancel the middle-edge coefficient. No invertibility of a potentially zero head is used.

The five commutator rows in the uniform cancellation lemma follow by reducing the actual free words. Their overlaps are exactly the five listed cross-component edges. At each overlap the two coefficient arguments are edges of the complementary triangle, whose total exponent is zero. A disjoint zero edge therefore kills the defect by one of the three hypotheses on the coefficient function. The total trivial character, a total character nontrivial on the full twist, a trivial factor, and a total character on a component are all treated correctly. In particular a trivial-character cocycle has zero commutator coefficient in characteristic two; it is not being incorrectly discarded as a zero H1 class.

The quadratic separation lemma retains the square map, which is essential in characteristic two. Its homogeneous quadratic extension from an F2-basis is compatible with scalar extension and changes of basis. Eigenmonomials have precisely the required product weights. An isomorphism preserving square and commutator data exists by ordered lifts, and the difference of the two odd-group actions is removed by the displayed H1 averaging. Thus the actual extension cocycles used in the pentagon proof are justified. The class-two substitution fixes the square subgroup and has square the identity. The verbal subgroup and strand retractions give the exact arity intersections and the isolated charming-shadow conclusion. No defect was found.

## Addendum at 12:22 UTC: actual-power detection and simultaneous distribution

I reread the current `thm-aq-finite-actual-power-detector` and its full proof. The automorphism beta_a has the stated scalar and sends the chosen X,Y to X^a,Y^a; its composition law follows with the precise Frobenius transport of d. The exact GT group power has the geometric-sum conjugator, so evaluating it gives b_a^n minus one without division. The odd norm-one Teichmuller component is killed by n=2^81+1; the principal component has exponent two modulo four. This proves the claimed finite detector on every element of the current R_quad, with the stated scalar factor and four-element range.

The current simultaneous distribution proof was also reread completely. Its subgroup C is characteristic because all odd Sylow complements are conjugate. Fourier row sums place the chosen word in C. The divisibility incidence matrix for a finite set of positive indices is triangular, giving the full product of odd cyclic quotients. The odd Sylow subgroup of the joint image then supplies genuine isolated axes; commutators and normal closure give the entire product of C inside the derived subgroup. The selected ordinary word lies in the derived subgroup of the infinite-rank free kernel, so every required exponent is exactly zero in Z. Compactness supplies the simultaneous profinite element with zero exponents in Zhat. The final substitution and quotient arguments preserve the specified finite scalar and detector.

## Addendum at 12:22 UTC: the whole class-two fibre obstruction

I read the complete current proof of `thm-aq-finite-class-three-obstruction` and its subgroup/intersection and shadow corollaries. The diagonal Fourier polynomial cannot have support contained in {0,161}: the only nonzero candidate would put a primitive 163rd root in F64. The Schreier basis z_i=a^i b^(-i) is obtained from the explicitly printed generators by successive products. The truncated characteristic-two Magnus kernel is characteristic, so its finite extension by C163 is an actual quotient of Q2^(3).

The swap sends each z_i to its inverse and fixes every homogeneous cubic term. Consequently every representative of the fixed class-two class has the same two-cycle defect in this quotient. Conjugation by a or b has exactly the displayed first-layer shift, and the canonical word has quadratic term sum b_k (X_(k+2)+X_k)^2. Applying the swap makes the defect its derivation under X_i -> X_i^2. The nonexceptional unordered pairs are distinct, so their cubic monomials cannot cancel. This detects the entire fibre, including profinite representatives. The strand retraction proves the exact intersection with the free subgroup for every lower-central index, and the folding of the pentagon gives the required two-cycle for any possible higher shadow. The multiplier does not enter that folding. No unsupported lifting inference occurs.

## Addendum at 12:22 UTC: the corrected full third-layer two-cycle

I read every line from `thm-aq-finite-corrected-two-cycle` to the end of `finite_detection.tex`. This is a nonauthor referee reading; the first independent reconstruction of H was by root and its source comparison was by Ihara.

The second-layer identification with the exterior square is both surjective and injective: the truncated Magnus representation separates the alternating tensors. The odd deck cover supplies each nontrivial character once and the trivial character twice. The specified correction coordinates have the required Frobenius descent and admit an ordinary commutator representative. Re-evaluating crossed homomorphisms on the free generators gives both printed swap and three-cycle factors. Their identities cancel exactly on all three support lines, including all unused orbits.

I checked the full pentagon support from the actual free maps. The self-contained program `audits/arithmetic/check_corrected_pentagon_support.py` reduces ordinary free words, identifies the five noncommuting map pairs, inverts the five integral exponent matrices, and obtains all fifteen printed integer-linear rows, hence all thirty ordered rows. It imports no source program, prior output, or external certificate. It then verifies the unique zero edge for every admissible pair of parameters modulo 163. Its output is `check_corrected_pentagon_support.json`. The mathematical table itself is fully printed and remains the proof; this calculation is an independent refutation attempt.

The extension functional evaluates the correction by the polarization of its square polynomial, with the exact two commutator denominators. Same-component terms cancel under actual free maps; the folding case is the already proved two-cycle plus commuting evaluations. Every possible cross-component contribution has exactly one zero balanced edge, so the previously proved cup coefficient lemma eliminates its coefficient. Principal and trivial-factor terms have zero correction coordinates. This proves the complete class-two pentagon for the correction, rather than only testing selected finite representations.

The third-layer lemma also passes. Triple commutators have exponent two after the fourth-power relations, and the usual degree-three Lie generators span. The truncated degree-three tensor algebra has exponent four and separates all their tensors, ruling out additional relations from fourth powers. The resulting identification is natural under every automorphism.

For the remaining norm equation, L maps onto the index-163 subgroup F0 of the free product kernel. Odd-index transfer makes the map to H1(F,F2) onto. Its explicit Fourier coordinates show that it is precisely the projection onto all nontrivial diagonal character lines. Computing both tensor coordinates of the quadratic term and its diagonal-square part gives exactly the correction function R(r,s), including repeated indices and zero partial sums. The corrected quadratic term is therefore a sum of squares X_i^2. Its swap derivation vanishes, proving that the entire diagonal Lie3 component of the defect is zero.

On the other characters, the swap exchanges one-dimensional lines; on the trivial summand it exchanges the two actual transfer classes. Thus V=M direct-sum P, with M fixed and P free over k[C2]. The degree-three Dynkin operator is an equivariant idempotent because 3=1 in characteristic two. Tensor summands containing P are free for the diagonal action by the explicit twisting isomorphism. Its image is a direct summand, on which the norm kernel equals its image. This proves the complete norm criterion; it is not a single-coordinate cancellation. Faithful scalar extension descends the solution to F2, and an ordinary third-commutator representative exists. The final conclusions have exactly the stated scope: both cycles and the pentagon at class two, the full two-cycle at class three, and the same metabelian scalar. No higher pentagon or full-GT lift is claimed.

## Addendum at 12:22 UTC: cubic nonabelian identity and convention repair

I read all of `cubic_nonabelian.tex`. The marked threefold cover and its two-orbit version give the stated discrete centralizer sequence. The current primary topology inputs have the required scope: Boggi's arXiv:2408.12486v3 Theorem A and Corollary B apply to this punctured genus-zero quotient; §2.1 equation (3) is the centralizer descent map. I publicly opened those statements and the proof of Lemma 2.3 and the noncompact part of the proof. I do not claim a fresh proof of the paper's separate compact case. The finite-three centralizer comparison is the prime-three case of the already opened Boggi--Zalesskii theorem; goodness passes to the marked finite-index group by Shapiro.

The normalizer correction is pure after the possible branch swap, so it centralizes the deck permutation exactly. The induced permutation on the quotient preserves the three unordered free-orbit labels and the two branch labels. The HMM reconstruction and explicit labelled forgettings retain all their pure inner corrections. The three collision classes are integrally distinguishable by retaining a suitable pair of upstairs labels. Their coefficient equations force multiplier one, zero cyclic shift, and the orientation choice. The four-point descent then rules out the branch swap and identifies the descended GT element with the original element. The two branch fillings and the explicit modular-group cover give the printed inner conjugator relation. The abelianization argument uses the injectivity of multiplication by three, and the final vanishing uses that multiplication by two is injective in Zhat.

I requested the precise NS coordinate repair and reread it after insertion. With C=(-1,1), conjugation transports the Ihara embedding to the NS embedding. On the index-three Schreier abelianization J sends [y_j] to -[y_(-j)], so the current positive-root coordinate is rho3=psi0. This preserves exactly the entire multiplier-one zero locus. The body and introduction now use rho3=0 consistently. The reader-facing paragraph is supported by NS immediately after (2.1), author PDF p.7 / published pp.510–511, and Furusho §2.2, p.100. The remaining braid-word identity and signed lift agree with the exact maps in the proof. No further mathematical defect was found.


## Late independent exact-text pass: fifth-CM fields and new historical comparisons (2026-12-02T14:01:58+00:00)

Reader: arithmetic auditor, GPT-6 Astra in the shared Pro session. This is a nonauthor exact-text referee pass, following prior exposure to the section's statements and the root's description of its independent reconstruction; it is not claimed to be a blind discovery. The whole `fifth_cm_intersections.tex` was read in contiguous bounded intervals (all 499 lines; SHA256 `4e8e1107af1d0be03ef0c92a6d9cc5a1c7fc665cbde7e8253c342db8f9606ba7`). No mathematical defect found.

The common-quotient bound uses the actual intersection of the two abelian normal subgroups, so their intersection is central; the C2-by-C4 quotient gives a single central commutator of exponent two. This applies to the complete profinite field extension, and identifies the degree over Qab through the actual derived group. The Gaussian lower inclusion uses the real fourth root and the nonnormality of Q(5^(1/4)), establishing equality with the bound.

The fifth-division calculation was re-derived from the printed addition-law numerators. The reciprocal polynomial has coefficient valuations 1,1,1,2,0 at five. For its reciprocal root a nonpositive valuation has a unique least term, and a positive valuation forces exactly 1/12. The curve equation gives y-valuation -1/8 and parameter valuation 1/24. This forces local ramification divisible by24, while the actual rank-one F25 scalar action bounds the global point orbit by24, proving surjectivity. The Weil pairing makes the determinant kernel C4 in the printed C8 semidirect C2 quotient; thus its actual fixed field is abelian over both CM fields.

The J5[3] reconstruction retains the complete trace polarization. Its adjoint identity gives B(u,v)=Tr(delta*u*v^9), delta^9=-delta. For S(u)=a*u^3, the similitude equation becomes (delta*a^10)^27=mu(S)*delta; raising to the third power gives a^10=mu(S)*delta^2, hence S^4=a^40=-1. This is an equality in the original representation. The changes r=S and c=r^(-2)u give c^2=1 and crc^(-1)=r^5 and preserve the explicitly computed multiplier and CM kernels. The equality kM53=kM35 follows from their inclusions in the actual common abelian closure plus equal degree, not merely from abstract group isomorphism.

The Yelton use has exactly its actual-specialization scope: over k all roots and roots of unity are already present, and the product at a root of x^5-1 is 5*alpha_i^4. The resulting fourth root places 5^(1/4) in k(J5[8]). The triple-intersection proof uses the displayed three quadratic subfields of the dihedral splitting field of x^4-3, proving its disjointness from Q(zeta5) and the nonabelian base-change contradiction. The three quadratic extensions are independent by their actual containments in L3,L4,L5. The final nonfactorization is the exact topological quotient G_k/G_L5→Omega5(G_k) and Galois correspondence. I checked its preceding dependency `lem-aq-five-cover-character`: Omega5 is the complete homology/Tate action of the *specified degree-ten cover* Y²=X^5-1, t=X^5, with ramification5,2,10. Thus no unnoticed identification with the different degree-five cover w^5=t(t-1) is used.

The newly added historical-comparison paragraphs in `harmonic_comparison.tex`, `cubic_nonabelian.tex`, and `order_five_comparison.tex` were also read in full. The harmonic map g_NT=beta^(-1) follows from the displayed defining word equation, and its B(i,i)=B(i,-1) specialization follows from the exact beta cocycle and inverse-pair values on N. The cubic Ferrari generators agree term by term under tau1=a,tau2=b,tau3=c, and (-1/X,Y/X²) carries Y²=X^4-X to E3; the shared word comparison is kept on the multiplier-one rho3-zero locus. For order five, the displayed (III') equation f=rho(k)^(-1)k, rho=Ad(theta³), gives exactly k^(-1)theta³k=f^(-1)theta³; the actual labelled forgetting map sends a to theta and retains the source's theta³ convention. These paragraphs do not claim the entire LNS2004 proof was reopened. No required sign/scope fix was found in the additions.

Authorship boundary: this reader authored `full_duplication.tex`, `mixed_beta_163.tex`, and `cubic_tame_cocycles.tex`; their nonauthor review is assigned to foundations and root. This report does not count the author's rereading of those new files as an independent referee pass.

## 3December continuation closure: full-coefficient duplication

The sole remaining independent-reconstruction scope gate (full-G duplication) is closed relative to the explicit P1–P6 packet inputs. The separate worker wrote INDEPENDENT_FULL_G_DUPLICATION_20261203.md before seeing the manuscript. Root read and checked its complete proof. Its cancellation-free normalized identity is integrated as the stronger Lemma7.1. A distinct nonauthor reader then reviewed both complete affected files, the coefficient conventions and the exact Fox eliminations; CONTINUATION_DUPLICATION_DELTA_REFEREE.md records PASS with no repair required. The prior full-group theorem is unchanged; this is a strengthened normalized statement and cleaner proof, not a claimed counterexample to the prior full-group proof.

The new literal-word diagnostic passed an isolated two-input reproduction and rejects the wrong inverse-word and omitted-four-cycle controls. The new187-page modular PDF passes the full individual visual-reading chain; the single-file edition passes an independent build and exact text comparison, with its one differing rendered page separately viewed. Earlier whole-paper referee/newcomer readings keep their exact historical source scopes. Current hashes and five changed-file statement routes are in the staging evidence table. Arithmetic draft release gates are complete at the stated mathematical scope; permanent registry allocation is left for the depositor.
