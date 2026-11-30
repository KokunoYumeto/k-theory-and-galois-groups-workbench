# Fundamental-group research notes

Started 2026-11-27. These are research records, not claims that the principal question is settled.

## Sources and initial gate

Read the ledger README and relevant entries, the entire previous boundary proof, AHLS Section 2.6, the transcriptions of scans 61 and 66, and the relevant portions of the large unresolved-gates file. The question remains the original-boundary quotient Q(X,Y), not the all-valuation tame quotient. The directly checked local-to-global criterion is: finite exceptional wild inertia images on one normal projective modification imply finite generation.

## Approaches under examination

1. A projective modification preserving a quasi-projective neighborhood of the whole boundary gives the established positive case. It cannot be applied separately at finitely many omitted points: after pullback, other omitted points can become exceptional boundary divisors. The fact that every individual point has an affine neighborhood does not supply one common affine or quasi-projective neighborhood of an arbitrary finite set.
2. A projective alteration or hyperplane section meets exceptional boundary divisors in general. Its image need not be a curve lying in the original open. The missing tame/wild control is exactly the requested gate, not a technical choice of sufficiently general hyperplane.
3. Known results on strongly F-regular singularities are being checked as a genuine nonprojective positive scope. They do not yet control arbitrary singularities.

## Historical provenance

The attached AHLS source, Theorem 2.6.1 and its following corollary, explicitly credits Orgogozo (2003), Theorem 4.11, for earlier prime-to-p finite generation. Thus scan 61 is a known theorem independently of this task.

## Exact problem and the two meanings of tameness

For normal connected proper X and closed Y, let U=X−Y. The group Q(X,Y) kills only wild inertia at codimension-one points of X lying in Y. The map Q(X,Y)→π₁ᵗ(U/k) generally has nontrivial kernel. If Y has codimension at least two, Q(X,Y)=π₁(U). In particular, applying the AHLS theorem directly to π₁ᵗ(U/k) does not decide either remaining assertion.

The two unresolved assertions are:

1. For integral proper Z over an algebraically closed field of positive characteristic and codim(Y,Z)≥2, π₁(Z−Y) is topologically finitely generated.
2. For normal connected proper X and arbitrary proper closed Y, Q(X,Y) is topologically finitely generated.

The finite-exceptional-wild criterion is sufficient for both. It is not an equivalence: no argument here shows that finite generation forces finiteness of those inertia images, or that an infinite image disproves finite generation. A projective example with nontrivial finite wild inertia after blowing up is in the paper precisely to keep this distinction visible.

## Whole proofs rechecked and entered in the paper

The projective proof uses one complete-intersection curve fixed independently of the cover. At a boundary intersection its strict local structure is one smooth branch; the Kummer pullback and purity make the normalized covering curve regular. Connectedness of the inverse image of the linear space then makes its open part connected. The source of the resulting surjection is the tame group of the same curve. The correction in the Esnault–Kindler erratum is essential: an arbitrary transverse curve cannot replace an ample complete intersection.

For the quasi-projective-neighborhood criterion, Raynaud's relative Chow lemma is used with the entire neighborhood. Normalization preserves the isomorphism there. Thus boundary valuations are unchanged. Birational surjectivity follows by preserving the generic connectedness of finite étale covers. In the nonnormal codimension-two variant, the finite normalization of the irreducible components and SGA 1 IX Corollary 5.2 give proper descent. In the first author draft, the convenient sentence about deletion of one point omitted the dimension hypothesis; it now explicitly requires dimension at least two. This was a correction of the new prose, not a counterexample to the old theorem.

For finite wild inertia images, choose one open normal subgroup H avoiding every nonidentity element of the finitely many finite images. Normalize the projective modification in the corresponding finite cover. The map of its open fundamental group onto H kills all boundary wild inertia: for compatible valuations, P_w=P_v∩G_L. The source then factors through a projective original-boundary quotient. Nothing in this argument assumes that finite normal generation implies finite generation.

The diagonal translation example works for every prime p: F_p acts on P¹×P¹ with unique fixed point (∞,∞). Its punctured source is simply connected by purity, so the punctured quotient has group C_p. On the blowup chart v=ut, translation is u↦u/(1+au), t↦t(1+au)/(1+aut), which acts trivially on the exceptional residue field. Its inertia is all C_p, including in cases where residue inseparability rather than the ramification index detects wildness. The valuation-tame group is consequently trivial.

