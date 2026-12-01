# Frozen status and continuation of the independent reconstruction

## Disposition

**The full nonabelian statement was neither proved nor refuted before the target-matching exposure described below.** The independent mathematical attempt is now frozen. The accompanying reconstruction is an earlier frozen draft; this report preserves the subsequent reasoning completed before the decisive exposure and records the final provenance boundary.

Model metadata requested for this audit: **GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; 30 November 2026.**

The claim remains exactly the geometrically prime-to-p claim with the entire constant-field Galois group retained. Every finite extension is considered separately. Nothing in this report asserts section surjectivity.

The worker did not read the original attachment, any pre-existing manuscript/source/audit in the workspace, or another worker's reconstruction. Only its own new files and independently obtained primary literature were opened. This run nevertheless cannot be certified as unexposed: three search-result incidents occurred, the last containing substantial target-matching mathematical claims. No forbidden result page was opened or downloaded. Mathematical derivation stopped immediately after the last incident. The files that already existed were hashed at **2026-11-30T07:22:48.050125+00:00**, before this editorial completion.

## 1. What was independently established

The earlier reconstruction contains the full arguments for the following results.

1. Equality of full point-section classes forces the point difference in the Jacobian to be p-primary torsion. The reverse implication was established only for the abelian quotient.
2. Hence injectivity holds whenever no nonzero p-primary torsion element of the relevant rational Jacobian is a difference of two rational points. A geometric p-rank-zero Jacobian is a sufficient case over every finite extension.
3. The smooth projective Artin--Schreier genus-two curve over F2 defined by
   \[
   y^2+y=x+1/x+1/(x+1)
   \]
   has three rational points whose pairwise differences have order two. Its prime-to-two abelian point-section map is therefore noninjective. A finite-field computation independently checked its F2 and F4 point counts and the resulting order-four rational Jacobian. **No equality in the full nonabelian quotient was established.**
4. Triviality of geometric centralizers of open point-section images yields injectivity of restriction of section classes to finite constant extensions. This does not imply injectivity of the map from points.
5. The assertion over every finite extension is equivalent to emptiness of the exceptional commensurability locus in the universal pro-prime-to-p cover.
6. A hypothetical equal pair lifts compatibly to rational point pairs in every admissible section neighborhood; their differences remain p-primary in every covering Jacobian. Here admissibility means prime-to-p geometric Galois closure, not merely prime-to-p degree.
7. The full-fibre exactness statement for the two-point configuration space would be a sufficient route to separation. It was not proved in this attempt.

Saïdi and Tamagawa's published results were checked for their exact strength: finiteness of the exceptional locus is not its emptiness. The historical unresolved remark is published Remark 3.14, pp. 177--178; it is Remark 3.13, pp. 33--34, in arXiv:0801.1452v2. The reconstruction did not infer present-day unresolvedness merely from that historical remark.

## 2. Configuration-space continuation before the decisive exposure

The parent requested a serious attempt to cross the configuration-space gate rather than ending with the historical remark. The following continuation was completed while the reconstruction remained unfrozen.

### 2.1. The exact sufficient statement

Put \(U=C\times C-\operatorname{diag}(C)\), with projections \(q_1,q_2\). Let all groups denoted by \(\Delta\) be the full maximal geometric pro-prime-to-p groups. The desired sufficient sequence is
\[
1\longrightarrow\Delta_{C_{\bar k}-\{x\}}
\longrightarrow\Delta_U\longrightarrow\Delta_C\longrightarrow1.
\tag{2.1}
\]
The same arithmetic construction retains all of \(G_k\). If (2.1) holds, the full inverse image of a point-section subgroup \(D_x\subset\Pi_C\) under the first projection identifies with \(\Pi_{C-\{x\}}\). If \(D_x=D_y\), the same subgroup consequently identifies with both punctured-curve arithmetic groups. The second projection makes the resulting isomorphism compatible with their maps to \(\Pi_C\). The prime-to-p anabelian isomorphism theorem then gives an isomorphism of punctured curves. On proper completions its induced outer map is the identity of \(\Pi_C\), so the proper-curve isomorphism theorem forces its completion to be the identity of C. Its missing points therefore coincide.

