# Proof-aware audit of independent reconstruction Sections 44–45

**Reviewer:** GPT-6 Astra Pro (OpenAI), agent /root/inventory.  
**Reasoning effort:** inherited and not exposed.  
**Date:** 30 November 2026.  
**Verdict:** PASS for the genus gap in Section 44 and the single semisimple-kernel weak-lifting theorem in Section 45.

The precise source is records/blind_quadratic_reproof/VOL_I_A_TOWER_blind_quadratic_reproof.md. I read Sections 44–45 in full, together with all of Sections 34–43 and the selected opening of Section 21 containing its group and generator conventions. The three supplied root reviews of Sections 36–38, 39–41, and 42–43 were also read completely. The earlier sections are dependency reads; this audit does not independently certify every earlier character-construction or vanishing assertion.

This is a proof-aware review. It does not claim a statement-only reconstruction. No existing Main A manuscript, unrelated Main A proof, or other isolated worker’s reconstruction was read for this task, and no hints were sent to either statement-only worker.

## 1. Exact statements, inputs, and hashes

Let D be the absolute twisted-commutator constant in Nikolov–Segal Theorem 1.1. Fix an odd prime t with t≥7 and t≥6D, and set

\[
 n=2(5^t+1),\qquad m_0=n/4=(5^t+1)/2.
\]

The already constructed quotient and automorphism from Section 36 are

\[
 \pi:\Gamma\twoheadrightarrow Q=V\rtimes G_n,\qquad
 m\in\operatorname{Aut}(Q),
\]

where V is elementary abelian of characteristic five, m preserves V, fixes the chosen complement G_n pointwise, and fixes the prescribed q-image. Its coefficient field has degree 2t over F_5. The notation D for the absolute integer is distinct from the complement denoted D in some earlier source sections.

Section 44 proves: for every D_0≤G_n admitting a nonzero D_0-linear map V→F_5(σ), the compact quotient X/D_0 has genus zero or genus at least t/6.

Section 45 proves: for every given finite quotient π_E:Γ↠E over π with kernel of E→Q a direct product of nonabelian finite simple groups, there is a continuous homomorphism β:Γ→E satisfying

\[
 \pi_{E,Q}\beta=m\pi,\qquad
 \beta(q)=\pi_E(q),\qquad
 \beta(a)\sim_E\pi_E(a),\quad
 \beta(b)\sim_E\pi_E(b).
\]

The lift β is weak: surjectivity onto E is not asserted. The conductor bound is uniform over these single semisimple-kernel extensions of this initial Q. The theorem supplies neither compatible lifts across arbitrary extensions nor an induction after replacing Q by an intermediate quotient.

The audited sections were captured at 19:03:19 UTC. Each following hash covers the numbered level-two heading and all following bytes up to the next numbered level-two heading, or EOF, including trailing whitespace:

| Section | Bytes | SHA-256 |
|---|---:|---|
| 44 | 7,428 | 55903388a43e364c2ed7877cc15ccf111f23f80a3ed22a2a3784203148766347 |
| 45 | 3,779 | 3f575d4d4bac7bf788d067627a29246de8b6ff5e14a6bbb9c0d800778a5e8f76 |

A later boundary check found that the current Section 45 slice is exactly the captured 3,779 bytes followed by one LF byte (hexadecimal 0a). Its current 3,780-byte SHA-256 is a27cf1a4fba25206bc3c75b7b8842dd6bc4b17ad48a7955f3ed09c35ad78de34. This exact concatenation was verified; no other byte of that section changed. All captured Sections 34–44 remain byte-identical.

The accompanying section table records the additional dependency hashes and line locators. It also distinguishes this boundary convention from the earlier root reviews’ convention, which removes the numbered prefix but retains the title. The prior review hashes for Sections 39–43 match that precise alternative boundary; no equality was inferred from similar titles.

## 2. Arithmetic and the exact Fermat-cover identification