The separate deletion-kernel counterexample is the already registered affine complex quotient surface Spec C[a,b,c,(a+1)⁻¹]/(ac−b²). The open group is the profinite completion of C₂*Z; the compactification group in this affine example is Ẑ; the kernel maps onto (C₂)^m for every m through the wreath product (C₂)^m⋊C_m. This does not supply a counterexample to either proper full-group assertion.

Strongly F-regular proper varieties are excluded from any new counterexample by Bhatt–Carvajal-Rojas–Graf–Schwede–Tucker, Corollary 4.2. Their finite quasi-étale cover need not be étale over an arbitrarily chosen open. Accordingly the final descent in the paper is finite proper descent, not a finite-index argument. This specialization is already present in the prior ledger; no new scope is claimed.

## Earlier stronger scopes that must not be rediscovered

The ledger and source statements were searched for projectivity, quasi-projectivity, wild inertia, punctured spectra, cohomology, crowns, defining characteristic, alternating groups, toric modifications, and finite local groups. The existing material already includes rank-linear H¹ bounds in all coefficient fields, smallness and all-open pronilpotent finite generation, the stated prosolvable surface result, defining-characteristic quadratic representation bounds, several crown-counting reductions, complete toric varieties through codimension-one projective models, normal-crossing or one-curve local cases, and the explicitly analyzed nonprojective surface families. These are not new results here. Only the scopes actually used in the paper were rechecked in full and logged as used-and-rechecked; merely encountering an indexed theorem is not a check of its proof.

The remaining group-theoretic obstruction is substantive. Linear bounds for H¹ of every simple finite module control abelian chief factors but do not control arbitrarily many equivalent nonabelian simple factors. Smallness gives finiteness separately for each finite target, without the polynomial-in-order bound required uniformly over targets. An infinite product of alternating powers with rapidly growing multiplicities is a group-theoretic warning, not a group realized by the geometry in this task.

## Principal alternatives attacked

### A. Preserving the boundary under Chow modifications

An affine neighborhood of each individual point does not yield one quasi-projective neighborhood of a finite set. Applying the single-point argument successively fails because the modification chosen to preserve one point can create boundary divisors over another. The finite-normalization descent argument does not repair this: a finite surjective projective cover of a proper normal variety would impose a strong projectivity condition, so it cannot simply be assumed.

The earlier explicit blowup-of-a-line example was read: a hyperplane or complete-intersection section upstairs can be forced to meet the exceptional divisor, even though its image is a codimension-two subset downstairs. Thus the needed curve is not obtained merely by making the hyperplanes general. Curves movable in the open would require a numerical class avoiding the exceptional boundary, and such a class is not provided on a general nonprojective compactification.

### B. Alteration and resolution

A regular projective alteration gives a finite-type scheme with finitely generated tame group. Its inverse image of Y generally contains divisors, however. Full étale covers pulled back from U may remain wildly ramified there. The original-boundary quotient on the alteration only receives the desired group after that ramification has been controlled. Replacing a modification by an alteration therefore returns to the same missing hypothesis.

For surfaces one can work on a smooth projective resolution and a negative-definite exceptional divisor. A single exceptional curve or an already covered formal-retraction situation belongs to the old positive scope. For an arbitrary exceptional configuration, existence of a negative exceptional cycle alone does not prove that the full wild inertia image is finite. Formal cohomological estimates for cyclic covers do not automatically bound inertia inside nonsolvable towers.

### C. Specialization and spread-out

Descending to a finitely generated ground field does not allow one to infer projectivity of the generic variety from projective special fibres. An ample line bundle on a special fibre need not lift. Further, a specialization surjection from a generic fundamental group onto a special one has the wrong direction for proving finite generation of the generic group from the special group. No valid reduction of the general question to the algebraic closure of a finite field was obtained.

### D. Pro-p information and nonabelian composition factors

Trying to bound an inertia p-subgroup by passing to the cover associated to a Sylow p-subgroup changes the ambient variety with the finite quotient. The positive estimates then depend on the degree of that cover. This gives no uniform bound for the original inertia image. Known bounds on solvable quotients do not forbid large p-subgroups inside alternating or other nonabelian simple quotients.

Likewise, finite normal generation of the new ramification kernels is weaker than finite generation of the whole profinite extension. The proof of the actual finite-wild criterion avoids that issue by producing an open subgroup which is a quotient of a finitely generated projective-boundary group. No analogue was proved when the inertia images are merely finitely generated or have bounded first cohomology.