This is a **conditional proof**, with (2.1) explicitly assumed. Neither (2.1) nor the later monodromy condition is asserted to be necessary for point separation itself.

### 2.2. Pro-C congruence topology isolates the gate

The independently found paper by Boggi treats the topology that a pro-C congruence completion of a mapping class group induces on its point-pushing surface subgroup. Its completion is not to be silently identified with the intrinsic pro-C surface-group completion. Proposition 2.4, Corollary 4.7, Proposition 4.9 and Remark 4.11 of the opened version distinguish these constructions and relate their coincidence to left exactness of configuration-space completion. The unrestricted finite-group class and a single-prime class receive special treatment. These statements did not give the required assertion for the class of all finite groups of order prime to a specified p (Boggi, 2020; opened arXiv:1804.06322v1, §§2.1--2.4 and 4.4--4.5, especially pp. 17--19).

This supplies a precise sufficient-route obstruction, not a proof that the target theorem is false, not a proof that (2.1) fails in this case, and not a claim that every possible point-separation proof must solve the same topology problem.

### 2.3. Why centre-freeness alone does not resolve it

A general completion argument works when the target automorphism group belongs to the allowed category. For a finitely generated centre-free profinite group A, the map from A to its inner automorphism group is an isomorphism onto a closed subgroup of \(\operatorname{Aut}(A)\). For unrestricted profinite completion, automorphism groups and finite monodromy quotients remain in the profinite category. For restricted pro-C completion, the finite automorphism groups of finite C-groups need not belong to C. Therefore the same formal argument cannot simply be repeated.

The following diagnostic was constructed before the exposure. Let \(N=F(a,b)\), and let an element t of order two act by \(a\mapsto a^{-1}\), \(b\mapsto b^{-1}\). Then
\[
E=N\rtimes\langle t\rangle
\]
has trivial maximal odd-order quotient: every homomorphism to a finite odd-order group kills t, and its relations then make the images of a and b have order dividing two. But the free pro-odd completion of N is nontrivial and centre-free. Thus centre-freeness of the completed kernel does not imply left exactness of arbitrary restricted completion.

The published paper *Surface bundles and the section conjecture* was also opened. Its Proposition 4.2.1 contains a prime-to-p exactness assertion for a Birman sequence and invokes Anderson's Proposition 3 and centre-freeness (Li et al., 2023; opened arXiv:2010.07331v3, p. 13). The present worker did not establish that its intended completion convention supplies (2.1). The displayed justification was therefore not accepted as resolving the gate. Attempts to open Anderson's 1974 paper at its publisher were blocked; the worker did not invent or quote an unexamined version of its Proposition 3. Anderson's different 1975 paper was independently opened but did not supply that missing checked theorem.

A stronger diagnostic involving odd-order completions of perfect mapping class groups was considered and reported to the parent. It was not promoted to a proof dependency: the required primary results about perfectness and odd-order finite groups were not independently opened during this run. This report makes no blanket claim of an error in the authors' intended relative-completion convention.

### 2.4. Relative completion does not erase the sufficient-route issue

In a group extension with centre-free completed fibre A, retaining the full profinite base permits one to keep track of the outer action through \(\operatorname{Out}(A)\). Descending the base to a prescribed restricted quotient requires the outer action to annihilate the kernel of that quotient. This condition is a genuine extra assertion.

There is a particularly direct universality test in the present setting. Suppose one proposes an arithmetic quotient E of \(\pi_1(U)\), mapping to \(\Pi_C\), whose full fibre is \(\Delta_{C_{\bar k}-\{x\}}\). Its geometric kernel would fit into an extension
\[
1\to\Delta_{C_{\bar k}-\{x\}}\to E_{\bar k}\to\Delta_C\to1.
\]
Both end groups are pro-prime-to-p; that class is closed under extensions. Hence \(E_{\bar k}\) is pro-prime-to-p, and E factors through the maximal geometrically prime-to-p quotient \(\Pi_U\). Injectivity of the full fibre into E would already imply the missing injectivity into \(\Pi_U\). Changing the relative-completion packaging therefore does not, by itself, settle the sufficient sequence (2.1).