For odd t, n is divisible by four and m_0 is odd. The element five has order 2t modulo m_0. Its order divides 2t because 5^t≡−1 modulo m_0. Since t is prime, the only proper possibilities are 1, 2, t; m_0>24 excludes the first two, and −1≠1 excludes the third. The inequality m_0>120 follows already at t=7. All character-orbit arguments below use these exact facts.

The deck group of the Fermat curve

\[
 X:\ U^n+V^n+W^n=0
\]

over the line with parameter −(U/W)^n is

\[
 A_n=\mu_n^3/\mu_n^{\rm diagonal}\cong C_n^2.
\]

Here is an explicit check of its identification with the source’s G_n, including generator conventions. Put

\[
 x_0=[\operatorname{diag}(\zeta,1,1)],\quad
 y_0=[\operatorname{diag}(1,\zeta,1)]
\]

in projective automorphisms, let s=(12) and p=(123) act by coordinate permutation, and send

\[
 a\longmapsto s,\qquad b\longmapsto x_0p.
\]

The first image squares to one. The second cubes to the scalar diagonal matrix and hence is the identity projectively. Since sp=(23), direct multiplication gives (s x_0p)^2=x_0^{-1}. Conjugating by s gives the corresponding square for ba equal to y_0^{-1}. Thus the source conventions x=(ab)^{-2}, y=(ba)^{-2} map exactly to x_0,y_0.

These images contain both independent deck generators and map onto S_3. They generate A_n⋊S_3, of order 6n². The kernel lies in F because the quotient by A_n is the specified S_3 quotient of Γ; on F its kernel is precisely L_n=ker(F→C_n²). This proves the claimed finite quotient isomorphism. It also provides the actual order-two geometric lift of every coordinate transposition used later.

## 3. Character lines and the transposition sign

Over an algebraic closure of F_5, the compact first homology has exactly one line for each deck character triple (a,b,c) with a+b+c=0 and all three entries nonzero. The condition means three separate nonvanishing conditions in Z/n, not a nonzero product in that ring.

This decomposition can be verified directly from the covering chains. Before filling punctures, the cover of the two-loop graph has chain map

\[
 k[A_n]^2\longrightarrow k[A_n],\qquad
 (u,v)\longmapsto(x_0-1)u+(y_0-1)v.
\]

On a nontrivial character its kernel has dimension one. Filling the boundary component associated with c_j contributes on exactly the characters trivial on that boundary monodromy. On such a nontrivial character its boundary cycle is nonzero and fills the one-dimensional kernel: for x and y the coefficient is n in the respective coordinate; for (xy)^{-1} with character value one its coefficient vector is −n(1,χ(x)). These are nonzero since 5 does not divide n. On the trivial character the first two boundary cycles fill both graph-homology dimensions. This gives exactly the stated compact character lines and excludes the trivial character.

The fixed-line sign is also correct. In characteristic zero the regular Fermat differentials can be written

\[
 \omega_{a,b}=u^{a-1}v^{b-n}\,du,
 \qquad a,b>0,\quad a+b<n.
\]

Their regularity follows at u=0, v=0, and infinity by using the curve equation; at infinity the exponent of the local parameter is n−a−b−1≥0. Their distinct deck characters and their count, (n−1)(n−2)/2, give the holomorphic character basis. Interchanging u and v and using

\[
 dv=-u^{n-1}v^{1-n}\,du
\]

sends ω_{a,b} to −ω_{b,a}. Consequently the swap acts by −1 on every fixed character line, including the corresponding conjugate antiholomorphic line. The homology statement has the same sign.

To pass to characteristic five, use the integral homology lattice over a ring containing the n-th roots of unity and localized at a prime above five. The character idempotents have denominator dividing n², which is invertible there. Their direct summands retain their ranks on reduction, and the scalar −1 remains −1. The total group order 6n² is also prime to five. Thus the representation and fixed-line sign used in Section 44 are preserved.

For D_0≤G_n, write A_0=D_0∩A_n and B_0 for its image in S_3. The annihilator T of A_0 in the deck character group is stable under B_0 and Frobenius. The A_0-invariant character sum is a representation of D_0/A_0=B_0. On an orbit with trivial line stabilizer, transporting one vector by the unique element of B_0 to every other line gives a genuine permutation basis. The orbit therefore contributes one invariant dimension, even when the initial line basis introduces scalars.