### E. Counting representations and permutation covers

The prior quadratic-rank bounds for defining-characteristic matrix representations were reconsidered against alternating groups. A natural degree-n permutation representation has rank approximately n, while log|A_n| is of order n log n. A bound exponential in n² does not supply a bound |A_n|^C with C fixed. Passing to an index-n stabilizer does not remove this discrepancy without a further uniform estimate. The residual natural alternating quotients therefore remain an honest obstruction in this approach.

Counting rank-n finite étale algebras or their vector bundles might in principle improve the quadratic estimate, because the commutative algebra structure and étaleness are additional conditions. No such factorial-scale counting theorem was proved here. Merely observing that each fixed degree gives finitely many covers is the already known smallness statement.

### F. Trying to construct a counterexample

An open set admitting a surjection of fundamental groups onto the affine-line group would immediately produce nonfinite generation. For normal proper Z and codimension-two Y, however, Hartogs gives H⁰(Z−Y,O)=H⁰(Z,O)=k, ruling out a nonconstant map to A¹. This only blocks a simple construction; it is not a proof of finite generation. The known projective wild quotient surface also fails as a counterexample because its full group is finite. Nonprojectivity without singularities fails because purity reduces to the proper group. A candidate would consequently need singularities outside the already covered finite-local-group cases and must evade the all-field cohomological restrictions.

## Literature searches and access limits

All searches and source accesses in this note occurred on 2026-11-27. The separate SOURCE_READS.tsv records exact URLs, SHA-256 values, byte sizes, and scopes for downloaded or attached primary sources. arXiv LaTeX was preferred. Browser/web opening sometimes returned DisabledError or an HTTP error; direct urllib retrieval of the public source then succeeded. Two early guessed arXiv identifiers returned unrelated papers and were discarded, never cited or used. Downloaded papers and text extractions are outside the returned project.

Queries included: fundamental group/proper/codimension/finitely generated/non-projective; punctured spectra/finite generation/singularities; wild inertia/finite generation; quasi-étale/wild inertia; étale fundamental group/proper/codimension two; local fundamental groups/positive characteristic/finite generation; and searches on arXiv, author/journal pages, and Hexagon. System 1 searches were used after routine searches gave incomplete matches. These searches located no theorem deciding the full gate; this is a report of the searches, not a claim that the literature is exhaustively classified.

A search result about Kisin concerns the image of arithmetic wild inertia in outer automorphisms of a geometric prime-to-p fundamental group. Its target and conclusion differ from the geometric exceptional inertia image in Q(X,Y), so no implication was used. Similarly, wild representation type of a category of modules is unrelated to the finite-generation question here. Search snippets from derivative course pages were not used as primary proofs.

## Further geometric alternatives after the first coordinator review

The following work was undertaken after the coordinator's first timed review. It is not itself a scheduled review and does not claim a change in either principal assertion.

### G. Complete curves inside the open

A proposed replacement for projective Lefschetz was to find finitely many proper curves inside the codimension-two open whose fundamental groups generate its full group. The general mechanism fails. The whole primary source of Schröer's *On non-projective normal surfaces* was retrieved and read. Its Picard-zero surface has a smooth codimension-two open containing no complete curves, although that open maps onto the initial positive-genus curve on fundamental groups. The elementary proof, exact source and dependency scope are recorded in `PROPER_CURVES_OBSTRUCTION.md`. This observation is not a counterexample to finite generation: the same surface is already positively covered by the indexed all-genus Schröer result, through a projective partial contraction and split formal neighborhoods.

### H. Fibrations and non-split neighborhoods

Replacing the product in the mutation construction by a non-isotrivial proper family of curves was tested as a way to leave the split formal-neighborhood case. It does not produce a new residual case while a morphism to a proper curve survives. The existing `D:surface-map-to-curve`, `D:vertical-fibration-multiplicity`, and `D:generic-fibre-generation` statements were located: they already handle this situation using the proper geometric generic fibre and bounded full base-inertia images. A rational pencil on a resolution is insufficient if exceptional curves over omitted points are horizontal.

Contracting an additional horizontal configuration can remove that fibration, but one must then establish scheme-theoretic contractibility and produce actual covers of the same fixed open. Neither step follows from the presence of a nonzero Kodaira–Spencer class. No compatible family of covers with unbounded finite-quotient generator number was constructed.

