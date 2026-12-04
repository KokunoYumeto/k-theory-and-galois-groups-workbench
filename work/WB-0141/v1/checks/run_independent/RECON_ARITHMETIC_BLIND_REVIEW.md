# Paper04: independent statement-first arithmetic reconstruction

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent review_s6_123. Date: 3 December 2026.

## 0. Exposure and present scope

The only Paper04 manuscript material opened before this record is the statement-only packet RECON_ARITHMETIC_STATEMENTS_ONLY.tex, SHA256 eccf03cd573242fbc74efa420a798fcf031d4725c0acff07e60cc5731425ae2c. It gives the three principal arithmetic statements, definitions, and named published interfaces; it contains no manuscript argument or internal arithmetic lemma. No Paper04 body proof has been opened. In particular, this is a separate derivation, not an exposed proof comparison.

The argument below reconstructs the almost-everywhere scalar conclusion, its exact torsion exclusion, and Kummer faithfulness for every finite extension of the sampled fixed field. The geometric reconstruction assertion R(E) is **not yet independently proved in this record**. The Jarden–Petersen and Asayama–Taguchi interfaces are currently used as supplied in the statement packet; their exact primary statements still require this reviewer's fresh source verification. Thus the arithmetic proof is complete subject to those explicitly named interfaces and separate checking of the new argument; a full independent proof of all three printed theorems is not yet asserted.

The coordinator independently targeted-checked the cyclotomic-base, large-prime independence argument before this freeze. The finite-extension commutator step and the fixed-prime all-depth step were sent for separate targeted checking on 3 December 2026 before this file was saved. The coordinator returned PASS for both at 10:27 UTC, before this final freeze, and supplied the direct cyclotomic torsion-injectivity observation recorded in Section 7. No manuscript route was supplied.

## 1. Reduction to two generators and countably many finite Galois fields

Write F for the finitely generated characteristic-zero ground field. First take two independently Haar-distributed elements sigma_1,sigma_2 of G_F, let H be the closed subgroup they generate, and K its fixed field.

If E/K is finite and a,b belong to E, then there is a finite Galois M/F containing a,b and a finite set of generators of E/K. Consequently E is contained in KM, which is finite over K, and

\[
G_{KM}=H\cap G_M.
\]

A Kummer relation over E restricts to KM. It therefore suffices to establish the required exclusions over KM simultaneously for every finite Galois M/F and every relevant element or pair in M. There are only countably many such choices, since F and its algebraic closure are countable. We do not assume that either sampled generator fixes M.

For e>2, the field fixed by all e generators is contained in the field K_2 fixed by the first two. Every finite E over the smaller field embeds in the finite extension EK_2/K_2. A scalar conclusion or nonvanishing detected after that extension already gives the claimed equality, or excludes vanishing, over E. Thus the two-generator scalar argument suffices for every e at least two. The published almost-everywhere abelian and roots-of-unity results are intersected with this measure-one set.

## 2. Finite saturation of a multiplicative lattice

Let M/F be finite Galois, G_0=Gal(M/F), and let Lambda be a finitely generated torsion-free multiplicative subgroup of M^times stable under G_0. Its saturation modulo the finite group mu(M) is finitely generated and contains mu(M)Lambda with finite index.

Here is the required elementary justification. Let k be the algebraic closure of Q in M; it is a number field. On a normal projective model of M over k, the divisor map on M^times has kernel k^times. Divisors of elements in the saturation lie in the rational span of the divisors of Lambda, and are supported on their finite union of supports. The intersection of that finite-dimensional rational space with the integral divisor group is a finite-rank lattice. The divisor image of the saturation is therefore finitely generated. Lift a basis of that image. After dividing by products of those lifts, the remaining elements are constants whose powers lie in a fixed finitely generated subgroup of k^times. They are S-units for a fixed finite set S, so Dirichlet's S-unit theorem makes this kernel finitely generated as well. The rank equals that of Lambda, since every element has a positive power in mu(M)Lambda. This proves finite index.

