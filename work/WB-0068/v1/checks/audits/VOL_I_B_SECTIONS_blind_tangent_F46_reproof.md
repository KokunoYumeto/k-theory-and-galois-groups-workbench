# Statement-first reproof of the finite-cover tangent restriction

**Date:** 30 November 2026. **Checker:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. **Canonical statement:** `E:LM6_POINTS_AS_SECTIONS:st:F.46`.

**Verdict:** The supplied assertion is proved at its stated scope. Over Q the degree-(1,2) finite-cover relation selects exactly the two cusp sections with coordinate parameters 16 and -16. For every number field K and every unequal pair of positive inertia degrees, the relation selects only parameters in 16 mu(K). The union over unequal degree pairs over Q is again exactly the two parameters ±16. Equal degrees admit every class in the cusp packet. Thus the ordinary tangent 2 satisfies the granted open-Hom criterion but cannot satisfy its finite-cover replacement.

## 1. Independence and permitted inputs

Before beginning, I received only the formal statement from the coordinator and permission to use the companion F.45 open-Hom characterization as stated. I did not open the LM6 F.46 source proof, any tangent audit outline, or a manuscript proof of this result. My earlier Fermat work had required Stix's general cusp-packet theorem and Kummer formal-unit calculation; this is prior exposure to standard tools, not to the F.46 argument.

I reconstructed the lambda-uniformization route, its rational-commensurator argument and both explicit covers before searching for a source for those tools, and sent that route to the coordinator. The later primary-source search found Filom's related Belyi-pair theorem and its commensurator calculation. That source was then read for comparison. It independently corroborates the analytic framework; the proof below uses the elementary parabolic-fixed-point argument reconstructed before reading it.

The granted F.45 theorem is needed only for the final comparison with the ordinary tangent 2. The finite-cover containment is proved directly for arbitrary completed cusp parameters, without first assuming their ordinariness. The deep anabelian Hom theorem and the standard analytic uniformization are carried as established, source-matched inputs. This is a same-model independent reconstruction, not human review, a different-model check, or formal proof-assistant verification.

## 2. Definitions and exact generalization

Let K be a number field, U=P^1_K minus {0,1,infinity}, and E=pi_1(U). Let Delta be the geometric kernel of E to G_K. Fix an actual inertia subgroup I_0 at the cusp 0 and the standard coordinate z on P^1. The tangent with z-coordinate 1 supplies an origin for the cusp packet. Write

\[
\widehat{K^\times}=\varprojlim_n K^\times/(K^\times)^n.
\]

With that origin, the cusp packet is identified with this multiplicative group; denote its class with parameter c by s_c. Stix (2008, Proposition 8, p. 5; Theorem 14 and Remark 15(2), p. 6) supplies both the Kummer torsor and its injective map into full geometric-conjugacy classes of sections. Over number fields the point-map injectivity hypothesis in that theorem is available, as explained in his Appendix B. An ordinary tangent a in K^times gives the completion class [a]. Roots of unity in K form the finite group mu(K).

The degree-(1,2) relation in the supplied statement involves an open subgroup H of E surjecting onto G_K, actual cusp inertia J in H, a section sigma with image in N_H(J), and two continuous open injective maps p,q:H to E over G_K. The inertia restrictions identify p(J) with I_0 and send q(j) to p(j)^2. Their section images are both geometrically conjugate to s.

For the generalization, the two positive integers d,e mean the actual geometric ramification indices at the same cusp of the reconstructed source curve, measured with the usual cyclotomic orientations. The maps on inertia are multiplication by d and e in a common identification with Z-hat(1). This replaces the degree-(1,2) condition; it does not retain the assertion that the first inertia map is an isomorphism when d>1. The common-image section condition is unchanged.

The following stronger geometric formulation suffices: if V is a geometrically connected smooth curve over K with finite etale maps f,g:V to U, and P is a K-rational cusp of V mapping to 0 under both compactified maps, then any cuspidal section at P whose two images have the same full section class s satisfies

\[
\text{if }d=\operatorname{ord}_P(f)>0,
\quad e=\operatorname{ord}_P(g)>0,
\quad d\ne e,
\qquad s=s_{16\zeta}\text{ for some }\zeta\in\mu(K).
\]

No assertion that every element of 16 mu(K) is realizable over an arbitrary number field is made.