The recent institutional Hoshi--Sawada--Tsujimura configuration preprint was screened because its search result mentioned a new homotopy exact sequence. The displayed sequence preserves the full tame base and uses a relative quotient. Its current publication listing identified it as a preprint. It was not used as a published proof dependency, and no claim was made that its relative sequence is (2.1).

## 3. Independent return to the arithmetic point-separation problem

After the parent explicitly distinguished a sufficient configuration theorem from the main target and requested another route, the following investigations were pursued. They were unfinished at the decisive exposure. These paragraphs preserve their pre-exposure content; they are not new post-exposure mathematical deductions.

### 3.1. Norms, Prym varieties, and persistence of p-primary differences

For a compatible equal pair \((x_Y,y_Y)\) in an admissible cover, write
\[
a_Y=[x_Y-y_Y]\in J_Y(k)[p^\infty].
\]
Norms send these elements to the corresponding lower-level differences. This gives a compatible system of finite p-primary classes, but no uniform exponent bound. The norm kernel can contain new p-primary classes; splitting norms by pullback when the degree is prime to p does not eliminate those Prym contributions.

The worker considered the particularly explicit abelian covers obtained by pulling back a prime-to-p multiplication isogeny of \(J_C\) along the Abel--Jacobi embedding. In the ambient Jacobian a p-primary difference has a unique p-primary division by an integer prime to p. That observation controls the image of a candidate lifted difference in \(J_C\), but does not control its component in the Jacobian of the covering curve. It therefore does not prove that some cover breaks the equality.

A p-power principal point difference gives a function with a single zero and pole, and its logarithmic differential is regular. The norm relation controls the trace of that differential. Again, the p-power exponent and the new differentials in the covering Jacobian remain uncontrolled. No contradiction with genus or gonality was obtained.

### 3.2. Frobenius classes and induced characters

The point-separation question can be phrased as whether two distinct rational points can have geometrically conjugate Frobenius elements in every finite geometric prime-to-p quotient. Passing to rank-one characters on admissible covers is a natural way to test such classes. But existence of a character on a cover that separates the chosen lifted points is precisely what the persistent p-primary obstruction prevents the elementary Kummer argument from proving.

Chebotarev controls the distribution of Frobenius classes among closed points. It does not assert that two particular points never share a class in every quotient under consideration. No stronger individual-separation theorem was recovered from the opened primary sources.

### 3.3. A fixed-point/cohomology attempt

The worker investigated whether a common point section could be excluded by a Lefschetz or Smith-theoretic argument on the universal pro-prime-to-p cover. Prime-to-p étale covers can kill positive-degree cohomology with finite coefficients in a direct limit. It is tempting to conclude that a lift of Frobenius has precisely one fixed geometric point.

That conclusion was not justified. The finite-type Lefschetz formula uses compactly supported cohomology, and the required interchange with an infinite inverse limit of covers was not proved. Fixed points of finite covers need not lift to fixed points at every later level. Ordinary cohomological acyclicity of the limiting cover consequently does not yield the required fixed-point count without a separate continuity/finiteness theorem. No applicable published theorem was opened that supplied those hypotheses in this situation.

This attempted route was recorded as a possible investigation, not as a theorem or a proof sketch with the missing limit step suppressed.

### 3.4. Morphism rigidity does not immediately cover constant maps

The published Achinger--Stix paper on topological rigidity was independently located. Its opened abstract explicitly concerns nonconstant maps and quasi-affine targets. The proposed point maps \(\operatorname{Spec}k\to C\), or constant self-maps obtained from them, do not satisfy those stated hypotheses (Achinger & Stix, 2024). It was therefore screened out as a direct implication. Its full PDF was downloaded but no further theorem from it was used before the stop.

## 4. Decisive exposure and stopping boundary

The final research search explicitly contained negative terms excluding huggingface.co, archive.org, wcook04.github.io and ourbigbook.com. Nevertheless, its result `turn961558908search0` displayed the forbidden Hugging Face dataset at:

https://huggingface.co/datasets/KokunoYumeto/grothendieck-programme-algebraic-geometry/viewer

The displayed excerpt was directly relevant: it contained ANABELIAN_149_PUSH claims about geometrically prime-to-p point-section injectivity, labels A.C2.1, A.C2.3, A.C2.4, A.7, A.8, A.19, A.20, A.23, A.24, A.25 and A.29h, special characteristic-two equations, hyperelliptic and cyclic-cover inductions, elliptic-quotient constructions, and a degree-13 cover description. It also displayed model/check metadata and an unresolved-case remark. The complete visible text remains identifiable in that exact tool result; it is not recopied into this audit or treated as evidence. The page was not opened or downloaded. The parent was told immediately.

The same result set displayed `turn961558908search3`, a Trough/OpenAI-math roadmap snippet concerning Bogomolov--Pop reconstruction. That page also was not opened or used.

Because the Hugging Face excerpt materially matches the target problem, this worker cannot continue claiming an independent blind mathematical derivation after that point. No new mathematical inference was made from the displayed claims. Subsequent work consisted only of preserving the already completed attempt, auditing provenance, collecting hashes from already downloaded sources, and preparing the frozen manifest.

The earlier two incidents were: the Plectis Atlas characteristic-zero excerpt recorded in the first pre-exposure file, and the unrelated OurBigBook/Codex elliptic-reduction snippet recorded in the configuration checkpoint. Those incidents are retained rather than erased from the chronology.

## 5. Final scope

The main residual problem at the stopping boundary was still to exclude a Frobenius-invariant nonabelian prime-to-p path between two distinct geometric points. The cover/Jacobian, configuration, wild-automorphism, character, and fixed-point approaches did not do so.

This worker supplies an **independent reconstruction attempt with explicit exposure limitations**, not an independent proof certificate and not a counterexample. The historical almost-injectivity theorem was not strengthened to full injectivity. The explicit characteristic-two example was used solely to refute a possible abelian shortcut. The sufficient full-fibre exactness problem was not conflated with a necessary condition for the target.

## References added in this continuation

Achinger, P., & Stix, J. (2024). Topological rigidity of maps in positive characteristic and anabelian geometry. *Proceedings of the American Mathematical Society, 152*(10), 4171--4186. https://doi.org/10.1090/proc/16858. Opened version: arXiv:2310.11591v1, 17 October 2023; abstract and bibliographic record screened.

Anderson, M. P. (1974). Exactness properties of profinite completion functors. *Topology, 13*(3), 229--239. https://doi.org/10.1016/0040-9383(74)90016-0. Bibliography verified; publisher full text inaccessible; no unexamined proposition used.

Anderson, M. P. (1975). Some finiteness properties of the fundamental group of a smooth variety. *Compositio Mathematica, 31*(3), 303--308. https://www.numdam.org/item/CM_1975__31_3_303_0/. Opened and screened; distinct from the inaccessible 1974 paper.

Boggi, M. (2020). Congruence topologies on the mapping class group. *Journal of Algebra, 546*, 518--552. https://doi.org/10.1016/j.jalgebra.2019.11.004. Opened PDF carries arXiv:1804.06322v1, 17 April 2018, and a document date of 12 July 2021; those distinct dates are preserved in the metadata.

Li, W., Litt, D., Salter, N., & Srinivasan, P. (2023). Surface bundles and the section conjecture. *Mathematische Annalen, 386*, 877--942. https://doi.org/10.1007/s00208-022-02421-9. Opened version: arXiv:2010.07331v3, 31 May 2023, especially Proposition 4.2.1, p. 13. Publisher metadata gives first online publication on 6 July 2022.

Hoshi, Y., Sawada, K., & Tsujimura, S. (2024; revised institutional manuscript). *The anabelian geometry of configuration spaces of hyperbolic curves in positive characteristic* (RIMS Preprint 1984). Publication status screened as preprint; not used as a published proof dependency. The opened revised PDF has 47 pages and PDF creation metadata of 1 June 2026.
