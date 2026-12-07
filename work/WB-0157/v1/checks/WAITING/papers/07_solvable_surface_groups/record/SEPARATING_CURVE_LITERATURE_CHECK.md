# Scoped literature and endpoint addendum for paper 07

Date: 7 December 2026 UTC. Checker: `/root/cyclotomic_citations`, GPT-6 Astra Pro; inherited effort setting not exposed. This is a new bounded comparison requested after the citation acceptance of manuscript SHA-256 `c54a3c0dc00ebefaebe95f1ff1780b567a7645fbd8c90a1605f350afe6681199`. The earlier frozen citation report and provenance have not been edited. This addendum does not accept a later manuscript version or independently certify the proposed separating-curve theorem; the protected statement-only worker is checking that theorem separately.

## 1. Proposed statement and scope of this check

The proposed extension treats an essential separating simple closed curve `c` on a closed oriented genus-at-least-two surface. With `P` its pro-Sigma completion, it asserts `X_c ≅ Z_Sigma`; for every nonzero profinite exponent at metabelian depth the power centralizer and the two indicated normalizers are `P_2'`, with `X_c` proper; for depth at least three and regular exponents they equal `X_c`.

I searched for earlier separating-curve results, read the closest primary statements and nearby proofs, and independently checked two separate endpoint refinements: dimension one in the residual-character correction, and genus one in the surface-orientation obstruction. The literature comparison must distinguish a full prosolvable completion from one fixed derived quotient. A centralizer in the former does not by itself determine the centralizer in every quotient.

## 2. Closest prior result: Boggi–Zalesskii

Boggi, M., & Zalesskii, P. (2019). *A restricted Magnus property for profinite surface groups*. Transactions of the American Mathematical Society, 371(1), 729–753. DOI <https://doi.org/10.1090/tran/7311>. Personally read copy: <https://arxiv.org/pdf/1408.5419v2>.

**Actual locators:** Definition 1.1, PDF1; examples of classes, PDF2; Definition 1.3, PDF3; Lemmas 3.1 and 3.5 with nearby proofs, PDF7–10; proof of Theorem 1.5, PDF10–11; Proposition 3.6 and its proof, PDF11. Journal pagination was not independently mapped. Direct target journal access failed; journal metadata was corroborated in primary AMS reference metadata for Lochak's article, DOI `10.1090/spmj/1815`. The downloaded arXiv PDF header identifies v2 and 28 June 2017, while its internal title date is 27 March 2021; both observations are retained, without silently harmonizing them or asserting PDF identity with the journal.

### Exact mathematical scope

Let `S` be a nontrivial class of finite groups closed under subgroups, quotients **and extensions**, let `Pi` be a nonabelian surface group, and let `x` be algebraically simple in its pro-S completion. Proposition 3.6 gives, for every `0 != lambda in Zhat^S`,

`N_{Pihat^S}(<x^lambda>) = N_{Pihat^S}(<x>) = <x>`.

Consequently its centralizer is also `<x>`, since that subgroup lies in the centralizer, which lies in the displayed power normalizer. Algebraically simple includes an ordinary essential separating curve. The examples explicitly include all finite solvable groups and all finite Sigma-groups. Thus full prosolvable and pro-Sigma versions are prior work, even for exponents with vanished primary components.

**Fixed derived depth is a different scope.** The class of groups of derived length at most a fixed m is not extension-closed. Therefore one cannot apply Proposition 3.6 to `P_m` merely by choosing that class. This observation does not assert that no further argument could derive a finite-depth consequence; it identifies why the literal published theorem is not the proposed statement.

### Covering construction and source proof

The proof of Theorem 1.5 uses the full mod-q abelian cover associated with `[Pi,Pi] Pi^q`. For the cofinal moduli `q >= 2`, a lift of a nonperipheral separating curve becomes nonseparating. This precise construction requires credit in any new proof using it. The finite-derived use of the lift and the metabelian centralizer calculation still require their own arguments.

The nearby normalizer proof passes to nodal orbifold quotients obtained by imposing a finite order on the curve, uses the intersection/normalizer properties of their decomposition groups, and then passes to the inverse limit. Although the displayed finite-stage proof writes an integer exponent, the stated profinite exponent scope is supported by replacing it at each level by its residue. For a fixed nonzero primary component, moduli divisible by a sufficiently large power of that prime form a cofinal family on which the image power is nontrivial; the decomposition-group argument applies there. This is a clarification of the stated proof, not a new claim of a false source theorem. The source's deeper general profinite-tree and cohomological inputs were not recursively re-proved in this scoped comparison.