In particular, Lambda/ell Lambda injects into M^times/(M^times)^ell for all sufficiently large primes ell. For any fixed ell the possible denominator in the saturated lattice is bounded independently of the exponent ell^n.

For given a,b in M^times, we obtain a suitable torsion-free stable lattice by putting N=|mu(M)| and generating Lambda by all G_0-conjugates of a^N,b^N. Indeed a torsion element in this group has the form x^N, with x in M^times torsion, and hence equals 1. Raising by N preserves multiplicative independence modulo torsion and preserves every putative scalar Kummer relation. For the one-element nonvanishing argument, use the lattice generated by the conjugates of a^N.

## 3. Full and independent large-prime translations over the cyclotomic field

Put C=M(mu_infinity). The extension C/M is abelian. Exclude the finitely many primes for which Lambda is not saturated modulo ell or mu_ell is contained in M; also exclude ell=2.

For a nonzero class c in Lambda/ell Lambda, the binomial X^ell-c is irreducible over M. If an ell-th root of c belonged to C, its degree-ell extension of M would be a subextension of an abelian extension, hence would be normal. It would contain all roots of X^ell-c, and therefore mu_ell. But the nontrivial degree [M(mu_ell):M] divides ell-1 and would also divide ell, a contradiction.

Thus Lambda/ell Lambda injects into C^times/(C^times)^ell. Finite Kummer theory gives

\[
\operatorname{Gal}\bigl(C(\Lambda^{1/\ell})/C\bigr)
  =V_\ell:=\operatorname{Hom}(\Lambda,\mathbf F_\ell).
\]

These are finite Galois extensions of pairwise coprime degrees as ell varies. Every finite subfamily is linearly disjoint over C, so their joint Galois group is the product of the V_ell.

Choose a multiplicative basis of Lambda and compatible roots of its basis elements. This gives the natural affine Kummer representation of G_F, with translation space V_ell and linear part

\[
A(g)=\chi_\ell(g)\rho(g|_M),
\]

where rho is the contragredient action on Hom(Lambda,F_ell). It is important that this representation exists directly by applying g to the chosen roots; no splitting of the Galois extension is being assumed.

Condition on the images beta_1,beta_2 of sigma_1,sigma_2 in Gal(C/F). Haar disintegration and the product kernel just proved imply that their translation coordinates at the different large primes are independent, and that each pair of translation coordinates is uniform on the corresponding pair of affine V_ell-torsors. Changing origins, even by a rule depending on beta_i and on the first translation coordinate, preserves the uniform law of the second coordinate.

## 4. A commutator detects every multiplicatively independent pair

Let d be the exponent of G_0. The image of the cyclotomic character of a finitely generated characteristic-zero field has finite index in the cyclotomic group: its algebraic constant field is a number field. Consequently

\[
\Pr\bigl(\chi_\ell(\sigma_1)^d=
          \chi_\ell(\sigma_2)^d=1\bigr)
  \ll_d(\ell-1)^{-2}.
\]

The first Borel–Cantelli lemma shows that, for almost every conditioned base pair, at all but finitely many primes ell at least one of these two equalities fails. Fix such a base pair and such a prime. Interchange the sampled generators if necessary so that chi_ell(sigma_1)^d is not 1.

Since rho(g_1)^d=1, the endomorphism A_1-1 is invertible: an A_1-fixed vector would, after applying A_1^d, be multiplied by chi_ell(sigma_1)^d and so would be zero. Translate the origin to write

\[
\sigma_1=(0,A_1),\qquad \sigma_2=(t,A_2).
\]

The vector t remains uniform in V_ell, independently at the distinct good primes. Now sigma_1^d has trivial G_0 component and scalar linear part c=chi_ell(sigma_1)^d. Hence the commutator

\[
h_\ell=[\sigma_1^d,\sigma_2]
\]