## 3. From the group relation to two finite etale maps

The open subgroup H determines a connected finite etale cover V to U. It is geometrically connected because H maps onto G_K: equivalently, Delta H=E, so the geometric group acts transitively on the corresponding finite cover.

Consider p. Its image p(H) is also an open subgroup of E surjecting onto G_K, and hence defines a geometrically connected finite etale cover V_p to U. Since p is injective, it is an isomorphism from pi_1(V) to pi_1(V_p) over G_K. Mochizuki's anabelian Hom theorem, in its full profinite form, gives a K-isomorphism V to V_p. One can apply the Hom correspondence to p and p^{-1}; faithfulness identifies their compositions with the identity. Composing this isomorphism with V_p to U gives a finite etale map f representing p. The same construction gives g representing q. Conversely, finite etale maps induce open injective homomorphisms of these arithmetic fundamental groups. This proves the claimed equivalence at the actual group level, rather than assuming that injectivity of an arbitrary map of topological groups implies geometric finiteness.

The precise source is Mochizuki (1999), Theorem A, author PDF p. 3: the first bijection is with open maps of the full profinite groups, modulo geometric inner conjugacy. The author identifies its proof with Theorem 16.5 and the following remark. The June 2019 comments concern two typographical errors in the appendix and do not change this theorem. The deep anabelian theorem itself is not re-proved here.

An actual cusp inertia J is the inertia at a prolongation of a cusp P of the smooth compactification of V. Its normalizer is its decomposition group, by Stix (2008, Corollary 12, p. 5). This decomposition group projects to the absolute Galois group of the residue field of P. Because sigma is a section over all G_K, that image is all G_K, and therefore P is K-rational. The inertia requirements force both f(P) and g(P) to be 0 and give the indicated local degrees d,e.

The remainder of the proof may therefore use the geometric formulation in Section 2.

## 4. The Kummer leading-term rule

Choose a K-rational local uniformizer t at P. Write

\[
 f=a_f t^d u_f(t),\qquad
 g=a_g t^e u_g(t),
 \qquad a_f,a_g\in K^\times,
 \quad u_f,u_g\in1+tK[[t]].
\]

Let alpha in the Kummer completion be the parameter of sigma relative to the t-coordinate origin. For every positive n, a formal unit in 1+tK[[t]] has a unique nth root with constant term 1, by the characteristic-zero binomial expansion or Hensel's lemma. Its local Kummer class therefore vanishes. Pulling back the covers obtained by taking roots of z gives

\[
 f_*(\sigma)=s_{[a_f]\alpha^d},\qquad
 g_*(\sigma)=s_{[a_g]\alpha^e}.
\]

These formulas are valid for arbitrary completed alpha; no rational tangent representative is required. When a map is ramified at the missing point, this is the leading-term rule for its action on tangential sections, not a claim that its ordinary differential sends nonzero tangent vectors to nonzero tangent vectors.

By injectivity of the cusp packet in full section classes, the common-image hypothesis gives an equality in the completion:

\[
 c=[a_f]\alpha^d=[a_g]\alpha^e.
\]

Eliminating alpha yields the coordinate-independent identity

\[
 c^{e-d}=[a_f^e/a_g^d]. \tag{1}
\]

Indeed, replacing t by kappa t plus higher terms changes a_f and a_g by kappa^{-d} and kappa^{-e}; their ratio in (1) is unchanged. This observation permits the analytic calculation below without assuming an algebraic normalization of an analytic cusp parameter.

## 5. Rationality of the analytic commensuration

Embed K into C. Put Gamma=Gamma(2)/{±1}, acting on the upper half-plane H. The classical modular lambda function gives the universal covering

\[
 \lambda:\mathfrak H\longrightarrow
 \mathbf P^1(\mathbf C)\setminus\{0,1,\infty\}.
\]

We use the standard normalization

\[
 q_0=e^{\pi i\tau},\qquad
 \lambda(\tau)=16q_0-128q_0^2+O(q_0^3). \tag{2}
\]