Because 5 does not divide |D_0|, invariant chains identify this invariant homology with H_1(X/D_0,F_5). An equivariant subdivision eliminates cell inversions; averaging is exact, and the cell-stabilizer multiplicities are invertible. This validates every use of 2g(X/D_0)=dim H_1(X,F_5)^{D_0}, including branched quotients.

## 4. Every case in the genus gap

A nonzero map V→F_5(σ), after extending scalars, is nonzero on some character line α. This α is a Frobenius multiple of a permutation of (1,1,−2). Its restriction to A_0 equals σ|A_0, whose fourth power is one. Hence β_0=4α belongs to T. It has order m_0 and Frobenius orbit length 2t.

### 4.1. Trivial B_0 or a moved repeated-coordinate position

For B_0=1, all 2t Frobenius lines of β_0 are invariant. Thus the quotient genus is at least t.

Suppose an element of B_0 takes α to a distinct permutation α′. Stability of T shows that β=4(α+3α′) lies in T. Up to the same unit factor and a coordinate permutation, its triple is 4(4,−5,1). Its entries are nonzero and pairwise distinct modulo n: divide the common factor four and use m_0>120. The coordinate containing 4 times a unit gives exact order m_0, hence Frobenius length 2t.

Each B_0-stabilizer of one of these character lines is trivial because its three entries are distinct. The combined B_0–Frobenius orbit has at least 2t lines. Each B_0-orbit has size at most six and contributes one invariant dimension. Therefore 2g≥2t/6 and g≥t/6.

### 4.2. The remaining transposition

The only remaining nontrivial B_0 is the order-two subgroup fixing the repeated-coordinate position. Relabel so its transposition s swaps the first two entries. Write a lift in D_0 as g=d s, where d∈A_n and the chosen geometric s has order two.

Its α-line eigenvalue is −α(d). The nonzero map to F_5(σ) forces this eigenvalue into F_5^×. Consequently β_0(d)=α(d)^4=1. Also g²∈A_0.

If T contains ψ not fixed by s, consider the six characters β_k=ψ+kβ_0, 0≤k≤5. They all remain moved by s because their first-coordinate difference is unchanged. Each coordinate of β_0 has order m_0, including its third coordinate because m_0 is odd. Thus each coordinate can vanish for at most one k in this range, excluding at most three values.

At most one additional k has Frobenius orbit length at most two. Two such values k≠l would give 24(k−l)β_0=0 and hence m_0 divides 24(k−l), impossible because 0<|24(k−l)|≤120<m_0. At least one eligible character remains. Its Frobenius length is a divisor of 2t greater than two, hence at least t. Its combined orbit consists of free s-orbits, contributing at least t/2 invariant dimensions. Thus g≥t/4, which is sufficient.

If T is contained in Fix(s), then ψ(d)^2=ψ(g²)=1 for every ψ∈T. If some ψ(d)=−1, the same six-character argument preserves that value because β_0(d)=1. It produces an eligible character with Frobenius length at least t. On each Frobenius line the lift g acts by −β_k(d)=1. Hence g(X/D_0)≥t/2.

Finally, if every character in T is s-fixed and has value one on d, then every A_0-invariant compact character line has g-eigenvalue −1. There are no D_0-invariants. The trivial deck character contributes no compact homology, as checked above. The genus is exactly zero.

These alternatives exhaust the subgroups B_0≤S_3 and prove the full gap. They do not assume that D_0 itself splits over A_0.

## 5. From a cyclic outer image to the required lift

For a factor stabilizer H=V⋊D_0 with outer action ρ and ρ(V)=C_5, conjugation on this normal cyclic subgroup gives the actual character σ:D_0→Aut(C_5)=F_5^×. Choosing an additive identification of C_5 with F_5 makes ρ|V the nonzero map required by Section 44.

The gap gives genus zero or at least t/6≥D. In positive genus, the surface-relation correction of Section 38 preserves every prescribed peripheral lift. In genus zero, Section 43 gives the fully framed transport of the two outer representations and the coordinate lift.

