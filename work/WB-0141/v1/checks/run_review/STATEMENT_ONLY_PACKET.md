# Reconstruction paper: statement-only packet

Prepared for an independent reconstruction on 3 December 2026. This packet contains definitions, claimed conclusions, and external theorem interfaces. It contains no manuscript proof overview, argument text, or referee proof attempt. The external interfaces below are the ones claimed by the manuscript; their complete source comparison is part of the current review and is not certified merely by listing them here.

## Conventions and scalar condition

For a characteristic-zero field k, write R(k) for the assertion that for every finite-type pair X,Y over k with X seminormal, the natural functor

Hom_k(X,Y) -> Hom_k^pin(X_et,Y_et)

is an equivalence of groupoids. The left groupoid is discrete. Morphisms on the right have specified compatibility isomorphisms with the base topos; arrows respect these. Pinned means that the underlying point map preserves closed points. Universal-homeomorphism localization is as in Carlson–Haine–Wolf, arXiv:2407.19920v1, Definition 2.29 and Corollary 2.32.

The full multiplicative Kummer map is kappa_k:k^times -> lim_n k^times/(k^times)^n, written additively. For a fixed a in k^times, scalar condition (S) is:

For every b in k^times and alpha in Zhat, kappa_k(b)=alpha kappa_k(a) implies alpha is an integer.

Kummer-faithfulness means that for every finite extension E/k and every semiabelian variety G/E, the intersection over n>=1 of nG(E) is zero. In particular full multiplicative Kummer is injective over every such E. For rational p-adic Kummer, write kappa^rat_{p,E}:E^times -> H^1(G_E,Q_p(1)).

## Main conclusions

**Fixed fields (thm-recon-jardenreconstructionintro).** Let F0 be finitely generated over Q and e>=2. For Haar-almost every tuple sigma in G_F0^e, let K be the fixed field of its topologically generated closed subgroup. For every finite E/K, every nontorsion a in E^times, b in E^times, and alpha in Zhat, the equality kappa_E(b)=alpha kappa_E(a) implies alpha=m in Z and b=a^m. Every E is Kummer-faithful and satisfies R(E). The nontorsion condition on a is exact.

**One-element criterion (thm-recon-oneclass).** If k is Kummer-faithful of characteristic zero and some a in k^times satisfies (S), every finite extension of k satisfies R.

**Henselian fields (thm-recon-mixedintro).** Let K be an algebraic subfield of Qbar, henselian for the specified valuation. Suppose L/K is algebraic, D0 is a subgroup of L^times which equals the kernel of rational p-adic Kummer on every finite E/L (viewed in a common algebraic closure), and a in K^times has nonzero class over L. Suppose that for every finite K'/K, b in K'^times and alpha in Q_p, the equality kappa^rat_{p,K'}(b)=alpha kappa^rat_{p,K'}(a) implies alpha in Q. Then every finite extension of every subfield of K satisfies R.

**General henselian version (thm-recon-orbitcriterion).** Replace K subset Qbar by any characteristic-zero field with a nontrivial henselian valuation, and use an algebraic closure Omega with K subset L subset Omega and the same stable-kernel and rational-scalar hypotheses. Then R(k) holds for every finite extension k of every subfield k0 subset K for which K/k0 is algebraic; in particular for every finite extension of K.

**Wild fixed fields (thm-recon-wildintro).** Fix a decomposition group D=G_Qp in G_Q, its wild inertia P, and N=P intersect ker(chi_p). For Haar-almost every pair in N^2, its topologically generated subgroup H is a rank-two free factor of P. Every open subgroup of H is centre-free. For every open D' subset D, H intersect D' has trivial normal core in D'. Its fixed field K=Qbar^H is henselian, contains all roots of unity, and satisfies R(E) for every finite E/K.

**Relative reconstruction (thm-recon-relative).** Let S be noetherian, Nagata, and geometrically unibranch. For every generic point eta, require characteristic k(eta)=0 and R(k(eta)). Let X,Y be finite-type S-schemes, and require X to be componentwise universally open over S (each irreducible component has universally open map). With awn denoting absolute weak normalization, the natural functors

Hom_S(X^awn,Y) -> Hom_S^ch(X^awn_et,Y_et) -> Hom_S^fpin(X^awn_et,Y_et)

are equivalences of groupoids. Fibrewise pinned means pinned after each scheme-fibre pullback. Chivalrous means that the point map sends constructible subsets to constructible subsets. Consequently the etale-topos functor is fully faithful on the componentwise universally open finite-type S-schemes after localization by universal homeomorphisms.