The normalization and leading term are DLMF Section 23.15(i), the nome paragraph before Equation 23.15.1, Equation 23.15.6 and Equation 23.17.4. The universal-cover assertion is the standard level-two uniformization; see Dolgachev (2017, Theorems 9.2–9.3, pp. 117–119) and Filom (2018, the discussion preceding Proposition 2.4, p. 414). The cross-ratio conventions of those texts can permute the three cusps. Formula (2), not an unstated identification of their conventions, fixes the coordinate used here. DLMF Equations 23.18.1–23.18.2 give its Gamma(2) invariance.

Choose a universal covering pi:H to V(C) for which f pi=lambda. Its deck group Lambda is a finite-index subgroup of Gamma. Since g is also finite etale, g pi is another universal covering of U(C). Consequently

\[
 g\pi=\lambda\circ A
\]

for a biholomorphic automorphism A of H, hence A in PSL_2(R). The group A Lambda A^{-1} is another finite-index subgroup of Gamma.

We now prove that the projective matrix of A has rational entries. For every finite-index subgroup L of Gamma, the set of parabolic fixed points is exactly P^1(Q). One inclusion follows because a parabolic integral matrix has a repeated rational eigenvalue and a rational eigenline. Conversely, given r in P^1(Q), choose M in SL_2(Z) with M(infinity)=r. The element M T^2 M^{-1} lies in Gamma(2), because Gamma(2) is normal in SL_2(Z), and is parabolic fixing r. A positive power belongs to L since L has finite index; the power is still a nonidentity parabolic fixing r.

Applying this fact to Lambda and A Lambda A^{-1} shows

\[
 A\bigl(\mathbf P^1(\mathbf Q)\bigr)
   =\mathbf P^1(\mathbf Q).
\]

In particular A sends 0,1,infinity to three distinct rational points. The unique Mobius map with those three values has rational coefficients. Thus A is represented by a rational matrix of positive determinant:

\[
 A\in\operatorname{PGL}_2^+(\mathbf Q).
\]

This argument does not require the source subgroup to be congruence, or the two functions f,g to generate its entire function field. Filom's related Theorem 3.1 and proof (2018, pp. 415–417) use the same commensurator conclusion in a stronger classification of Belyi pairs with a function-field generation hypothesis. The elementary argument here is valid without that extra hypothesis.

## 6. The leading-coefficient identity

Choose the lift of P for the covering f at infinity. This is possible because f(P)=0 and the preimages of the lambda cusp 0 form the Gamma-orbit of infinity. After changing the universal covering by an element of Gamma, f pi remains lambda. Because g(P)=0 as well, A(infinity) belongs to that same Gamma-orbit. Left multiplication of A by a suitable element of Gamma makes it fix infinity without changing lambda A.

The resulting rational projective transformation has the form

\[
 A\tau=r\tau+b,\qquad r\in\mathbf Q_{>0},\quad b\in\mathbf Q.
\]

The stabilizer of infinity in Gamma is generated by tau to tau+2. The stabilizer in Lambda is generated by tau to tau+2d, since d is the ramification index of f at P. The stabilizer in A Lambda A^{-1} is generated by tau to tau+2e. Conjugation by A sends the positive generator of the former to the positive generator of the latter. Therefore

\[
 r=e/d.
\]

The analytic parameter eta=exp(pi i tau/d) is a local uniformizer of the compactified source at P. Write eta=kappa t+O(t^2) for some nonzero complex kappa. Put zeta_0=exp(pi i b), a root of unity because b is rational. Formula (2) gives

\[
 f=16\eta^d+O(\eta^{2d}),\qquad
 g=16\zeta_0\eta^e+O(\eta^{2e}).
\]

Hence

\[
 a_f=16\kappa^d,
 \qquad a_g=16\zeta_0\kappa^e,
 \qquad
 \frac{a_f^e}{a_g^d}
   =16^{e-d}\zeta_0^{-d}. \tag{3}
\]

Although kappa need not be algebraic, it has canceled. The left side of (3) lies in K. Consequently

\[
 \xi=16^{d-e}a_f^e/a_g^d
\]

is an element of K whose chosen complex image is a root of unity, so xi itself belongs to mu(K). Combining (1) and (3),

\[
 (c/[16])^{e-d}=[\xi],\qquad \xi\in\mu(K). \tag{4}
\]

Only one complex embedding was needed. Equation (4) is an actual root-of-unity identity, not just a statement about an archimedean absolute value; it therefore controls the full Kummer class.

## 7. Torsion in the Kummer completion

