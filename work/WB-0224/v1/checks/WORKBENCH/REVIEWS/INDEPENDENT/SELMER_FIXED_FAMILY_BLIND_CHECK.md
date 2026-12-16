# Paper01, Corollary 22.4: separate statement-first check

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent review_s6_123. Date: 3 December 2026.

## Exposure

The adding reviewer supplied only the finalized statement of Corollary 22.4, permanent label cor-sel-fixed-pair-finite-tests: one fixed everywhere-ordinary completed pair, the same local point sections at all finite places and the same real component, and a matching section in every arithmetic finite geometric quotient (or any cofinal family). No proof of the new corollary has been opened by this reviewer.

This reviewer had already read the earlier Paper01 body and the primary Harari–Stix interfaces during the completed 63-statement/86-page review. This is therefore a new independent reconstruction of the added corollary from its statement and known external descent inputs, not an unexposed whole-paper review. The later scratch refinements mentioned by the adding reviewer have not been opened.

## Proof

Let Pi be the arithmetic fundamental group, with geometric kernel Delta and quotient G_Q. Choose a cofinal directed system of open subgroups N of Delta that are normal in Pi. For example, the characteristic finite-index subgroups of the finitely generated geometric group give such a system. Put G_N=Delta/N and Pi_N=Pi/N.

For each N, let C_N be the set of geometric-conjugacy classes of continuous sections of Pi_N to G_Q that match the prescribed local section classes at every place. The hypothesis says that C_N is nonempty.

We first prove that C_N is finite. Choose a matching section s_0 at this level. It identifies sections with nonabelian cocycles for the finite G_Q-group G_N, where the action is conjugation through s_0. Other matching section classes are exactly an everywhere locally trivial fibre in the corresponding nonabelian H^1 set.

The action on G_N factors through the finite group Aut(G_N), so it is unramified outside a finite set S of primes. If z is a cocycle whose local class is trivial at a prime outside S, there is an element g of G_N such that the local restriction has the form

\[
z(\sigma)=g^{-1}\sigma(g).
\]

Inertia acts trivially on G_N outside S, hence z is trivial on inertia there. The homomorphism

\[
G_{\mathbf Q}\longrightarrow G_N\rtimes\operatorname{Aut}(G_N),
\qquad
\sigma\longmapsto(z(\sigma),\rho(\sigma))
\]

is therefore unramified outside S and has uniformly bounded finite image. Its kernel defines a Galois extension of uniformly bounded degree unramified outside S. Hermite–Minkowski finiteness gives only finitely many such extensions; for each one there are only finitely many homomorphisms into the fixed finite semidirect product. Thus there are finitely many cocycles, and in particular finitely many classes in C_N.

This establishes the finite-fibre step directly. It is the relevant finiteness mechanism in the Harari–Stix descent principle. It does not impose a new adelicity assumption on the full fixed local family: at each finite quotient the existence of s_0 is part of the hypothesis, and twisting by it makes the prescribed local fibre locally trivial.

Let S_N denote the set of actual continuous sections in those matching classes. Each class contains at most |G_N| actual sections, so S_N is also a nonempty finite set. Projection between quotients defines an inverse system of the S_N.

Every finite collection of compatibility conditions is satisfied: choose a common refinement N_0 of the indices involved and choose a section in S_{N_0}; all its projections are compatible and match the same local family. The inverse system of nonempty finite sets therefore has a point, without requiring surjectivity of individual transition maps. We obtain compatible actual sections s_N.

Since

\[
\Pi=\varprojlim_N\Pi_N,
\]

their inverse limit is a section s:G_Q to Pi. It is continuous because each coordinate is continuous and Pi has the inverse-limit topology.

Fix a place v and the prescribed local point section s_v. For every N, the restrictions of s and s_v are conjugate by some element of G_N. Inside the compact group Delta, let Z_N be the inverse image of the set of such conjugators. These are nonempty closed sets. A common refinement makes every finite intersection nonempty. Compactness gives a simultaneous conjugator in their intersection, proving that the full local restriction of s is geometrically conjugate to s_v. The same argument applies to the prescribed real component.

The full completed pair is then the prescribed one by an elementary localization-injectivity argument specific to Q. Indeed

\[
\mathbf Q^\times=\{\pm1\}\oplus\bigoplus_p\mathbf Z
\]

via sign and prime valuations. Its power completion injects into the product of the sign group and the individual completed valuation groups: an element vanishing in every coordinate vanishes in every discrete quotient by n, since each such quotient has finite-support coordinates. Local agreement at every finite prime gives the prescribed prime-valuation coordinates of both A and B. The prescribed real component gives their sign coordinates. Hence the completed pair of s equals (A,B). This argument does not assume compactness of the entire power completion.

The converse is immediate by projection of a full section to every finite quotient. The joint-quotient formulation in condition (3) is then equivalent as well: a full section gives every joint section, and projecting a joint section gives the finite geometric section in condition (2). No finiteness of the section sets of the infinite geometric joint quotient is asserted or needed.

Any cofinal family yields the same inverse limit and the same proof.

## Quantifier consequence

Compatibility is automatic once **one fixed local family** passes every finite test. A construction that chooses the completed pair after N does not define the inverse system used above: it changes the local fibre. Thus the corollary removes a separate compatibility requirement for the fixed family, while leaving the existence of a single infinite-support pair satisfying all tests unresolved.

## Status and source attribution

The derivation was sent to the coordinator on 3 December 2026 before any new-corollary proof exposure. It agrees with the announced scope of Corollary 22.4. The adding reviewer and coordinator separately recorded their own proof/source/build checks; this record does not count those as this reviewer's independent checks.

After the initial freeze, the exact corollary statement alone was extracted from the main TeX (the proof environment was excluded). This confirmed that the ground field is Q and that condition (3) uses the quotient by N intersected with the closed geometric commutator subgroup. The preceding localization argument and the direct implications involving condition (3) were made explicit before the updated freeze. The new corollary proof remains unread.

The primary Harari–Stix source and exact locators were already opened in this current stage and are recorded in papers/01_selmer/SOURCE_VERIFICATION_STAGE2.tsv, especially Propositions 1.1–1.2, Lemma 1.4 and Theorem 2.1. The proof above explicitly supplies the finite-cocycle and inverse-limit application, rather than describing it as a new compactness theorem.