has trivial G_0 and cyclotomic components, and translation

\[
(c-1)t.
\]

In particular h_ell belongs to H cap G_M and has cyclotomic character 1.

Suppose a,b are multiplicatively independent modulo torsion. After the harmless N-th powers in Section 2, the evaluations a,b are linearly independent on V_ell for all sufficiently large ell. The event

\[
a(t)=0,\qquad b(t)\ne0
\]

has probability (ell-1)/ell^2. On this event the Kummer cocycle of a evaluates to zero on h_ell, and that of b evaluates to a nonzero value. These evaluations are unchanged by a coboundary because chi_ell(h_ell)=1.

It follows that no equality kappa(b)=alpha kappa(a), with any alpha in Zhat, can hold over KM: reducing modulo ell and evaluating at h_ell would give a nonzero value equal to zero. This single finite-level witness rules out all alpha simultaneously, so no uncountable intersection is involved.

Conditional on the base pair, the events are independent over the good primes. The good primes omit only finitely many primes almost surely, and

\[
\sum_{\ell}\frac{\ell-1}{\ell^2}=\infty.
\]

The second Borel–Cantelli lemma supplies a detecting prime almost surely (indeed infinitely many). Fubini's theorem removes the conditioning. Taking the countable intersection over M,a,b proves that a scalar Kummer relation for a generic sampled pair always forces multiplicative dependence modulo roots of unity.

## 5. Every coefficient prime: full-rank cyclotomic Kummer kernel

The preceding large-prime argument does not alone give a zero annihilator in Zhat. We now treat every fixed prime ell and every depth.

Let B=Gal(C/M), an abelian group, and choose gamma in B with chi_ell(gamma)-1 nonzero. Such a gamma exists because the ell-adic cyclotomic image is open. Put c=v_ell(chi_ell(gamma)-1).

For a cocycle f:B to mu_{ell^n}, commutativity gives the explicit identity

\[
(\chi_\ell(\gamma)-1)f(h)
 =(\chi_\ell(h)-1)f(\gamma).
\]

The right side is a coboundary as a function of h. Thus multiplication by chi_ell(gamma)-1 kills H^1(B,mu_{ell^n}); multiplication by ell^c also kills it, since the remaining factor is an ell-adic unit.

If a Kummer class from M becomes zero over C, inflation–restriction puts it in this H^1(B,mu_{ell^n}). Therefore the kernel of

\[
\Lambda/\ell^n\Lambda
 \longrightarrow C^\times/(C^\times)^{\ell^n}
\]

is killed by the same ell^c after passage to M^times/(M^times)^{ell^n}. Let ell^s bound the ell-primary saturation index of Lambda in M^times modulo torsion. In the free saturated lattice, such a kernel element has coordinates divisible by ell^{n-c-s} when n exceeds c+s. The kernel consequently has size at most ell^{rank(Lambda)(c+s)}, independently of n.

By finite Kummer duality and passage to the inverse limit,

\[
\operatorname{Gal}\bigl(C(\Lambda^{1/\ell^\infty})/C\bigr)
\]

is an open full-rank Z_ell-submodule of Hom(Lambda,Z_ell). This argument uses neither Leopoldt's conjecture nor an unproved assertion about radical independence over an infinite extension.

## 6. The same commutator gives rational ell-adic nonvanishing

Fix ell, M and a nontorsion element a. Condition on the cyclotomic/base images as before. The translation coordinates now lie in affine cosets of the open full-rank lattice from Section 5, so their distributions are absolutely continuous with respect to Haar measure on

\[
V=\operatorname{Hom}(\Lambda,\mathbf Q_\ell).
\]

Almost surely chi_ell(sigma_1)^d is not 1: the d-th roots of unity form a finite subset of the open ell-adic cyclotomic image and have Haar measure zero. Thus A_1-1 is invertible over Q_ell. Translate the origin over Q_ell so that sigma_1 has translation zero. The translation t of sigma_2 remains absolutely continuously distributed in the full-dimensional vector space V.