Suggested context, checked for accuracy:

> Boggi and Zalesskii prove cyclic power normalizers for algebraically simple curves, including separating curves, in pro-S surface groups for extension-closed classes S, in particular full prosolvable completions. Their proof of Theorem 1.5 uses abelian covers to make separating lifts nonseparating. The results here concern each fixed derived quotient, where that pro-S theorem does not apply directly and the metabelian centralizer is larger.

The text in this block is proposed new wording, not a quotation from the source.

## 3. Collas–Philip–Yamaguchi context

Collas, B., Philip, S., & Yamaguchi, N. (2026). *Anabelian geometry for Deligne–Mumford curves*. arXiv:2605.02577v1. Primary landing <https://arxiv.org/abs/2605.02577>; PDF <https://arxiv.org/pdf/2605.02577v1>. The opened landing shows v1 submitted 4 May 2026; no later version was shown there.

I personally read §2.3.4, Proposition 2.21, Lemma 2.22, Proposition 2.23 and its proof, PDF15–16, together with the introductory description. These passages were also independently identified by the manuscript referee, whose separately recorded reading was of the primary HTML. My PDF check is direct, not an inherited claim.

Proposition 2.21 gives slimness of a hyperbolic profinite F-group itself. Proposition 2.23 gives centre-freeness of its m-step quotient when `m >= m(Delta)+2`, with `m(Delta)` defined by a torsion-free open normal subgroup containing the specified derived layer. In the torsion-free closed-surface case `m(Delta)=0`, so the conclusion applies for `m>=2`. The proof uses the cover/derived-quotient identification and the absence of invariants in the final derived layer. Neither cited proposition calculates separating-curve centralizers or establishes slimness of every finite-derived quotient. This is relevant prior context, not a substitute input for the proposed theorem.

## 4. Additional primary scope comparisons

**Jaikin-Zapirain–Morales.** *Prosolvable rigidity of surface groups*, Selecta Mathematica (2025), 31, Article 86, DOI <https://doi.org/10.1007/s00029-025-01082-1>. The journal landing and PDF were opened; publication date 18 September 2025. I read Theorems A–D and the introductory method discussion, PDF1–5. Theorem C recognizes a discrete surface group from the relevant finite quotient data under cohomological-dimension and second-L2-Betti hypotheses; Theorem D concerns measure equivalence of surface words in all finite solvable groups. These are geometric prosolvable results, but not a fixed-derived separating-curve centralizer formula. Their full proofs were not audited and are not used in paper 07. The arXiv landing separately shows 2312.12293v2, 1 March 2024; no identity with the later journal PDF is assumed.

**Wang–Xu.** *Profinite rigidity of simple closed curves in surface groups*, arXiv:2607.16147v1. The primary PDF was downloaded from the unversioned arXiv PDF URL and inspected; its header says v1/17 July 2026 and internal date 20 July 2026. Direct landing/HTML opens failed, so a complete current version-history verification is not claimed. I read the stated scope and the centralizer discussion, especially Proposition 4.2, Lemma 4.4, Corollary 4.5 and Lemma 4.6, PDF7–9, and the pro-p comparison in §8, PDF21–23. The integer-power centralizer in the full profinite completion is recovered from hereditary conjugacy separability, with Minasyan explicitly credited. The broader paper concerns rigidity under all finite quotients and pro-p flexibility. It does not supply the proposed fixed-derived formula. It is recorded as a scope-comparison work, not a necessary new manuscript citation or a fully certified theorem input.

## 5. Independent endpoint check: residual character in dimension one

**PASS.** The correction extends from `d>=2` to `d>=1`. In dimension one, no cyclotomicity hypothesis is needed.

For a profinite p-Poincare-duality group G of dimension one with dualizing orientation delta, put `chi=delta^(-1)` and `H=ker(chi mod p)`. The open subgroup H has the restricted dualizing orientation. The top-degree identification of Quadrelli–Weigel (2020), §5.1, equation (5.1), printed p.1900, gives

`H^1_cts(H,Z_p) ≅ Z_p/I_H`,

where `I_H` is generated by `chi(h)-1` and lies in `p Z_p`. The quotient is nonzero. On the other hand,

`H^1_cts(H,Z_p) = Hom_cts(H,Z_p)`

is torsion-free: multiplication by p is injective pointwise. This equality is also explicitly recorded in that source at equation (2.3), printed p.1886. Thus `I_H=0`, so chi is trivial on H and its image embeds in `F_p^times`. The same finite-order conclusion and the pro-p/p=2 specializations follow. Since `theta^(d-1)=1` when d=1, theta drops out entirely.