We prove directly that the torsion subgroup of the completion is the image of mu(K). Let x in the completion satisfy x^m=1 for a positive integer m. At level mn choose a representative a in K^times of x_{mn}. The equality x_{mn}^m=1 says a^m=b^{mn} for some b in K^times. Therefore

\[
 a=b^n\zeta_n,\qquad \zeta_n\in\mu_m(K),
\]

and the image x_n is the class of a root of unity of order dividing m.

Let h=|mu(K)|. For every n divisible by h the map mu(K) to K^times/(K^times)^n is injective. Indeed, if zeta=a^n is a root of unity, then a is itself a root of unity, and n divisible by h implies a^n=1. Thus zeta=1. It follows that for n divisible by h the root of unity representing x_n is unique. Compatibility in the inverse system, using a common multiple of any two such n, makes this the same root zeta for every n divisible by h. Refining an arbitrary n to a multiple of both n and h shows x_n=[zeta] there also. Thus x=[zeta]. The reverse inclusion is immediate.

When d is unequal to e, Equation (4) makes c/[16] a torsion element: raise it to |e-d| times the order of xi. The lemma therefore gives

\[
 c=[16\zeta]\quad\text{for some }\zeta\in\mu(K).
\]

This proves the asserted containment, including ordinariness of the selected parameter, for every unequal positive degree pair.

## 8. Exact witnesses over Q

Let

\[
 V=\mathbf P^1_\mathbf Q\setminus\{0,1,-1,\infty\},
 \qquad
 f(t)=\frac{4t}{(1+t)^2},
 \quad g_+(t)=t^2,
 \quad g_-(t)=\frac{t^2}{t^2-1}.
\]

Each rational function extends to a degree-two map of projective lines. The complete fibers over the target boundary, with ramification multiplicities, are:

| Map | Above 0 | Above 1 | Above infinity |
|---|---|---|---|
| f | 0, infinity, each multiplicity 1 | 1, multiplicity 2 | -1, multiplicity 2 |
| g_+ | 0, multiplicity 2 | 1 and -1, each multiplicity 1 | infinity, multiplicity 2 |
| g_- | 0, multiplicity 2 | infinity, multiplicity 2 | 1 and -1, each multiplicity 1 |

These fibers account for the entire boundary and all ramification: in each degree-two map the sum of the displayed ramification excesses is 2, equal to the characteristic-zero Riemann–Hurwitz total. Equivalently, the derivatives are

\[
 f'(t)=\frac{4(1-t)}{(1+t)^3},\quad
 g_+'(t)=2t,\quad
 g_-'(t)=\frac{-2t}{(t^2-1)^2},
\]

with the remaining behavior at poles and infinity given in the table. Thus the restrictions V to U are finite etale. At P=0 their leading terms are

\[
 f=4t+O(t^2),\qquad
 g_+=t^2,\qquad
 g_-=-t^2+O(t^4).
\]

For the source tangent alpha=4, the two images under f and g_+ both have parameter 16. For alpha=-4, the images under f and g_- both have parameter -16. These are ordinary rational tangents, so they define the required cuspidal sections sigma.

Use f to identify pi_1(V) with an open subgroup H of E, choose the prolongation of its zero cusp above the fixed target inertia, and take p=f_* and q=g_{±*}. The first cusp map has degree 1 and the second degree 2. Cyclotomic inertia orientations give q(j)=p(j)^2; compatible cusp paths arrange the specified actual target inertia, while the common section equality is only required up to geometric conjugacy. This provides the complete group-theoretic witnesses required by the statement.

Since mu(Q)={±1}, the containment already proved gives the reverse inclusion. Therefore the degree-(1,2) selected set is exactly {s_16,s_-16}. Every unequal degree pair over Q has its selected set inside this two-element set, while the degree-(1,2) examples realize both elements. The union over all unequal positive degrees is consequently the same set.

The polynomial fibers, ramification totals, derivatives, leading coefficients and the two common tangent images were recomputed exactly in `code/VOL_I_B_SECTIONS_blind_tangent_F46_checks.py`; its JSON output reports `passed`. This verifies the explicit witnesses only. The general containment is the mathematical argument in Sections 3–7.

## 9. Equal degrees and the ordinary tangent 2

If equal degrees are allowed, p=q=id_E, H=E, J=I_0 and sigma=s accepts every cusp-packet class. Thus equality of the two degrees removes the restriction.