The precise residual one-curve range in the existing unresolved file was reread. The curve must have genus at least two, no full formal retraction, and negative self-intersection d with d≤2g−2. At equality, the stated torsion condition must fail; the finite-jet retraction and finite cone-cover criteria also remain relevant. The displayed proof of `D:single-curve-residue-tameness` was read: its weighted inequality forces tameness for separable residue extensions, but leaves the fierce residue case. The local fierce-small-excess construction does not by itself globalize to a quasi-étale cover of a contracted proper surface. The explicit genus-two example in the prior work already has finite exceptional wild image and therefore is not a counterexample.

### I. Why several further formal shortcuts do not yet help

A Frobenius map of the exceptional curve does not automatically extend to a finite map from a split cone neighborhood. The tangent-direction obstruction lies in a pullback of T_C tensored with powers of the conormal bundle. Both the negative tangent degree and the available conormal positivity scale under Frobenius, so one cannot erase the low-order obstruction by saying that a sufficiently high Frobenius power begins at high order. The prior finite-jet theorem starts from an actual retraction of the specified thickening; that hypothesis has not been constructed in the residual range.

Similarly, a finite cover that kills a cohomology class in O_C does not automatically kill an arbitrary negative-vector-bundle obstruction. For example, pulling the Euler extension on P¹ back along a finite cover preserves the obstruction to splitting because its negative middle summands still have no global sections. This is a warning against an unrestricted cohomology-killing assertion, not a new statement about the actual exceptional cover category.

The earlier bounded-ramification product obstruction was also read in full as a group argument. Its separate PSL₂ geometric input was not found at the indexed extracted path, so no fresh full geometric check of that construction is recorded. The uniform-different proof was reread, but its cited Abbes–Saito input was not completely re-proved in this session. These readings do not upgrade bounded ramification to finite generation.


### J. Arithmetic specialization and the missing uniform bound

The finite-field route was tested again at the level needed for a single bound on all finite quotients, rather than merely individual projective special fibres. The already indexed `E:RESEARCH_SA12:D:finite-field-surfaces` is the correct known scope: D.1 and D.2(ii) in dimension at most two over the algebraic closure of a finite field. Its complete displayed corollary proof at `paper_D.tex:86-102` was read. It uses projectivity of proper normal surfaces, then the projective-boundary theorem and finite normalization descent; this is not a new result.

The primary Fontana paper, *Sur le plongement projectif des surfaces définies sur un corps de base fini*, Compositio Mathematica 31(1) (1975), 1–22, was retrieved from Numdam. The introduction and Theorem (7), including its entire displayed proof on printed pp. 14–15, were read; those two pages were rendered to recover the formulas absent from text extraction. The preceding auxiliary divisor-construction proofs were not fully checked. The theorem confirms projectivity over a finite field. Its proof explicitly depends on construction of a globally generated divisor, trivial near the exceptional set and positive on every other curve; no bound uniform in a family is supplied by the displayed argument. The original Artin input is already indexed through the earlier corollary.

Even assuming good spreading and connected specialization of each individual finite cover, the chosen open subset of the arithmetic base can depend on that cover. To bound generators of all finite quotients by the projective-curve argument, one would need one uniform bound for the genera/punctures of suitable detecting curves on the special fibres, or a common specialization that retains the entire finite-cover category. Neither was obtained. Projectivity of each closed fibre does not by itself provide a line bundle of fixed degree on the generic fibre. A specialization surjection from the generic group onto a special group still has the wrong direction. Consequently this revisit gives no new main-gate reduction.

Queries on 2026-11-27: “Artin normal proper surface algebraic closure finite field projective theorem”, “normal complete surface over finite field projective Artin”, and the refined primary-source search for the projective embedding theorem. Routine search results were incomplete; a System 1 search located the Numdam primary paper. Downloaded PDF: 1,763,379 bytes, SHA-256 `26abde57998e844e92aa35356681e721cb67bda0e641ab8fd4a8f0895fe2f277`, https://www.numdam.org/item/CM_1975__31_1_1_0.pdf. The PDF, text extraction and page renders remain outside the returned project. No whole-paper source check is claimed.

## Current assessment

No proof or counterexample to either principal assertion has been obtained. No smaller gate is claimed. The positive criteria, examples and source corrections are useful verified material, but they do not count as movement of the proper nonprojective problem. This record does not certify any scheduled elapsed-time progress review; those are recorded by the coordinator only when the stated time has actually elapsed.