**Citation precision:** Proposition 2.1 of that source is stated for cohomological degree at least one. Do not apply it at degree zero. The direct continuous-Hom argument supplies exactly the missing endpoint. The original source PDF and the prior scope-correction record remain unchanged.

## 6. Independent endpoint check: the genus-one orientation obstruction

**PASS.** The explicit surface-relation proof applies to `g>=1`, with the same prime-set and infinite-image assumptions. The genus-one case is a torus, and its finite connected covers are tori. After passing to the open kernel of theta modulo ell^2, the image remains infinite. If s is the minimum valuation of a nonzero character difference, the two handle generators give coefficients alpha,beta not both zero modulo ell. The single relation `[a,b]=1` forces the reduction of any lifted crossed homomorphism to satisfy

`-beta*u + alpha*v = 0`.

Every pair `(u,v)` is a continuous mod-ell homomorphism, since the abelianization is `Z_Sigma^2`. A pair violating that nonzero linear condition cannot lift; mod-ell coboundaries vanish. This proves failure of formal Hilbert 90 exactly as in higher genus. No second handle, negative Euler characteristic or centre-freeness is used in this argument.

The extension is only of the orientation-obstruction proposition. It does not change the genus-at-least-two hypothesis of the closed-surface slimness/centralizer theorem. The valid Demushkin pro-ell precedent already includes the corresponding pro-ell torus case.

## 7. Search coverage and bounded conclusion

Both available indexes were used, with current-year restrictions for recent results and unrestricted older queries. Search terms included separating/nonperipheral/simple curve, centralizer/centraliser, normalizer, metabelian surface, fixed/finite derived quotient, prosolvable/prosoluble completion, inertia, nodal curve, vanishing cycle, partial products of commutators, and algebraically simple/Magnus. Primary arXiv, journal, author and indexed Hexagon routes were followed. Native Hexagon access remained unavailable from the earlier bounded audit; no exhaustive native search is claimed.

Queries returned additional work on mapping-class and Dehn-twist centralizers, surface braid groups, metabelian products of abelian groups, and homology of lifts in solvable covers. These have different ambient groups or conclusions and were not promoted to checked theorem inputs. No AI-generated secondary review was used as mathematical evidence.

**Bounded outcome:** the inspected primary works establish prior full-prosolvable/pro-Sigma power-normalizer results and the exact abelian-cover method, plus nearby centre-freeness and geometric reconstruction results. I did not locate the proposed separating-curve classification at every fixed derived depth in the sources or returned leads. This is not a proof of absolute priority. The manuscript should credit the prior full-completion theorem and method explicitly, then state the fixed-depth and exponent claims precisely. Acceptance of the new theorem's proof remains a separate gate.

## 8. Suggested bibliography entries

```latex
\bibitem[Boggi and Zalesskii(2019)]{BoggiZalesskii}
M.~Boggi and P.~Zalesskii,
\emph{A restricted Magnus property for profinite surface groups},
Trans.~Amer.~Math.~Soc. \textbf{371}(1) (2019), 729--753.
Proposition~3.6 and the proof of Theorem~1.5 in
\url{https://arxiv.org/abs/1408.5419v2}.
\url{https://doi.org/10.1090/tran/7311}.

\bibitem[Collas et~al.(2026)]{CollasPhilipYamaguchi}
B.~Collas, S.~Philip and N.~Yamaguchi,
\emph{Anabelian geometry for Deligne--Mumford curves},
arXiv:2605.02577v1 (2026), Propositions~2.21 and~2.23.
\url{https://arxiv.org/abs/2605.02577v1}.
```

Exact current PDF byte provenance, primary URLs, observed version dates, failed access routes and direct-versus-inherited inspection are in `SEPARATING_CURVE_SOURCE_PROVENANCE.json`. External PDFs remain under `/tmp/audit_geometry_inputs/sources`, outside deliverables.

Completed scoped check at 2026-12-07T00:33:17.929595+00:00.

<!-- EXTENSION_FINAL_APPEND_BEGIN -->
## 9. Earlier method source and a false intermediate count

Boggi, M. (2014). *Galois coverings of moduli spaces of curves and loci of curves with symmetry*. Geometriae Dedicata, 168, 113–142. https://doi.org/10.1007/s10711-012-9821-2. The publisher records online publication on 12 January 2013 and the February 2014 issue. The current arXiv landing records v4, 18 January 2013; the served PDF has internal date 23 October 2018. These are separate observed dates. The exact statement and proof were read at **Lemma 3.10, physical PDF p.14** in https://arxiv.org/pdf/1111.2372v4; the versioned PDF is hashed in the addendum manifest. Publisher journal page mapping is not asserted.

