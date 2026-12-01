# Fresh statement-first reconstruction: point-section injectivity in characteristic p

**Author/model:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed.  
**Date:** 30 November 2026.  
**Task began:** 06:22:31 UTC.  
**Status:** complete record of a **partial reconstruction**, with a complete characteristic-zero proof and a complete reduction of the positive-characteristic family to its finite-field proper case. The general geometrically prime-to-p finite-field assertion A.1 is **not proved or refuted** here.

The companion manifest supplies the exact freeze time and hashes. This record is independent of the supplied proofs of A.1/A.33, subject to the explicitly disclosed search-result exposure below. It is not a successful independent reconstruction of the complete A.1 or complete A.33.

## 1. Task data, exposure, and exact verdict

The only local mathematical task file read was `VOL_I_B_SECTIONS_charp_statement_for_fresh_reproof.md`. No original characteristic-p proof, existing characteristic-p audit, previous failed attempt, manuscript assembly, or source-guided argument was read. All completed nilpotent audit files were left unchanged. Public sources actually opened are listed in the companion source register.

A public-search exposure must be recorded. At approximately 06:25 UTC, a broad search unexpectedly returned a Hugging Face result-table snippet from the wider archive. It displayed statements and short proof descriptions for special characteristic-two families, including a particular finite-cover construction with a p-rank-zero quotient. The result was not opened, and those special examples and constructions are not used in this record. A later search re-emitted a similar snippet despite domain restrictions. Subsequent outputs were filtered to suppress those hosts. No supplied proof of A.1 or A.33 appeared in the material displayed. Thus this is a statement-first reconstruction of the two target assertions without their proof exposure, **not** a claim that every item of surrounding characteristic-p material remained unseen. Root was informed immediately after the first occurrence.

The formal targets are:

| Target | Exact scope | Outcome in this record |
|---|---|---|
| `E:ANABELIAN_A1:A.1` | Every smooth proper geometrically connected curve of genus at least two over every finite field of characteristic p; arithmetic geometrically pro-prime-to-p group; every finite constant extension included | **Incomplete.** Necessary torsion condition and substantial sufficient cases proved. No counterexample to these hypotheses found. |
| `E:ANABELIAN_A1:A.33`, characteristic zero | Every smooth geometrically connected hyperbolic curve over a field finitely generated over Q; full geometric étale group | **Proved**, using the carried Mordell–Weil–Lang–Néron theorem and elementary cover arguments. |
| `E:ANABELIAN_A1:A.33`, equivalence | Universal A.1 is equivalent to the universal positive-characteristic A.33 family | **Proved as an equivalence**, without assuming A.1 is established. |
| `E:ANABELIAN_A1:A.33`, positive characteristic | Every hyperbolic curve over every field finitely generated over F_p; geometrically pro-prime-to-p group | **Conditional on A.1.** The complete assertion remains incomplete for the same finite-field gate. |

“Universal A.1” means its quantification over all finite fields and all proper hyperbolic curves. A statement about the constant extensions of one fixed curve alone would not imply the assertion for every non-isotrivial family over a finitely generated field.

## 2. Group conventions and carried foundations

For a smooth geometrically connected curve X/K in characteristic p, put