The dependency arguments used here were checked at their precise maps:

- The positive-commutator expansion is
  \[
   [sA,tB]=s\alpha(t)\,\gamma\beta(s^{-1})\,\gamma(t^{-1})[A,B].
  \]
  This is the stated twisted commutator after setting its two variables to s^{-1} and α(t)^{-1}. Moving fixed commutators to the right only conjugates the automorphisms, so the absolute theorem still applies.
- The coordinate extension is Aut(S)×_{Out(S)}H because S is centerless. The map is induced by conjugation and projection; correcting a chosen lift by an inner automorphism proves surjectivity.
- In Section 43, the adjacent twist matrices have their indicated rank-one direction and functional; common fixed classes are zero, and propagation along adjacent directions proves irreducibility. The character-one block twist is nonzero with square-zero rank-one difference. Primitivity and the normal-closure argument give an irreducible transvection group.
- The opened Zalesskii–Serezhkin theorem applies over F_5 in dimension r−2>2. Only F_5 is a subfield, and it has no nontrivial involutory automorphism; the resulting linear or symplectic group is transitive on nonzero vectors. The commuting field gives r−2≥2t, so the dimension hypothesis holds here.
- Powered twists fix the complementary finite quotient as a based homomorphism. The inner correction removes the coboundary. At active peripheral points the nonzero scalar 1−s_i forces the conjugator value. At an inactive point, the nested powered twists change exactly that conjugator value while preserving the outer representation. The zero cusp value and the common chosen elliptic values therefore enter the exact pullback.
- The induced coordinate homomorphism lands in the pullback subgroup (38.4), whose kernel is the full product S^Ω. The cycle equations supply kernel conjugacy for q and kernel conjugacy after the specified global elliptic conjugators. A final kernel conjugation fixes q exactly.

These are weak lifts through the stated finite factor orbit. This review uses the earlier construction of Q,m at the scope already established in the supplied root review; it does not repeat the earlier relative pro-five realization or all character-vanishing arguments.

## 6. The exact finite-simple-group outer input

Kunyavskii’s author-hosted published text was opened at §2.3(3), printed pp.213–214, zero-based PDF P4–P5, and the proof of Lemma 3.3, p.216, P7. The first two pages were also inspected as rendered images. Nikolov–Segal’s source was read at the corresponding field/graph structure statements.

The required structural input is limited to this: alternating and sporadic outer groups are abelian; for Lie type there is a normal diagonal outer subgroup O, cyclic in the linear and unitary families and with prime support contained in {2,3} in the other families. The field/graph quotient is abelian in the linear and unitary cases; otherwise its derived group has order dividing three. The exceptional graph-field cases have cyclic quotient.

Let J=Out(S). In the linear and unitary cases the quotient map J→J/O kills J′, so J′≤O is cyclic. In the other Lie-type cases it gives