The same commutator [sigma_1^d,sigma_2] belongs to H cap G_M and to the kernel of the full ell-adic cyclotomic character. Its translation is

\[
(\chi_\ell(\sigma_1)^d-1)t.
\]

The nonzero linear functional a takes a nonzero value on t almost surely. Therefore the rational ell-adic Kummer cocycle of a has a nonzero value on an element with cyclotomic character 1. A coboundary vanishes on every such element. We have proved

\[
\kappa_\ell(a)\ne0
\quad\hbox{in }H^1(G_{KM},\mathbf Q_\ell(1))
\]

almost surely. This holds simultaneously for every M,a,ell by countability. Restricting from any finite E/K to a suitable KM shows the same nonvanishing over E.

In particular, if beta in Zhat annihilates kappa_E(a), its ell-component must vanish for every ell, since the rational ell-adic class is nonzero. Thus kappa_E(a) has zero Zhat-annihilator for every nontorsion a.

## 7. Scalar integrality, injectivity, and the exact torsion exclusion

Suppose a is nontorsion and kappa_E(b)=alpha kappa_E(a). Section 4 forces a multiplicative relation

\[
b^u=a^v\zeta
\]

with integers u>0,v and a root of unity zeta. After multiplying the Kummer relation by the order of zeta, Section 6 gives u alpha=v. Hence alpha belongs to Q cap Zhat=Z; write alpha=m.

To obtain b=a^m, we need injectivity of kappa_E. Its kernel contains no nontorsion element by Section 6. There is also a direct argument for the torsion part, supplied by the coordinator in the separate targeted check. Almost surely chi_ell(sigma_1) has infinite order for every ell, since the finite torsion subgroup of the open ell-adic cyclotomic image is Haar-null. Every open subgroup of H therefore has infinite ell-adic cyclotomic image. Thus no finite E/K contains all ell-power roots of unity. A nontrivial torsion element cannot be infinitely divisible in E^times: taking arbitrarily deep ell-power roots for a prime ell dividing its order would produce roots of unity of unbounded ell-primary order and hence all ell-power roots of unity. The torsion part of the Kummer kernel is therefore trivial. The published finite-roots-of-unity theorem is an alternative input, but is unnecessary for this direct argument. We obtain b=a^m.

Conversely, an element a of finite order N never satisfies (S). Choose a noninteger alpha in N Zhat and put b=1. Then alpha kappa_E(a)=0=kappa_E(1). For example N times a nontrivial prime-coordinate idempotent is such an alpha. This proves the claimed exact range of (S).

## 8. Kummer faithfulness and the remaining reconstruction gate

Sections 6–7 prove that the intersection of all power subgroups of E^times is {1}, simultaneously for every finite E/K. The named Jarden–Petersen theorem supplies, on another measure-one set, zero infinitely divisible subgroup for every abelian variety over every such E. The named Asayama–Taguchi Proposition 3.3 then gives Kummer faithfulness, including all semiabelian varieties and all finite extensions.

The reconstruction conclusion R(E) is not inferred merely from these arithmetic assertions without a checked bridge. The statement packet supplies the Carlson–Haine–Wolf regular-affine-source-to-G_m criterion, but the complete deduction of algebraicity of all pinned morphism point functions from these arithmetic properties has not yet been reconstructed here. That is the remaining independent-proof gate.

## 9. Checkpoint status

This is a current-stage statement-first arithmetic derivation. It does not certify the proofs of the named external theorems, any historical check, or the full Paper04 theorem including R(E). The coordinator separately targeted-checked Sections 3–6 and returned PASS for the full-rank cyclotomic kernel, conditional independent large-prime translations, commutator witness, and fixed-prime all-depth nonvanishing. Exact-source verification of the remaining published interfaces and the geometric reconstruction bridge are the next tasks. No Paper04 manuscript proof has been opened at this freeze.