In fact the same conclusion holds if any one equal positive degree m is fixed. For the geometric free profinite group Delta of the tripod, let N be the kernel of Delta to Delta^{ab}/mDelta^{ab}. The latter is (Z/mZ)^2; N is characteristic and open in Delta. Given any cuspidal section s, put H=N s(G_K). This is an open subgroup of E surjecting onto G_K, with H intersect Delta=N. The inertia I_0 has primitive image in the free rank-two abelianization, by the peripheral relation of Stix (2008, Equation (3.1), p. 5), so J=H intersect I_0=mI_0 is actual cusp inertia in H. The section s normalizes J. Take both maps to be the inclusion H into E and sigma=s viewed in H. Their inertia degree is m, and both section images are s. Hence every packet class is accepted for every fixed equal degree m as well.

Finally, the coordinate tangent 2 is an ordinary Q-rational tangent. The granted companion F.45 theorem therefore places s_2 in the open-Hom relation. It is different from s_16 and s_-16: the extended 2-adic valuation on the Kummer completion takes the values 1 and 4 respectively. The degree-(1,2) finite-cover relation, and even the union of all unequal-degree finite-cover relations, therefore rejects s_2. This proves the claimed failure of that replacement.

## 10. Source verification, literature placement and remaining limits

The primary-source register is `audits/VOL_I_B_SECTIONS_blind_tangent_F46_sources.tsv`; eight source/version records include URLs, hashes, exact passages and excluded local source paths. The source-fetch program writes external bytes only to temporary directories excluded from deliverables. Stix's v1 PDF was already opened for the Fermat paper and was read again at the exact normalizer, packet and homology locators needed here.

The search used routine queries for lambda uniformization, Gamma(2), its leading coefficient 16 and the Mochizuki open-Hom theorem, followed by primary-source verification. The search located DLMF, Dolgachev's lectures, Mochizuki's author PDF and corrections, and Filom's published paper. It did not locate a prior statement of this exact arithmetic tangent-packet restriction. This bounded search does not establish priority. The group commensurator statement and lambda expansion themselves are classical and are not claimed as new.

The number-field conclusion remains the requested containment. The proof does not classify which nonreal roots of unity in a given K admit witnesses defined over K, and it does not need such a classification. It verifies all supplied Q conclusions. No unproved local section conjecture, Fermat theorem or nilpotent-section claim is used. No LM6 source proof was opened before completion of this record.

## References

Dolgachev, I. V. (2017, October 26). *Lectures on modular forms* (lectures of 1997/98, revised notes), Theorems 9.2–9.3, pp. 117–119. https://websites.umich.edu/lagarias/678books/ModularBook-171026.pdf

Filom, K. (2018). The Belyi characterization of a class of modular curves. *Journal de Théorie des Nombres de Bordeaux, 30*(2), 409–429. https://doi.org/10.5802/jtnb.1031. Opened primary PDF: https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1031.pdf. Used p. 414 for universal covering and pp. 415–417 for the related commensurator argument and literature comparison.

Mochizuki, S. (1999). The local pro-p anabelian geometry of curves. *Inventiones Mathematicae, 138*, 319–423. https://doi.org/10.1007/s002220050381. Opened Theorem A on p. 3 of the author PDF at https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Local%20Pro-p%20Anabelian%20Geometry%20of%20Curves.pdf, and the author's one-page June 2019 comments at the adjacent `(comments).pdf` URL recorded in the source register. Publisher metadata was checked directly.

National Institute of Standards and Technology. (2026). *Digital Library of Mathematical Functions*, Sections 23.15, 23.17 and 23.18. https://dlmf.nist.gov/23.15; https://dlmf.nist.gov/23.17; https://dlmf.nist.gov/23.18. Exact dependencies: the nome paragraph of Section 23.15(i), Equation 23.15.6, Equation 23.17.4 and Equations 23.18.1–23.18.2.

Stix, J. (2008). *On cuspidal sections of algebraic fundamental groups* (arXiv:0809.0017v1). https://arxiv.org/abs/0809.0017v1. Exact locators: Proposition 8, Corollary 12 and Equation (3.1), p. 5; Theorem 14 and Remark 15(2), p. 6; Appendix B. The numbering is explicitly that of v1.