Boggi and Zalesskii themselves cite this lemma in the proof of Theorem 1.5. In the closed case it supplies the full mod-q abelian-cover construction that makes separating lifts nonseparating. This earlier credit is now explicit in the manuscript. The general statement also excludes cut pairs for lifts of admissible systems; only the closed one-curve case is needed here.

**External mathematical source finding.** The final paragraph of the printed proof asserts that any adjacent pair of lifted dual-graph vertices is joined by at least two edges. This is false. For a genus-two closed surface, a genus-one/genus-one separating curve, and q=2, the graph is K_{4,4}: its sixteen opposite vertex pairs each have exactly one edge. The independent coset checker reached the same count from its separately prepared definitions. This finding concerns a step of the source proof, not a false manuscript theorem. A blanket acceptance of that printed counting proof would be incorrect.

**Complete corrected proof for the input actually used.** Write the deck group as A=A_h×A_k, where |A_h|=q^(2h), |A_k|=q^(2k), h,k≥1. Components over the first cut surface are cosets A/A_h, and components over the other are A/A_k. The separating curve has zero abelian monodromy, so every lift has degree one. Its lifts are indexed by A; the lift indexed by (s,t) joins vertex t to vertex s. Thus the graph is exactly K_{q^(2h),q^(2k)}, with one edge for each opposite pair. Each part has at least four vertices. For an edge uv choose three different vertices on the u side other than u and three on the v side other than v; the direct edge and the three corresponding length-three paths are pairwise edge-disjoint. Consequently every pair of adjacent vertices remains connected after deletion of any two edges, and therefore the whole connected graph remains connected. In particular one lift is nonseparating; two lifts do not form a cut pair. The manuscript's Lemma “The dual graph of the abelian cover” gives the necessary no-bridge argument directly and does not inherit the false multiplicity assertion.

This repairs exactly the closed one-curve source input. No acceptance of the source's full punctured reduction or arbitrary admissible-system proof is needed for the paper and none is implied. The source's correct conclusion cannot rescue an invalid intermediate count without an additional argument.

Suggested earlier-method bibliography key: `BoggiCover`. The accurate title uses *coverings* and singular *symmetry* as on the primary publisher page; the BZ reference entry slightly varies those words.

## 10. Final integrated citation/scope acceptance

The earlier frozen c54 report remains unchanged. A targeted examination of candidate d6c41adfe410a2f06af21053eeb2f9847ea81ef5639b75ee4bc6c0d33098423a accepted the BZ/CPY scope and endpoint changes while recommending the earlier Boggi credit. The subsequent candidate below incorporates that refinement and the two precise scope phrases “each of these abelian covers” and “nonseparating metabelian theorem”.

**Result: PASS for manuscript SHA-256 `3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150`, 63819 bytes.** The final check read the new title/abstract and attribution passages, new bibliography entries, the full-completion versus fixed-depth distinction, nonzero versus regular exponent conditions, the explicit separating-cover lemma/proof, the dimension-one residual-character proof, the genus-one orientation proof and the revised further-question scope. The BZ result includes every nonzero profinite exponent but requires an extension-closed class; CPY's finite-derived conclusion is centre-freeness, which is not presented as the stronger centralizer/slimness assertion. Boggi's earlier method is credited without relying on its false multiplicity claim. The d=1 proof uses the direct Hom argument rather than applying QW Proposition 2.1 outside its degree range.

This is a targeted source and changed-proof check after author-proof disclosure. It is not the independent statement-only reproof, a whole-paper formal proof, or a computational replay. No manuscript edit was made by this worker. The separate theorem and replay gates remain owned by the root and protected referee/independent workers.

## 11. Register and search conclusion

The global register appends five personally opened primary works: Boggi's earlier cover construction, Boggi–Zalesskii, Collas–Philip–Yamaguchi, Jaikin-Zapirain–Morales and Wang–Xu. The last two are scope comparisons, not theorem inputs or full-paper proof certifications. All previous entries are preserved. Native Hexagon search remained unavailable; current-version history for BZ and Wang–Xu was not fully recoverable from their landing routes, and the precise served PDFs and internal dates are retained instead. No unqualified novelty claim is made. The fixed-derived separating classification was not located within the documented queries and primary locators. The source count defect is explicitly distinguished from the conclusion required and independently proved in the manuscript.
<!-- EXTENSION_FINAL_APPEND_END -->

Final scoped record update: 2026-12-07T00:41:44.144931+00:00.
