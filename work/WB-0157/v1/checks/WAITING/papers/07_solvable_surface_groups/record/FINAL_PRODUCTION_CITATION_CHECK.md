# Paper 07: final production citation and scope check

**PASS — source SHA-256 `f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff`, 64196 bytes.** This is a targeted check of the changes after accepted source `3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150`. It does not replace the earlier full source/proof checks or their frozen records. Reviewer: `/root/cyclotomic_citations`, GPT-6 Astra Pro; inherited effort setting not exposed.

## Automorphism scope and exact prior definition

Boggi and Zalesskii, *A restricted Magnus property for profinite surface groups*, arXiv:1408.5419v2, **Definition 1.3(iii), physical PDF p.3**, defines an algebraically simple set through the automorphism orbit, in the original pro-S surface group, of a simple discrete set for a surface presentation. Parts (i)–(iii) were personally reread in the pinned PDF, SHA-256 `bf233af7d4396cca46fe7a3c2667b905e81c6a073c3291ed56ac61896a190b8a`.

The new manuscript sentence restricts itself to images of the indicated loops under continuous automorphisms of the **original** pro-Sigma group. This agrees with that terminology for those loops. If alpha is such an automorphism, it preserves each closed derived subgroup and induces alpha_m on every quotient. Continuity gives alpha(x^lambda)=alpha(x)^lambda. Applying alpha_m carries the computed centralizers, cyclic subgroups, normalizers and one-sided transporters to their counterparts for alpha(x). Regular/nonzero exponent hypotheses are unchanged. Strictness of a subgroup inclusion and isomorphism with Z_Sigma are preserved as well. This reasoning does not assume or assert that an arbitrary automorphism of a derived quotient lifts to the original group. No correction is required.

The newly bracketed d1 sum explicitly sums both handle-coordinate terms. It is the intended cellular differential and does not change any proof input. The table-of-contents compaction has no source-scope effect.

## Referee comparison sources reconciled

These three sources were already opened in the referee's bounded search. The compiler now reopened their precise primary URLs and personally checked the following displayed statement scopes; no additional search was undertaken. Their source bytes and exact retrieval provenance are in `FINAL_PRODUCTION_SOURCE_PROVENANCE.json`.

1. **Boggi, M., & Zalesskii, P. (2024 version). *Characterizing closed curves on Riemann surfaces via homology groups of coverings*. arXiv:1111.2373v5.** The served PDF has header 13 June 2024 and internal date 14 June 2024. Theorem 2.3 and Corollary 2.4, physical PDF p.4, detect geometric intersection and simple-curve classes by homology of coverings. Those statements concern curve detection rather than centralizers in every fixed derived quotient. The proof of Theorem 5.1, PDF p.13, visibly cites Boggi's Lemma3.10 for the separating-cover step, consistent with the earlier method credit already in the manuscript. This is a scope comparison, not an additional theorem input. Full proofs, journal metadata and a complete current-version history have not been independently certified here. Primary URL: https://arxiv.org/pdf/1111.2373 .

2. **NYLL contributors. (n.d.). *ProPGeneratorCentralizer.lean*.** Module `Nyll.ProCGroups.CrowellExactSequence.Applications.ProPGeneratorCentralizer`, source revision `8c4c1d95c2e528e8d8e68f3a40494a3bfff21d01`. The displayed theorem `CrowellExactSequence.exists_padicPower_eq_of_commute_freeProPMetabelian_generator`, linked source line76, concerns a chosen generator in the actual metabelian quotient of the supplied finite-rank free pro-p data: a commuting element is a continuous p-adic power. Its full displayed variable context was read. It does not assert the closed-surface, mixed-prime or arbitrary-depth theorem. No proof-body, dependency/axiom audit or Lean kernel replay is claimed. Primary URL: https://n-yamaguchi-0729.github.io/NYLL/modules/Nyll.ProCGroups.CrowellExactSequence.Applications.ProPGeneratorCentralizer/ .

3. **NYLL contributors. (n.d.). *BoundaryInertiaCentralizer.lean*.** Module `Nyll.AnabelianGeometry.CuspidalInertia.BoundaryInertiaCentralizer`, same pinned source revision. The displayed theorem `EtaleFundamentalGroups.Inertia.boundaryInertia_centralizer_eq`, linked source line29, concerns the full geometric fundamental group with algebraically closed characteristic-zero constants and at least three boundary places. Its stated conclusion identifies the centralizer of a nontrivial actual inertia element. The ambient group and hypotheses differ from the finite-derived closed/one-puncture setting here. No compilation or kernel certification is asserted. Primary URL: https://n-yamaguchi-0729.github.io/NYLL/modules/Nyll.AnabelianGeometry.CuspidalInertia.BoundaryInertiaCentralizer/ .

All three are included in the global register as **opened scope comparisons, not substantive proof inputs**. Their inclusion does not imply full-source correctness or a stronger novelty conclusion. The NYLL publication/commit dates have not been established; the register uses n.d. and separately gives the inspection date and exact source revision.

## Completion

No citation/scope blocker remains for the named manuscript hash. No manuscript edit, theorem reproof from statements or computation replay was performed in this final check. The earlier Boggi intermediate-count defect and its one-curve repair remain in the separate separating-curve audit; they are not silently reclassified as a verified printed proof.

Completed: 2026-12-07T00:47:00.572941+00:00.