\[
\Delta_X=\pi_1(X_{\overline K})^{(p')},\qquad
\Pi_X=\pi_1(X)/\ker\bigl(\pi_1(X_{\overline K})\to\Delta_X\bigr).
\]

Then

\[
1\longrightarrow\Delta_X\longrightarrow\Pi_X
 \longrightarrow G_K\longrightarrow1.
\]

Only the **geometric kernel** is replaced by its maximal pro-prime-to-p quotient. The group G_K is retained in full. In characteristic zero, no geometric quotient is taken. Sections are continuous and are identified by conjugation by the geometric kernel.

For an affine curve in characteristic p, its tame fundamental group is generally larger than its geometrically prime-to-p quotient: tameness at the missing points does not eliminate all geometric covers with degree divisible by p. For a proper curve, the tame fundamental group equals the full étale fundamental group. Neither identification turns the proper full étale group into the geometrically prime-to-p group.

The following are carried foundations, not results independently reproved in this audit.

1. **Mordell–Weil–Lang–Néron.** If A is an abelian variety over a field K finitely generated over its prime field, A(K) is finitely generated. An opened primary modern proof is Conrad (2006), Theorem 7.1 and Corollary 7.2, author PDF p.23.
2. **Jacobian geometry.** For a smooth proper curve C of positive genus with base point P, the Abel–Jacobi map \(Q\mapsto[Q-P]\) is a closed immersion. Its induced map on geometric abelian fundamental groups is an isomorphism. See Milne (1986b), Propositions 2.3 and 9.1, in the opened corrected author version.
3. **Finite étale covers and specialization.** Finite étale covers of a proper scheme over a henselian local ring are equivalent to those of its closed fibre; proper geometric fundamental groups are invariant under algebraically closed field extension. See the Stacks Project, Lemmas 58.9.1 and 58.9.3. Smooth proper specialization induces an isomorphism on geometric prime-to-p quotients: Theorem 58.30.3.
4. **Purely inseparable extension and completion.** Universal homeomorphisms preserve finite étale covers (Stacks, Proposition 58.8.4). A geometrically irreducible curve has a smooth proper model after a finite purely inseparable extension (Lemma 53.2.9). Equicharacteristic complete regular local rings have power-series descriptions by the Cohen structure theorem (Theorem 10.160.8 and the regularity argument).
5. **Cover calculations.** The Galois-category description of finite étale covers and the arithmetic fundamental exact sequence are used in their usual forms (SGA 1). Multiplication by an integer invertible in the field is a finite étale isogeny of an abelian variety (Milne, 1986a, Proposition 20.7). The tame Riemann–Hurwitz formula is used as in Stacks, Section 53.12.

The arguments below use finite étale torsors directly. They do not replace continuous integral cohomology by an unjustified inverse limit of finite cohomology groups.

## 3. The finite-coefficient Kummer reduction

### Lemma 3.1

Let C/K be a smooth proper geometrically connected curve of positive genus, and let P,Q be K-rational points. Write J for its Jacobian and \(d=[Q-P]\in J(K)\).

If P and Q define the same section class in the arithmetic geometrically prime-to-p group, then

\[
d\in nJ(K)\quad\text{for every }n\ge1\text{ with }(n,p)=1. \tag{3.1}
\]

For the full geometric group in characteristic zero, the same conclusion holds for every positive integer n.

**Proof.** Use the Abel–Jacobi map based at P and the finite étale isogeny \([n]:J\to J\). Pulling it back gives a finite étale torsor on C under J[n]. Its geometric monodromy has order prime to p when n is prime to p, so its arithmetic action factors through the specified quotient \(\Pi_C\).

The fibre at P is the trivial J[n]-torsor because P maps to zero. The fibre at Q is the torsor of n-division points of d. Equality of the point-section classes identifies the two pullback torsor classes in \(H^1(G_K,J[n])\). The second is therefore trivial, so it has a K-point: d=n a for some a in J(K). This proves (3.1). All actions and torsors here are finite and continuous. In characteristic zero every n is invertible. ∎

### Lemma 3.2

For a finitely generated abelian group M,

\[
\bigcap_{n\ge1}nM=0,\qquad
\bigcap_{(n,p)=1}nM=M[p^\infty]. \tag{3.2}
\]

**Proof.** Write \(M\cong\mathbf Z^r\oplus T\) with T finite. On the free part, divisibility by arbitrarily high powers of one prime forces zero. On the torsion part, choosing n divisible by the exponent of each relevant primary component kills that component in the intersection. Conversely, multiplication by every n prime to p is an automorphism of the p-primary part. ∎

Combining Lemmas 3.1–3.2 with the carried finite-generation theorem gives

\[
[s_P]=[s_Q]\quad\Longrightarrow\quad
[Q-P]\in J(K)[p^\infty] \tag{3.3}
\]

in positive characteristic. In characteristic zero it gives \([Q-P]=0\), hence P=Q by the Abel–Jacobi embedding.

For finite K, the needed finite generation is simply the finiteness of J(K). No Lang–Néron argument is needed in that case.

### Consequences actually proved

* Every smooth proper positive-genus curve over a finitely generated characteristic-zero field has injective full point-section map. The same holds for any open subcurve by functoriality under its inclusion into the proper curve.
* In characteristic p, injectivity holds for a given C/K whenever no nonzero element \([Q-P]\), with P,Q in C(K), is p-primary torsion.
* In particular it holds if \(J(K)[p^\infty]=0\).
* If C has geometric p-rank zero, then \(J(\overline K)[p]=0\), hence \(J(\overline K)[p^\infty]=0\). Thus the preceding criterion applies over K and over every finite extension of K. This proves A.1 for the p-rank-zero subclass, and the corresponding finitely generated-field and open-subcurve cases.

The last assertion uses p-rank zero only through its defining absence of nonzero geometric p-torsion points. It makes no claim that a prime-to-p cover of a general curve has p-rank zero.

## 4. Covers with proper hyperbolic compactification

The following construction is needed to treat affine curves whose compactification has genus zero or one. It retains the actual geometrically prime-to-p quotient.

### Lemma 4.1

Let X/K be a smooth geometrically connected hyperbolic curve. In characteristic p, there exist a finite extension L/K and a finite étale geometrically connected cover Y of \(X_L\) such that:

1. the smooth proper compactification \(\overline Y\) has genus at least two;
2. the Galois closure of \(Y_{\overline L}/X_{\overline L}\) has order prime to p.

In characteristic zero, there is such a cover without condition 2 being a restriction.

**Proof.** First make a finite purely inseparable extension if needed to obtain a smooth proper compactification \(\overline X\), and then a finite separable extension to make its missing geometric points rational and to define the finite choices below. This use of finite purely inseparable extension is permitted because both the absolute Galois group and the finite étale category are unchanged. It also avoids silently assuming that a regular compactification over an imperfect field is smooth.

If \(g(\overline X)\ge2\), take Y=X.

If \(g(\overline X)=0\), hyperbolicity gives at least three missing geometric points. Over a finite extension, identify three of them with 0,1,∞ on \(\mathbf P^1\). Choose an odd prime \(\ell\ge5\) different from p, and adjoin \(\mu_\ell\) to the constants. The normalization of

\[
z^\ell=t(t-1)
\]

is a connected cyclic cover of degree \(\ell\), ramified precisely at 0,1,∞. The valuations there are 1,1,−2, all prime to \(\ell\). Its restriction to X is finite étale. Tame Riemann–Hurwitz gives

\[
2g(\overline Y)-2=-2\ell+3(\ell-1)=\ell-3,
\qquad g(\overline Y)=(\ell-1)/2\ge2.
\]

If \(g(\overline X)=1\), first choose a rational point over a finite extension and regard the compactification as an elliptic curve E. Choose n≥2 prime to p. Pull back X under \([n]:E\to E\). The resulting open curve V has at least \(n^2\) missing geometric points, because X has at least one. Make two distinct missing points R,S rational. Choose a prime \(\ell\ne p\), a point T satisfying \(\ell T=R-S\) in E, and the needed roots of unity, all over a finite extension.

The equality of divisor classes gives a rational function f with

\[
\operatorname{div}(f)=R-S-\ell(T-O).
\]

The cyclic extension \(z^\ell=f\) has nonzero valuation modulo \(\ell\) exactly at R and S. It is therefore connected, tamely ramified at those two points, and unramified over V. Its compactification has

\[
2g(\overline Y)-2=2(\ell-1),\qquad g(\overline Y)=\ell\ge2.
\]

The first cover has geometric Galois group E[n], of order \(n^2\); the second has cyclic group of order \(\ell\). The Galois closure of their composite has prime-to-p order: over the first Galois cover, it is contained in the compositum of finitely many conjugate cyclic \(\ell\)-extensions, and its group embeds in a product of cyclic \(\ell\)-groups. Extending by E[n] preserves prime-to-p order. This proves the lemma. ∎

### Lemma 4.2: the open-subgroup and section-lifting step

For a cover as in Lemma 4.1, the arithmetic geometrically prime-to-p group of Y is the actual open subgroup H of \(\Pi_X\) corresponding to that cover, with the appropriate full constant-field Galois group. In particular, it is not merely an associated graded approximation or an arbitrary quotient of H.

Here is the group-theoretic reason. Let G be the full geometric fundamental group and N the kernel of \(G\to G^{(p')}\). A cover visible in this quotient corresponds to an open subgroup U containing N whose core has prime-to-p index. Every finite prime-to-p quotient of U extends to a finite prime-to-p quotient after taking its core in a normal prime-to-p-index subgroup of G and then intersecting finitely many conjugates. Thus it kills N. Consequently \(U^{(p')}=U/N\).

More explicitly, if \(U_0\triangleleft G\) has prime-to-p index, \(U_0\subset U\), and \(R\triangleleft U\) has prime-to-p index, then \(R\cap U_0\) has prime-to-p index in \(U_0\). Its finitely many G-conjugates have intersection R₀ normal in G, with \(U_0/R_0\) embedding into a finite product of prime-to-p groups. Both \(U_0/R_0\) and \(G/U_0\) have prime-to-p order, hence so does \(G/R_0\). Therefore N⊂R₀⊂R, as required.

Now suppose P,Q give the same section class on X. Choose geometric base paths so their representative sections are literally the same homomorphism s. After a finite extension L of constants, \(s(G_L)\subset H\), since \(s^{-1}(H)\) is open. The fibre action on the cover then has the required fixed coset for both P and Q. It gives L-rational lifts P′,Q′ on Y whose representative sections are the same homomorphism into H. This follows from the fibre-functor interpretation of the covering: the chosen common path identifies both finite fibres and their Galois actions. If P≠Q, their lifts are distinct because their images on X are distinct.

Passing to \(\overline Y\) sends these two equal section classes to equal section classes there. Therefore injectivity for all proper genus-at-least-two curves over the relevant finite extensions implies injectivity for X.

## 5. Complete characteristic-zero branch of A.33

Let K be finitely generated over Q, let X/K be hyperbolic, and let P,Q∈X(K) have equal full point-section classes.

If the proper compactification has positive genus, apply the inclusion into that compactification and Section 3. The divisor class of Q−P belongs to nJ(K) for every n, while J(K) is finitely generated. Therefore it is zero and P=Q.

If the compactification has genus zero, apply Lemma 4.1 and then Lemma 4.2. A finite extension L/K remains finitely generated over Q. The lifted points P′,Q′ lie on a proper positive-genus curve over L, where the preceding argument gives P′=Q′. Their images give P=Q.

This proves the full characteristic-zero clause of A.33. It does not use the section conjecture's surjectivity, a Hom theorem, or an anabelian reconstruction theorem. Its arithmetic input is exactly the carried finite-generation theorem.

## 6. Complete reduction of positive-characteristic A.33 to A.1

### Lemma 6.1: specialization of equal point sections

Let R be a henselian discrete valuation ring of equal characteristic p, with fraction field F and residue field E. Let \(\mathcal C/R\) be smooth proper with geometrically connected fibres, and let \(P,Q\in\mathcal C(R)\).

If the generic-fibre points have equal geometrically prime-to-p section classes over F, then the special-fibre points have equal such section classes over E.

**Proof.** Proper henselian invariance identifies \(\pi_1(\mathcal C)\) with \(\pi_1(\mathcal C_E)\), compatibly with the arithmetic quotients. Compose the generic-fibre map with this identification and then pass to the geometrically prime-to-p quotient. The geometric kernel maps into the geometric kernel, so a geometric conjugator remains geometric.

For a section arising from an R-point, the resulting homomorphism on G_F is the special-fibre point section composed with the surjection \(G_F\twoheadrightarrow G_E\). Thus equality after a geometric conjugation descends to equality of the special-fibre sections, because this Galois map is surjective. No splitting of that surjection is required. ∎

The same forward implication is valid for the full étale group. The prime-to-p specialization isomorphism is consistent with this argument, but the forward equality assertion only needs the indicated natural map.

### Proposition 6.2: the proper finitely generated case

Assume A.1 for all finite fields of characteristic p. Let K be finitely generated over F_p, let C/K be smooth proper geometrically connected of genus at least two, and let P,Q∈C(K) have equal section classes. Then P=Q.

**Proof.** Suppose P≠Q. Choose a smooth integral scheme S of finite type over a finite field with function field K. After shrinking S, spread C to a smooth proper family \(\mathcal C\to S\), and P,Q to disjoint sections. The disjointness is obtained by removing the closed equalizer of the two sections, which does not contain the generic point.

Choose a closed point s∈S. Its residue field k(s) is finite. If S has dimension zero, A.1 applies immediately. Otherwise smoothness and the complete regular local structure give

\[
\widehat{\mathcal O}_{S,s}\cong k(s)[[t_1,\ldots,t_d]].
\]

The local ring injects into its completion, so K embeds in the fraction field of this power-series ring. Grouping the series by the last variable gives successive embeddings into

\[
L_d=k(s)((t_1))\cdots((t_d)).
\]

The proper geometric fundamental group is invariant under algebraically closed field extension. Accordingly, equal point-section classes over K restrict to equal classes over L_d, including their geometric conjugator.

Pull back the model successively to the complete discrete valuation rings

\[
L_{i-1}[[t_i]],\qquad
L_i=L_{i-1}((t_i)),\quad L_0=k(s).
\]

More explicitly, first map \(k(s)[[t_1,\ldots,t_d]]\) into \(L_{d-1}[[t_d]]\), and specialize at \(t_d=0\). The resulting family is the base extension of the model over \(k(s)[[t_1,\ldots,t_{d-1}]]\). Repeat with this smaller power-series model. At each stage the family is smooth proper and both points extend; no embedding of the original field K into a lower residue field is asserted. Applying Lemma 6.1 repeatedly gives equal point-section classes at the final fibre over k(s). That fibre has genus at least two. A.1 makes the specialized points equal, contradicting the disjointness of the sections on S. Therefore P=Q. ∎

This proof deals with arbitrary finite transcendence degree, not just function fields of one variable. It does not assume that every point of a higher-dimensional base is the residue of a rank-one discrete valuation of K with finite residue field.

### Proposition 6.3: equivalence of the two positive-characteristic families

Assume universal A.1. Proposition 6.2 proves the proper genus-at-least-two case over every finitely generated field of characteristic p. Lemmas 4.1–4.2 then prove the assertion for every hyperbolic curve over such a field. Finite extensions used there are still finitely generated. Hence the positive-characteristic clause of A.33 follows.

Conversely, finite fields are finitely generated over F_p, and proper genus-at-least-two curves are hyperbolic. Thus the positive-characteristic clause of A.33 immediately contains A.1, including every finite constant extension. This proves the asserted equivalence.

## 7. Additional unconditional scope and the full/tame comparison

### 7.1 Genus-zero open curves in positive characteristic

For a field K finitely generated over F_p,

\[
\bigcap_{(n,p)=1}(K^\times)^n=\{1\}. \tag{7.1}
\]

Indeed, every divisorial valuation of an element in this intersection is divisible by arbitrarily high prime-to-p integers and is therefore zero. On a normal projective model, the element has no zero or pole, hence is a constant in the finite algebraic constant field k₀. An n-th root in K of an element of k₀ is again algebraic over k₀ and therefore lies in k₀. Taking n divisible by \(\#k_0^\times\), which is prime to p, forces the element to be 1.

After a finite extension that makes two missing points rational, a genus-zero hyperbolic curve admits an injective coordinate map to \(\mathbf G_m\). Equal point sections give equal finite Kummer classes of the coordinate values for every n prime to p. Equation (7.1) makes those values equal, hence the points equal. This is an unconditional geometrically prime-to-p result for genus-zero hyperbolic curves over finitely generated characteristic-p fields.

If an initial compactification is not smooth because K is imperfect, the finite purely inseparable step of Lemma 4.1 applies first. The result then descends by the invariance of the finite étale category and the injectivity of base extension on rational points.

### 7.2 Full étale injectivity over finite fields

There is a short independent proof for the **full** group which explains precisely the missing prime.

Let C/k be smooth proper of positive genus, choose P∈C(k), and let J be its Jacobian. Let \(F_q\) be the q-power Frobenius endomorphism of J. The map

\[
\lambda=F_q-1:J\longrightarrow J
\]

is a finite étale isogeny: its differential is −1, and its kernel is the finite constant group J(k). Pull it back under \(C\to J\), \(Q\mapsto[Q-P]\). The fibre over P has a k-point. If Q≠P, its fibre has no k-point, since \(F_q(a)-a=0\) for every a∈J(k), whereas \([Q-P]\ne0\). Thus the corresponding finite étale torsor distinguishes the point sections. Equality of full point sections would identify the two fibre torsor classes, an impossibility.

Its degree is \(\#J(k)\), which can be divisible by p. Therefore this argument does **not** provide a cover in the geometrically prime-to-p category in general.

For affine positive-genus curves, compose with the compactification. For genus-zero hyperbolic curves, use the Kummer argument of Section 7.1. This also gives the corresponding finite-field **tame** point injectivity: compactification is a quotient of the tame group, while the genus-zero covers are themselves tame. These conclusions concern full/tame groups, not A.1's smaller geometric quotient.

The full-group result extends to finitely generated characteristic-p fields by the same specialization and cover reductions as Section 6. The assertion remains distinct from the positive-characteristic target in A.33.

### 7.3 A simple warning example below the hyperbolic threshold

The smooth elliptic curve

\[
E/\mathbf F_2:\qquad y^2+xy=x^3+1
\]

has four rational points: the point at infinity, (0,1), (1,0), and (1,1). Smoothness follows directly from the affine partial derivatives, and at infinity the projective equation has nonzero Z-derivative. The point (0,1) has order two, since negation is \((x,y)\mapsto(x,y+x)\).

Its geometric prime-to-two fundamental group is the abelian group \(\prod_{\ell\ne2}T_\ell E\). The Lang isogeny \(F_2-1\) has degree \(\#E(\mathbf F_2)=4\), so it induces an automorphism on every odd Tate module. The identity point splits the arithmetic group as a semidirect product. Any difference between two sections at the Frobenius generator is therefore \((F_2-1)b\) for an element b of the product of odd Tate modules, and conjugation by b identifies the sections. Equality on that topological generator extends to the whole Galois group by continuity. Thus all its rational-point sections become conjugate in the arithmetic geometrically prime-to-two group.

This is **not a counterexample to A.1**, which requires genus at least two. It demonstrates that finite generation and prime-to-p Kummer theory alone do not imply the target conclusion, and that dropping the genus condition is invalid.

## 8. Attempts at the remaining proper finite-field theorem

The following approaches were pursued from the statement. None supplies the missing general step.

### 8.1 Abelianization and constant extensions

Section 3 is exact: the obstruction left by prime-to-p Kummer theory is the p-primary subgroup. Enlarging the finite constant field does not make a nonzero p-primary divisor class cease to be p-primary. Thus applying the same abelian argument after every finite constant extension does not close the gap.

Passing to rational \(\ell\)-adic coefficients is weaker for this purpose. Frobenius minus one is invertible on the rational Tate module of a finite-field Jacobian, so the rational abelian Kummer invariant vanishes. Integral finite quotient data, rather than a rational or associated graded replacement, are essential.

### 8.2 Prime-to-p covers and Prym directions

Suppose, for a contradiction, that P≠Q nevertheless define the same section s. Every finite cover visible in \(\Pi_C\), after a finite constant extension and choosing the compatible lifts supplied by Lemma 4.2, again has distinct lifted points with equal section classes. Therefore for every such cover D/L,

\[
[Q_D-P_D]\in J_D(L)[p^\infty]. \tag{8.1}
\]

This is a proved reduction. An additional prime-to-p cover that destroys (8.1) would finish the argument. The available hypotheses do not, in this reconstruction, produce such a cover. Pulling back along multiplication-by-n covers of J only controls the old Jacobian directions; showing that an appropriate new Prym direction detects the pair remains unproved.

A concrete sufficient geometric lemma would be:

> For every smooth proper hyperbolic C over an algebraic closure of a finite field and every distinct P,Q∈C, some finite étale cover D→C with prime-to-p geometric Galois closure has the property that **every** pair of points P′,Q′ above P,Q satisfies \([Q'-P']\notin J_D(\overline{\mathbf F}_p)[p^\infty]\).

If established, this lemma would imply A.1 by descending the finite data, restricting equal sections to the resulting finite constant extension, and applying (8.1). It is stated here only as a **sufficient, potentially stronger gate**. This record neither proves it nor claims it is equivalent to A.1. A weaker lemma controlling only the lifts forced by a hypothetical common arithmetic section could also suffice.

### 8.3 Almost injectivity and anabelian isomorphism theorems

Saïdi–Tamagawa (2009), Proposition 1.8 and Corollary 1.11, give an exceptional finite set for the proper geometrically prime-to-p decomposition map. They do not assert that this set is empty. Their main isomorphism theorem reconstructs a curve from its arithmetic group, which is a different assertion from uniqueness of a point with a prescribed decomposition subgroup.

Trying to pass to covers leaves a genuine issue: a common point section can keep two compatible point lifts in the exceptional part at every level. Finiteness of the exceptional set on each individual cover supplies no uniform emptiness statement across the tower. No contradiction was obtained from the finite-set result alone.

### 8.4 Full étale/tame separation

The Lang-isogeny argument in Section 7.2, and the opened full/tame results of Tamagawa (1997), can use covers whose geometric degree is divisible by p. Removing that p-part restores exactly the torsion ambiguity in (3.3). These results cannot be transferred to the specified smaller quotient without another argument.

### 8.5 Lifting to characteristic zero and specialization in reverse

Specialization proves the forward reduction in Section 6. It does not turn a proof of characteristic-zero full-group injectivity into a proof of finite-field prime-to-p injectivity. The specialization quotient removes geometric p-information, and equality in that quotient need not lift to equality in the characteristic-zero full group. No reverse implication was used.

### 8.6 Puncturing and additional functions

Removing points creates Kummer covers and additional inertia, but the original proper arithmetic group is a quotient of the punctured group's arithmetic group. Equal sections in the former need not have equal chosen lifts in the latter. Thus choosing a function that distinguishes P,Q after puncturing does not itself solve A.1. A compatible cuspidalization statement strong enough to control these particular sections would be an additional theorem, not an automatic application of functoriality.

## 9. Exact match against opened literature

The following are the precise boundaries of the sources inspected. No claim that the general A.1 is false, or that all later literature has been exhausted, follows from this table.

| Source | Opened locator | Scope actually available | Relation to A.1 |
|---|---|---|---|
| Tamagawa (1997) | Lemma 2.6; Proposition 2.8; Corollary 2.10; definitions of full/tame groups | Point decomposition separation in the full or tame setting under the stated arithmetic hypotheses | Its geometric p-information is not removed as in A.1. |
| Faltings (1998) | §3, Theorem 3 and proof, printed pp.134–135 | Exposition of finite-field full-group point-section criterion and uniqueness | Does not establish the prime-to-p quotient version. |
| Saïdi–Tamagawa (2009) | Introduction p.138; Proposition 1.8; Corollary 1.11, pp.147–148 | Almost injectivity of the geometrically pro-prime-to-p decomposition map, with finite exceptional set | A genuine partial input; it leaves the exact separation gate. |
| Saïdi–Tamagawa (2018), opened accepted preprint (2017) | Definitions 1.1–1.4, Theorem 1.9, and introduction | Pro-Σ anabelian reconstruction retains exceptional sets in its local theory | No empty-exceptional-set theorem was found in the inspected statements. |
| Tamagawa (2021) | §4, proof outline of Theorem 2, slide/page18 | Explicitly describes the lack of full separatedness and the use of exceptional points | Confirms the distinction; it is a survey, not a new proof input. |
| Yamaguchi (2026 version of arXiv:2407.09906) | Notation D; p.4 scope paragraph; Proposition 2.5; Proposition 2.11 | Genus-zero pro-prime-to-p/metabelian separatedness, with its stated puncture hypotheses | Does not cover proper curves of genus at least two. Preprint status retained. |
| Conrad (2006) | Theorem 7.1; Corollary 7.2 | Finite generation of A(K) over fields finitely generated over the prime field | Carried arithmetic input in Sections 3 and 5; leaves p-primary torsion. |

In particular, the full or tame finite-field theorem, the pro-prime-to-p isomorphism theorem, and the point-section theorem are not interchangeable formulations.

## 10. Frozen conclusion and remaining gate

The characteristic-zero statement in A.33 has a complete independent reconstruction from standard opened foundational inputs. The reduction from the full positive-characteristic A.33 family to A.1, and its converse, are complete, including finite constant extensions, imperfect ground fields, actual open subgroups, and preservation of geometric conjugacy through specialization.

For A.1 itself, the following statements are proved here:

\[
[s_P]=[s_Q]\Longrightarrow [Q-P]\in J_C(k)[p^\infty],
\]

and the corresponding condition persists on every compatible finite prime-to-p cover. This proves the p-rank-zero case and the stated torsion-exclusion cases, but it does not prove general proper hyperbolic injectivity.

**The remaining gate is the elimination of a hypothetical pair of distinct rational points whose common geometrically prime-to-p section persists through all finite prime-to-p covers, leaving p-primary Abel–Jacobi differences at every compatible lift.** None of the opened general anabelian isomorphism results supplies that elimination. No successful reconstruction event for complete A.1 or complete A.33 is justified by this record.

The supplied proof, if later audited, must be checked at this exact point. This record has deliberately frozen before reading it. Any later proof exposure or repair belongs in a separate addendum and must not retroactively change this attempt's status.

## References

Cadoret, A. (n.d.). *Galois categories* [Notes for the G.A.M.S.C. summer school, Istanbul, June 9–20, 2008]. https://www.math.u-bordeaux.fr/~acadoret/fg.pdf. Opened for background; its section-conjecture injectivity discussion is explicitly characteristic zero. The opened file supplies the school date; a separate publication date is not assigned here.

Conrad, B. (2006). Chow's K/k-image and K/k-trace, and the Lang–Néron theorem. *L'Enseignement Mathématique, 52*(1–2), 37–108. Opened author version: https://math.stanford.edu/~conrad/papers/Kktrace.pdf.

Faltings, G. (1998). Curves and their fundamental groups [following Grothendieck, Tamagawa and Mochizuki]. *Astérisque, 252*, 131–150 (Séminaire Bourbaki, Exposé 840). https://smf.emath.fr/system/files/2017-08/smf_ast_252_131-150.pdf.

Grothendieck, A., et al. (2003). *Revêtements étales et groupe fondamental (SGA 1)* (Documents Mathématiques, Vol.3; corrected reprint of the 1971 edition). Société Mathématique de France. Opened electronic edition: https://arxiv.org/pdf/math/0206203.

Milne, J. S. (1986a). Abelian varieties. In G. Cornell & J. H. Silverman (Eds.), *Arithmetic geometry* (pp.103–150). Springer. Opened corrected author version, January 2, 2022: https://www.jmilne.org/math/xnotes/AVs.pdf.

Milne, J. S. (1986b). Jacobian varieties. In G. Cornell & J. H. Silverman (Eds.), *Arithmetic geometry* (pp.167–212). Springer. Opened corrected author version, June 12, 2021: https://www.jmilne.org/math/xnotes/JVs.pdf.

Milne, J. S. (2008). *Abelian varieties* (Version 2.0) [Course notes]. https://jmilne.org/math/CourseNotes/AV.pdf. Opened for corroboration; the more precise carried finite-generation locator is Conrad's Corollary 7.2.

Saïdi, M., & Tamagawa, A. (2009). A prime-to-p version of Grothendieck's anabelian conjecture for hyperbolic curves over finite fields of characteristic p>0. *Publications of the Research Institute for Mathematical Sciences, 45*(1), 135–186. https://doi.org/10.2977/PRIMS/1234361157. Opened full publisher PDF: https://ems.press/content/serial-article-files/41067?nt=1.

Saïdi, M., & Tamagawa, A. (2018). A refined version of Grothendieck's anabelian conjecture for hyperbolic curves over finite fields. *Journal of Algebraic Geometry, 27*, 383–448. https://doi.org/10.1090/jag/708. Opened accepted preprint dated August 28, 2017: https://arxiv.org/pdf/1708.08773. Locators in this record refer to that opened version.

Stacks Project Authors. (2026). *The Stacks Project*. Opened sections: https://stacks.math.columbia.edu/tag/0BTT; https://stacks.math.columbia.edu/tag/0BQC; https://stacks.math.columbia.edu/tag/0BUQ; https://stacks.math.columbia.edu/tag/0BXX; https://stacks.math.columbia.edu/tag/0C1B; https://stacks.math.columbia.edu/tag/032A. Retrieved November 30, 2026.

Stix, J. (2013). Injectivity in the section conjecture. In *Rational points and arithmetic of fundamental groups: Evidence for the section conjecture* (Lecture Notes in Mathematics, Vol.2054, pp.69–79). Springer. https://doi.org/10.1007/978-3-642-30674-7_7. Only the publisher's chapter preview was accessible; no inaccessible theorem from this chapter is carried as a proof input.

Tamagawa, A. (1997). The Grothendieck conjecture for affine curves. *Compositio Mathematica, 109*(2), 135–194. https://doi.org/10.1023/A:1000114400142. Opened publisher PDF listed in the source register.

Tamagawa, A. (2021, June 28). *Developments of anabelian geometry of curves over finite fields* [Lecture slides]. https://www.kurims.kyoto-u.ac.jp/~motizuki/ExpHorizIUT21/WS1/documents/Tamagawa-AGFF.pdf.

Yamaguchi, N. (2026). *The metabelian Grothendieck conjecture for genus zero curves over finitely generated fields* (Version dated July 15, 2026; arXiv:2407.09906v2) [Preprint]. https://arxiv.org/pdf/2407.09906. Opened for exact scope comparison, not used as a published foundation for A.1.
