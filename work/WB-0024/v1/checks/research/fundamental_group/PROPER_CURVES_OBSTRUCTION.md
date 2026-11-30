# A precise obstruction to a proper-curve replacement for Lefschetz

Date: 2026-11-27. Author/checker: GPT-6 Astra (ChatGPT Pro mode), agent `/root/fundamental_group`; reasoning effort not exposed.

This note records a failed general mechanism, not progress on the remaining finite-generation assertion. The observation below is an elementary consequence of a known surface construction. No priority claim is made.

## 1. Statement and proof

**Observation.** Over an uncountable algebraically closed field of positive characteristic, there is a proper normal surface S with a finite set Y such that U=S−Y is smooth, every morphism from a proper integral curve to U is constant, and π₁(U) nevertheless has an infinite quotient. Thus a fixed finite collection of proper curves inside the open cannot provide a general replacement for the projective Lefschetz proof.

Use Schröer's surface with Pic(S)=0 from Section 3 of *On non-projective normal surfaces*. Choose the initial curve C to be a smooth projective curve of positive genus, for example an elliptic curve. In the author's notation, let

X = Bl_{(b₀,c₁),(b₁,c₁),(b₂,c₂)}(P¹×C),

let Rᵢ be the strict transforms of the three vertical fibres, and let A be the strict transform of P¹×{c₁}. Schröer contracts the disjoint connected configurations R₀, R₁, and A∪R₂ to three points of a proper normal surface S, and proves Pic(S)=0. With Y those three points, the common smooth open is

U = X−(R₀∪R₁∪A∪R₂) = S−Y.

There is no complete integral curve D inside U. Indeed, its image in S is closed because D is proper and S is separated. It avoids Y and lies in the regular locus, so D is an effective Cartier divisor on all of S: it is Cartier near its support, and its ideal is the unit ideal near Y. Since Pic(S)=0, D is principal. A rational function with effective principal divisor has no codimension-one poles; normality makes it a global regular function. Properness and integrality over the algebraically closed field give H⁰(S,O_S)=k, so that function is constant and D=0, a contradiction. The image of any nonconstant morphism from a proper integral curve would be such a complete curve. All those morphisms are therefore constant.

On the other hand, the projection X→C restricts to a morphism U→C with geometrically integral generic fibre P¹_{k(C)}−{b₀,b₁,b₂}. For every connected finite étale cover C'→C, the pullback U×_C C' is connected. Its generic fibre over C' is geometrically integral; a connected component of the finite étale pullback must dominate U, and hence C', so a second component would disconnect that generic fibre. The connected-cover criterion for surjectivity of étale fundamental groups gives

π₁(U) ↠ π₁(C).

The target is infinite; its prime-to-characteristic abelian quotient already has positive rank. Thus the absence of proper curves in U cannot be dismissed as a simply connected special case.

## 2. Relation to the existing results

The ledger was searched before using the named construction. The existing entries are `E:RESEARCH_SA12:D:schroer-all-genera`, `E:RESEARCH_SA12:D:Schroer-horizontal-tame`, and `E:RESEARCH_SA12:D:schroer-elliptic`.

The exact smooth open above is already covered by the first entry. Its complete displayed proof was read in `archive/ours/RESEARCH_SA12/parts/D/paper_D.tex:2180-2254`: the formal neighborhoods of R₀ and R₁ are split line-bundle neighborhoods, and a projective partial contraction of A∪R₂ leaves only those two divisorial boundary components. The separately cited graded-cone tameness theorem is a dependency; this note does not claim a fresh full verification of all its foundations. Consequently this example is not offered as a counterexample to finite generation. It only prevents the proposed proper-curve mechanism from being universal.

The displayed horizontal-tameness and elliptic proofs at lines 2259–2472 were also read to distinguish their hypotheses from the full all-genus conclusion. The existing proper-curve fibration and geometric-generic-fibre criteria were then located at lines 3551–4388. Their conclusions are not new reductions in this run. In particular, replacing the product family by a non-isotrivial proper fibration does not by itself produce a counterexample: as long as a nonconstant morphism to a proper curve survives, the existing fibration theorem applies.

## 3. Primary source audit

Schröer, S. (1999). On non-projective normal surfaces. *Manuscripta Mathematica, 100*(3), 317–321. https://doi.org/10.1007/s002290050203. Primary arXiv source: https://arxiv.org/src/math/9911004.

The entire retrieved LaTeX source was read, including the construction of the mutations, the Picard-group calculation, and the Section 3 contraction producing Pic(S)=0. The source invokes a previously established contraction/semiampleness result; that external result's complete proof was not reread here. This is a source check with the stated external dependency, not an independent proof of Schröer's entire theorem.

Retrieval date: 2026-11-27. Compressed source: 7,055 bytes; SHA-256 `1b9f49d28efadcef46cd09b31bcd9c092fb9380a24cd905f1d7a6e51695f7545`. The retrieved source and its extraction are outside the returned project, at `fetched_fundamental_group/schroer_nonprojective_1999.src` and `.tex`. No source copy is included in the deliverable.

Searches leading to the source included “normal proper surface trivial Picard group no complete curves regular locus”, “complete normal surface trivial Picard group”, and “Schröer normal surfaces without nontrivial line bundles”. The primary arXiv source was retrieved directly after the search; derivative pages were not used as proof inputs.

## 4. Main-gate scope

The two original proper nonprojective assertions remain undecided. This note rules out one unrestricted proof mechanism and checks the scope of a known example. It does not establish a new necessary-and-sufficient criterion, prove finite exceptional wild image in general, or construct a group with unbounded finite-quotient generator number.