**Field faithfulness (thm-recon-fieldfaithful).** For any field k, a finitely generated field extension L/k, any field extension K/k, and any prime ell, two k-embeddings f,g:K->L which induce isomorphic relative maps Pi_{L/k}^{[ell]} -> Pi_{K/k}^{[ell]} over Pi_k are equal. Here [ell] retains the maximal elementary abelian ell-quotient of the geometric kernel together with the arithmetic quotient and its marking. In particular the assertion holds with full relative profinite groupoids.

## External theorem interfaces and precise cited locators

The source files below are attached machine-readable primary sources; no proof text is reproduced.

- **Carlson–Haine–Wolf, arXiv:2407.19920v1, Theorem 4.18(4),(5):** the reconstruction criterion reduces R(k) to algebraicity of actual geometric-point functions of pinned relative topos morphisms from smooth/regular connected affine pointed sources to the affine line or multiplicative group. The exact alternatives and quantification should be read at the theorem. Proposition 3.6 supplies relative point evaluation; Observation 6.11 supplies the Kummer evaluation compatibility. Appendix A, Theorem A.8 and Corollary A.9, supply preservation of representable quasi-compact separated etale charts. Theorem 4.1 and Proposition 4.8 give the stated h-descent interfaces. Attached source: source/literature/works/2407.19920/reconstruction_of_schemes_from_etale_topoi.tex.
- **Carlson–Stix, arXiv:2410.22474v2, Corollary 5.7:** for W normal and quasi-finite over a noetherian base, with perfect component function fields, and Y finite type over the base, a fibrewise pinned relative etale-topos morphism W_et->Y_et comes from a unique scheme map.
- **Carlson–Stix, Propositions 6.4 and 6.8:** finite normalization of componentwise universally open finite-type sources over noetherian Nagata geometrically unibranch bases; normalizations and quasi-compact etale opens remain componentwise universally open and admit enough normal quasi-sections. A normal quasi-section is a map W->X with W normal, W->S quasi-finite, and every component of W dominant over a component of S; enough means covering the points closed in their fibres.
- **Carlson–Stix, Lemma 5.4, Remark 2.2, section 5:** faithfulness for relative etale-topos maps of finite-presentation schemes with reduced source over a quasi-compact quasi-separated base, and rigidity of the relevant relative Hom-groupoids. Remarks 2.1, 5.3 and Recollection 2.3 provide fibrewise-pinned restriction and representable-chart interfaces. Lemma 6.10 and Proposition 6.11 concern absolute weak normalization and universal-homeomorphism localization. Attached source for all CS locators: source/literature/works/2410.22474/voevodskyqpnewnew.tex.
- **Asayama, arXiv:2601.10298v1, Definition 1.1 and Theorem 1.4:** definition of Kummer-faithfulness and its almost-sure assertion for fixed fields of tuples over number fields. The theorem includes one generator. Attached source: source/literature/works/2601.10298/KFF20260115.tex.
- **Jarden–Petersen, Math. Nachr. 295 (2022), Theorem 1.3(ii); author version Theorem C(b), p.4:** the abelian-variety Kummer-faithfulness input for almost all tuples of at least two generators over a finitely generated characteristic-zero field. Author source: https://www.tau.ac.il/~jarden/Articles/paper119.pdf.
- **Iwasawa (1955), On Galois groups of local fields, Theorem 2(ii) and preceding paragraph, p.463:** wild inertia P is free pro-p of countably infinite rank. **Ribes (2012), Introduction to profinite groups, Lecture 3, Theorem 3.12.4 and Corollary 3.12.5, p.13:** subgroup structure of free pro-p groups; https://math.uni.lu/wiese/galois/Ribes-3.pdf. **Herfort–Zalesskii (2006 author version), Theorem 5, p.4:** malnormality of free factors in the applicable pro-p free product; https://mat.unb.br/pz/arquivos/vfreepaper3.pdf.
- **Johnson–Tran–Walsberg–Ye, JEMS 26 (2024), Theorem 6.5 and Corollary 6.13:** the etale-open topology equals the valuation topology on a henselian valued field which is not separably closed. DOI:10.4171/JEMS/1345.
- **Kuhlmann, Valuation Theory, Chapter 9, Theorems 9.1 and 9.9:** Hensel/inverse-function statements in the stated valuation setting; https://www.fvkuhlmann.de/bookch9.pdf.
- **Stacks Project Tags 0EYL and 01ZM:** descent of finite-presentation etale objects and morphisms along inverse systems with affine transition maps.

A current-literature check of Holzschuh–Schmidt–Stix, arXiv:2611.32721, is part of this referee pass. No theorem from that paper is yet imported into the statement packet.