\[
 1\longrightarrow J'\cap O
   \longrightarrow J'
   \longrightarrow \operatorname{image}(J'\to J/O)
   \longrightarrow1.
\]

Both outer terms have order prime to five, so J′ has no nontrivial five-subgroup. In the alternating and sporadic cases J′=1. Therefore every five-subgroup of Out(S)′ is cyclic, exactly as required.

The proof uses neither a splitting of the outer extension nor any displayed exact diagonal-group order in the source’s list. Those order formulas are not reproduced or certified here. The cited weaker structure and the explicit quotient map suffice. The classification and external transvection and twisted-commutator theorems remain published inputs, not independently reconstructed classification proofs.

Primary sources and locators:

| Source | Read scope | Local-byte status |
|---|---|---|
| Kunyavskii, The Bogomolov Multiplier of Finite Simple Groups | §2.3(3), pp.213–214; proof of Lemma 3.3, p.216 | PDF saved outside the deliverable tree; SHA-256 2781c104f40ee6123be36060fdeef977b870a67076e1d9a055fdb62e460ccbb8. |
| Nikolov–Segal, On finitely generated profinite groups, II | Theorem 1.1, arXiv PDF numbered p.1/P0; selected §2 structure passages and machine-readable source | Existing source archive and main.tex were hashed; exact locators are in the source table. |
| Zalesskii–Serezhkin, Linear groups generated by transvections | Main theorem, printed p.25/P0; statements 1.8–1.10, p.28/P3 | English primary PDF opened through the journal’s link. Direct byte requests returned HTML; no PDF hash is asserted. |

URLs:

- https://u.math.biu.ac.il/~kunyav/bogomolov-final.pdf
- https://arxiv.org/pdf/math/0604400
- https://annals.math.princeton.edu/2007/165-1/p06
- https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1762&what=fullteng

The failed byte requests and their returned non-PDF content are preserved only under tmp/external/blind_lifting_audit. Their hashes identify those responses, never the article.

## 7. Exhaustive factor cases and assembly

For one E-orbit of simple factors let H be its Q-stabilizer. If V is not contained in H, Section 37 supplies genus at least 2t−1≥D for the replacement stabilizer m^{-1}(H); Section 38 applies.

Otherwise H=V⋊D_0. Let A=ρ(H)≤Out(S). The three cases in Section 45 are exhaustive:

1. If ρ(V)=1, Section 34 applies to the whole orbit kernel. The other coordinates also have trivial outer V-action because V is normal and the coordinate actions are conjugate.
2. If the image of ρ(V) in A^ab is nonzero, a character into the five-primary subgroup of Q/Z detects it. Its restriction gives the invariant F_5-linear functional used in Section 41. The two dual invariant summands then give genus at least 2t≥D.
3. Otherwise 1≠ρ(V)≤A′≤Out(S)′. The first inclusion is precisely the kernel of A→A^ab; the second follows by inclusion of commutators. The image is elementary abelian of exponent five and is cyclic by §6, so it is C_5. Section 44.4 applies.

For the first case, the exact centralizer construction was read in Section 34. If N is the orbit kernel, V_0=C_{π^{-1}(V)}(N) maps isomorphically to V: the kernel is Z(N)=1 and inner-action correction gives surjectivity. One has E=V_0⋊E_D. Transport m|V to V_0 and fix E_D. This gives an automorphism lifting m and fixing the specified q-element. An elliptic element is V_0-conjugate into E_D by coprime averaging on its cyclic subgroup. Thus its class is preserved.

Partition the full kernel into E-orbit products N_i and let E_i be the quotient killing all other orbit products. The map E→∏_Q E_i is injective because its kernel is the intersection of those omitted products. For a tuple over q∈Q, lift q to e∈E and correct its independent discrepancies by the coordinates in N_i. This proves surjectivity and the exact fibre-product isomorphism.

The conjugacy data also assemble. Fix the two quotient conjugators in V once. The surface and framed genus-zero constructions use these same conjugators before their kernel corrections. In the centralizer construction, C_{V_0}(e) maps onto C_V(ē), so the preferred conjugator can be adjusted to the chosen quotient value. The resulting conjugator tuples belong to the same fibre product. The q-corrections are in separate kernel coordinates and combine directly. Thus the assembled homomorphism has exactly the required quotient, q-value, and elliptic conjugacy classes.

## 8. Final scope and disposition

**PASS:** Section 44 proves the stated genus gap for every indicated subgroup. Section 45 proves the weak q-fixed lift, with its prescribed elliptic classes, through every single semisimple kernel over the specified initial Q.

There is no gap remaining inside these two finite statements. The proof does not establish that the weak lift generates E, that a later intermediate quotient retains the affine hypotheses, or that the choices can be made compatible through arbitrary kernels. Later central Frattini layers and full compatible realization therefore remain outside this result. No nonzero full H_1 character value, full sign fibre, cofinal lift, or completion of Main A is certified by this audit.

Only the audit, section/source hashes, scoped obligation and event tables, and manifests were written under records/blind_lifting_audit. Author sections were kept as temporary audit snapshots outside the deliverable tree. The author’s source, shared tables, first paper, and all other records were left unchanged.
