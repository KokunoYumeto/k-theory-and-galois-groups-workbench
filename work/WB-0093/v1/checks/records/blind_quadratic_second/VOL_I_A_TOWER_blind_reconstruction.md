# Independent reconstruction record: quadratic quotient claim

Author: GPT-6 Astra Pro (OpenAI). Effort setting not exposed. Date: 30 November 2026.

## Isolation and current status

This record starts from the theorem statement supplied to this worker. No file in `source/`, and no pre-existing proof, draft, review, or attempt under `VOL_I_A_TOWER/`, has been read. Authored files are confined to this newly created record directory. Fetched outside sources are confined to `tmp/external/blind_quadratic_second/`.

**The advertised theorem has not been independently proved or refuted in this record.** The fully proved results below establish the countability upper bound, identify an exact independent-character formulation of the outstanding lower bound, and compute a full-profinite consequence of the two cycle identities in a concrete family of finite representations. They produce no nonzero character annihilating the pentagon subgroup and no element of the full profinite group with a prescribed nonzero quadratic value.

Broad web searches incidentally returned snippets of recent AI-assisted claims. None of those claims is used as a mathematical input. The opened sources used for scope checks are listed at the end.

## Notation

Use exactly the groups in the supplied statement: `F` is free profinite on `x,y`; `H` consists of the stated pairs; `P` is its full pentagon subgroup; `H1=ker(lambda)`; `N` is the closed normal closure of `P` in `H`. Let

\[
V_P=\{\chi\in\operatorname{Hom}_{\rm cont}(H,\mathbf F_2):\chi(P)=0\},
\quad
V_G=\{\chi\in\operatorname{Hom}_{\rm cont}(H,\mathbf F_2):\chi(G_{\mathbf Q})=0\}.
\]

The supplied cyclotomic surjectivity is used only in Section 2.

## 1. Compactness, second countability, and the upper bound

### 1.1 The free profinite group has a countable clopen basis

For every positive integer `n`, there are only finitely many binary group operations on a set of cardinality `n`, hence only finitely many finite groups of that cardinality up to isomorphism. A continuous homomorphism from `F` to a fixed finite group `Q` is determined by the two images of `x,y`; there are at most `|Q|^2` such maps. It follows that `F` has countably many open normal subgroups. The cosets of these subgroups form a countable clopen basis. The same is true of `Zhat`, its unit group `U`, and all subspaces of `U x F`.

### 1.2 The automorphism condition is closed in the parameter space

Take the compact parameter space `Omega=U x F'`, where `F'` is closed by convention. For each open normal `K` of `F`, require that the images of

\[
x^\lambda,\qquad f^{-1}y^\lambda f
\]

generate the finite group `F/K`. This is a clopen condition on `Omega`: powers in the finite quotient depend on `lambda` modulo a fixed finite exponent and on `f` modulo `K`. The intersection of these conditions is closed.

The intersection is exactly the set of surjective endomorphisms of `F` of the prescribed form. Indeed, the image of a continuous endomorphism of the compact group `F` is closed. A proper closed image misses some coset of an open normal subgroup, so it cannot map onto every finite quotient.

For completeness, a surjective endomorphism `psi` of `F` is injective. For each `n`, the set of open normal subgroups of index `n` is finite, by the preceding count. The map `K -> psi^{-1}(K)` preserves index and is injective, because `psi` is surjective, and hence permutes this finite set. Consequently every `K` is periodic: `psi^{-r}(K)=K` for some positive integer `r`. Then

\[
\ker\psi\subseteq\ker\psi^r\subseteq\psi^{-r}(K)=K.
\]

Intersection over all open normal `K` gives `ker psi=1`. A continuous bijection from a compact space to a Hausdorff space is a homeomorphism. Thus the closed condition above is exactly the automorphism condition.

### 1.3 The two identities and the pentagon are closed conditions

The element `d=(lambda-1)/2` depends continuously on `lambda`: multiplication by `2` is a homeomorphism from `Zhat` to its closed image `2 Zhat`.

Substitution of profinite words is continuous. An explicit finite-quotient verification is useful here. For a finite group `Q`, let `K_Q` be the intersection of the kernels of all homomorphisms `F -> Q`. This is an open normal subgroup because there are only finitely many such homomorphisms. Evaluation in `Q` of a word `f` at any pair of elements of `Q` depends only on `f mod K_Q`. Therefore all substitutions occurring in the two identities are continuous; equality to the identity is closed. The same argument applies to the five substitutions in the pentagon, after passage to every finite quotient of the profinite pure braid group.

It follows that `H` is a closed subset of `Omega`, and `P` is closed in `H`. Their group laws are the ones given in the statement. Continuity of the law follows from the same substitution argument. Inversion is continuous: for any convergent net `h_i -> h`, every convergent subnet of the inverses has limit `k` satisfying `hk=kh=1` by continuity of multiplication; compactness and uniqueness of `h^{-1}` then give convergence of the inverses. Thus `H` is a compact second-countable profinite group, and `H1` is closed and compact.

### 1.4 Continuous quadratic characters form a countable set

Fix a countable clopen basis of `H`. Every clopen subset is compact, so it is a finite union of basis members. There are only countably many finite subsets of a countable set. Hence there are countably many clopen subsets of `H`.

A continuous map `H -> F2` is determined by its clopen inverse image of `1`. Therefore the set of continuous maps, and in particular the vector space of continuous characters, is countable. Both `V_P` and `V_G` have dimension at most `aleph_0`. This proves the upper bounds in the advertised theorem without any nonzero-character construction.

## 2. Exact quotient and character reductions

The supplied embedding `G_Q -> P` has multiplier onto `U`. For each `h in H`, choose `gamma in G_Q` with `lambda(gamma)=lambda(h)`. Then `h gamma^{-1}` belongs to `H1`. Thus

\[
H=H_1G_{\mathbf Q}=H_1P.
\]

The map

\[
H_1\longrightarrow H/N,\qquad h\longmapsto hN
\]

is consequently a continuous surjection with kernel `H1 intersect N`. It gives the topological isomorphism

\[
H_1/(H_1\cap N)\ \xrightarrow{\ \sim\ }\ H/N.
\]

This is a topological isomorphism because the source is compact and the target Hausdorff.

Restriction to `H1` is injective on `V_G`, hence on `V_P`. Indeed, a character vanishing on both `H1` and `G_Q` vanishes on every product `h1 gamma`, and these products exhaust `H`.

Every member of `V_P` kills `N`, since its kernel is closed and normal and contains `P`. Conversely, every continuous character of `H/N` pulls back to a member of `V_P`. The explicit pullback `chi -> chi composed with (H -> H/N)` is therefore a vector-space isomorphism

\[
\operatorname{Hom}_{\rm cont}(H/N,\mathbf F_2)\cong V_P.
\]

Every character also kills the closed commutator subgroup, which gives the identical description with `(H/N)^ab` in place of `H/N`.

Here is the precise image calculation for a family `(chi_i)_{i in I}` in `V_P`. Write

\[
T:H_1\to\mathbf F_2^I,\qquad
T(h)=(\chi_i(h))_{i\in I},
\]

and let `R` be the vector space of all finite coefficient families `(a_i)` satisfying `sum_i a_i chi_i=0` on `H`. Then

\[
T(H_1)=\left\{v\in\mathbf F_2^I:\sum_i a_iv_i=0
\text{ for every }(a_i)\in R\right\}. \tag{2.1}
\]

To prove this, a relation on `H1` is a relation on `H`, by the restriction injectivity just proved. For a finite subset `J` of `I`, the image of `H1` in `F2^J` is a vector subspace. Finite-dimensional linear algebra identifies this image with the common zero set of its annihilating linear functionals. Those are exactly the relations supported on `J`. The image `T(H1)` is compact, hence closed. A point outside this image is separated from it by a cylinder depending on finitely many coordinates; the finite calculation on those coordinates then supplies a relation excluding that point. This proves (2.1).

Thus no separate infinite compatibility theorem is needed after independent **actual continuous characters on H** have been constructed. The remaining existence problem is precisely an infinite independent family in `V_P`. The calculations in this record have not established even one nonzero member of `V_P`.

The specified prime index set is countably infinite, with an elementary proof. For any finite list of primes `p=5 mod 12`, put `n=2 product p` and `M=n^2+1`. The integer `M` is odd, coprime to each listed prime, and congruent to `2 mod 3`. Every prime divisor `q` of `M` has `-1` as a square modulo `q`, so `q=1 mod 4`. At least one prime divisor has `q=2 mod 3`, because their product with multiplicities is `2 mod 3`. This prime has `q=5 mod 12` and is absent from the original list.

## 3. A complete congruence calculation on the full group H1

This section uses the actual defining identities in `F`, then evaluates them in a finite group. It establishes a necessary property of every actual element of `H1`; it does not assert a lift for any finite matrix.

Fix an odd prime `p`. In `SL2(F_p)` put

\[
X=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
Y=\begin{pmatrix}1&0\\-2&1\end{pmatrix},\qquad
Z=(XY)^{-1}.
\]

Let `rho_p:F -> SL2(F_p)` be the unique continuous homomorphism carrying `x,y` to `X,Y`. For `g=(1,f) in H1` write

\[
F_g=\rho_p(f)=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
\]

Then the identities in the statement force the exact formula

\[
F_g=F(b)=\begin{pmatrix}1&b\\b&1+b^2\end{pmatrix}. \tag{3.1}
\]

### Proof of (3.1)

Set

\[
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
R=\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
\]

Matrix multiplication gives

\[
SXS^{-1}=Y,\quad SYS^{-1}=X,\quad
RXR^{-1}=Y,\quad RYR^{-1}=-Z,\quad RZR^{-1}=-X,\quad R^3=-I.
\]

The two-cycle identity gives `S F_g S^{-1}=F_g^{-1}`. Its off-diagonal entries give `b=c`.

Since `f` belongs to the closed commutator subgroup, replacing either matrix argument by its negative does not alter its evaluation. To verify this assertion directly, the two evaluations differ on each generator by a central element in `{I,-I}`; their ratio is a homomorphism from `F` to that abelian central subgroup and therefore kills `F'`.

Consequently the three-cycle identity, whose power factors are all identity for `lambda=1`, becomes

\[
(R^2F_gR^{-2})(RF_gR^{-1})F_g=I.
\]

For `M=R^{-1}F_g`, this is `M^3=-I`. The equality `b=c` gives `tr(M)=a`; also `det(M)=1`. Cayley--Hamilton gives

\[
M^2-aM+I=0,\qquad
(a-1)((a+1)M-I)=0. \tag{3.2}
\]

To settle the second identity, multiply the first by `M`, eliminate `M^2`, and use `M^3=-I`.

For `a` different from `1`, equation (3.2) would give `(a+1)M=I`. In particular `a+1` would be nonzero and `M` would be scalar. Its determinant and cube give `M=-I`, as the field has odd characteristic. Then `F_g=-R`, whose two off-diagonal entries are `-1` and `1`, contradicting `b=c`. Therefore `a=1`. The determinant equality now gives `d=1+b^2`, proving (3.1).

### The precise resulting homomorphism

Set `b_p(g)=b` in (3.1). This is a continuous map because `rho_p` is a finite quotient evaluation. Define

\[
U(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix},\qquad
L(t)=\begin{pmatrix}1&0\\t&1\end{pmatrix}.
\]

Then `F(t)=L(t)U(t)`. Direct multiplication on the two generators gives

\[
\rho_p\circ\phi_g=\operatorname{Int}(U(-b_p(g)))\circ\rho_p,
\]

where `Int(A)(B)=ABA^{-1}`. On `x` both sides equal `X`; on `y` both sides equal

\[
\begin{pmatrix}1+2b&2b^2\\-2&1-2b\end{pmatrix}.
\]

The universal property of `F` extends equality from the two generators to every element. Evaluating the stated pair multiplication now yields

\[
\begin{aligned}
F_{gh}
&=F(b_g)U(-b_g)F(b_h)U(b_g)\\
&=L(b_g)L(b_h)U(b_h)U(b_g)\\
&=F(b_g+b_h).
\end{aligned}
\]

Thus

\[
b_p:H_1\longrightarrow (\mathbf F_p,+)
\]

is a continuous homomorphism. Every homomorphism from this target to `F2` is zero: the image has order dividing both `p` and `2`. In particular, the attempted quadratic character obtained solely from this parameter is zero. No assertion about surjectivity of `b_p` is made.

### The same calculation for every multiplier

There is an explicit extension of the preceding calculation to the whole of `H`. Write

\[
\ell=\lambda\bmod p\in\mathbf F_p^\times,
\qquad \epsilon=(-1)^{(\lambda-1)/2}\in\{1,-1\}.
\]

The sign `epsilon` depends only on `lambda mod 4`. For `g=(lambda,f) in H`, one has

\[
\rho_p(f)=
\begin{pmatrix}
\epsilon/\ell&b\\
b&\epsilon\ell(1+b^2)
\end{pmatrix}. \tag{3.3}
\]

The two-cycle calculation still gives `b=c`. Put `W=F_g X^d`, where `d=(lambda-1)/2`. Since `Z=-R^2XR^{-2}` and `Y=RXR^{-1}`, the full three-cycle identity becomes

\[
\epsilon(R^2WR^{-2})(RWR^{-1})W=I.
\]

For `M=R^{-1}W`, this gives `M^3=-epsilon I`. Because `X^d` has upper-right entry `ell-1`, direct multiplication gives `tr(M)=ell a`. Put `s=ell a`. Cayley--Hamilton now gives

\[
(s-\epsilon)((s+\epsilon)M-I)=0.
\]

The alternative `s` different from `epsilon` would make `M` scalar. Its determinant and cube force `M=-epsilon I`. Then

\[
F_g=-\epsilon R X^{-d}
=-\epsilon\begin{pmatrix}0&1\\-1&\ell\end{pmatrix},
\]

contradicting equality of the off-diagonal entries in odd characteristic. Therefore `s=epsilon`; the determinant gives the remaining entry in (3.3).

Define `r_p(g)=epsilon ell b`. The exact affine-group morphism is

\[
T_p:H\longrightarrow\operatorname{GL}_2(\mathbf F_p),\qquad
g\longmapsto
\begin{pmatrix}\ell&-r_p(g)\\0&1\end{pmatrix}. \tag{3.4}
\]

The asserted multiplication law can be checked as follows. First, on the two generators,

\[
\rho_p\circ\phi_g=\operatorname{Int}(T_p(g))\circ\rho_p.
\]

The `x` image is `X^ell`. The `y` image on both sides is

\[
\begin{pmatrix}1+2\epsilon b&2\ell b^2\\-2/\ell&1-2\epsilon b\end{pmatrix}.
\]

Next use `F_{gh}=F_g T_p(g)F_hT_p(g)^{-1}`. The first row of `F_gT_p(g)` is `(epsilon_g,0)`, so its upper-right-entry calculation gives

\[
b_{gh}=\epsilon_h b_g/\ell_h+\epsilon_g b_h.
\]

Because `epsilon_{gh}=epsilon_g epsilon_h` and `ell_{gh}=ell_g ell_h`, this is

\[
r_p(gh)=r_p(g)+\ell_g r_p(h),
\]

which is exactly the multiplication law in (3.4). This proves the morphism directly, without assuming any rigidity theorem.

In particular, the sign suggested by the upper-left entry is precisely

\[
(\lambda\bmod p)\,\rho_p(f)_{11}
=(-1)^{(\lambda-1)/2};
\]

it is already determined by the cyclotomic multiplier. Moreover, on `H1`, the image in (3.4) has order dividing `p`. Every quadratic character of the image of `T_p` kills this subgroup. Consequently its pullback to `H` is zero whenever it vanishes on `P`, because restriction from `V_P` to `H1` is injective. This explicitly rules out this entire finite affine-image route to the advertised nonzero characters.

The accompanying program `VOL_I_A_TOWER_verify_congruence.py` exhaustively checks the finite matrix identities at primes `3,5,7,11,17,29`, for every unit multiplier modulo `4p` and every symmetric determinant-one matrix. It also checks the conjugation formula for (3.4). All checks passed; the output is in `VOL_I_A_TOWER_verify_congruence.txt`. These checks verify finite matrix algebra only. The proof of (3.3)--(3.4) is the symbolic proof above, and neither the program nor that proof asserts full-profinite realization of the finite matrices.

## 4. A direct finite system for the full realization question

The exact inverse system can be given without relying on a finite-shadow identification. For each positive integer `n`, let `K_n` be the intersection of the kernels of **all** homomorphisms from `F` to finite groups of order at most `n`, with one representative for each group isomorphism class. The intersection is finite, hence `K_n` is open. It is fully invariant: for an endomorphism `u` of `F` and a map `v:F -> Q` in the defining family, `v composed with u` is another map in that family. The sequence is decreasing and cofinal among open normal subgroups of `F`.

Put `Q_n=F/K_n`; write `x_n,y_n` for its distinguished generators. The substitutions

\[
s(x)=y,\ s(y)=x,
\qquad
r(x)=y,\ r(y)=(xy)^{-1}
\]

induce automorphisms `s_n,r_n` of `Q_n`, with `r_n^3=1`. Define the finite set

\[
\begin{split}
S_n=\{a\in Q_n':\;&s_n(a)a=1,\\
&r_n^2(a)r_n(a)a=1,\\
&E_a:x_n\mapsto x_n,\quad y_n\mapsto a^{-1}y_na
\text{ is an automorphism of }Q_n\}.
\end{split} \tag{4.1}
\]

The endomorphism `E_a` is well-defined. Choose any lift of `a` to `F` and use the free-group endomorphism determined by the two displayed generator images. Full invariance of `K_n` makes it descend, and the descended images depend only on `a`.

For `m >= n`, the quotient map `Q_m -> Q_n` takes `S_m` to `S_n`. The commutator and cycle conditions descend directly. For the automorphism condition, the descended endomorphism commutes with the quotient map, and a surjection at level `m` induces a surjection at level `n`; a finite surjective endomorphism is an automorphism.

There is an exact homeomorphism of sets

\[
H_1\longrightarrow\varprojlim_n S_n,
\qquad (1,f)\longmapsto(f\bmod K_n)_n. \tag{4.2}
\]

Injectivity follows from cofinality of the `K_n`. A compatible family determines a unique `f in F`. All of its finite images belong to the commutator subgroup, so `f in F'`: a nontrivial image of `f` in the profinite abelianization would be detected in a finite abelian quotient, and that quotient occurs in the defining family for sufficiently large `n`. The two identities hold in `F`, because they hold in all cofinal quotients. The endomorphism defined by `f` is surjective on all these quotients, hence is surjective on `F`, hence is an automorphism by Section 1.2. This proves surjectivity in (4.2). Compactness of both sides gives the homeomorphism.

Let `pi_n:H1 -> S_n` be the displayed projection and `q_mn:S_m -> S_n` the finite reduction. Then the exact image formula is

\[
\pi_n(H_1)=\bigcap_{m\ge n}q_{mn}(S_m). \tag{4.3}
\]

The forward containment follows by reduction. For an element `a` of the right side, the finite sets `q_mn^{-1}(a)` are all nonempty. Their reduction maps form an inverse system. Any finite collection of compatibility conditions is satisfied by taking a member at the largest indicated level and reducing it. Compactness of the product of these finite sets gives a compatible family, which (4.2) identifies with an element of `H1`. This proves the reverse containment.

The subsets on the right side of (4.3) decrease inside the finite set `S_n`, so their intersection is attained after some finite level. This proves existence of a detecting refinement for every value absent from the actual image; it supplies neither a bound for that refinement nor the asserted nonzero values. In particular, replacing (4.3) by the whole set `S_n` requires a further theorem about these exact reduction images.

An explicit obstruction in the same direct-identity framework is proved in the separate record `VOL_I_A_TOWER_ut3_obstruction.md`. With the multiplier fixed to one at every level, the free class-two exponent-three quotient `UT3(F3)` has two nonidentity central pairs satisfying the finite conditions. Both are excluded already by the free class-two exponent-nine refinement `UT3(Z/9)`. The proof pins all quotient maps, and `VOL_I_A_TOWER_verify_ut3_obstruction.py` exhaustively checks the finite calculations. The obstruction concerns the exact direct pair system defined in that record; no identification with a different finite-shadow convention is asserted.

## 5. Exact remaining realization gate

The finite-quotient problem and the actual-element problem are connected by reduction maps. To exhibit a full profinite element using its finite reductions, the prescribed value must survive all finer quotients. The nonemptiness of all corresponding finite fibers is the datum needed for compactness; it is not supplied by finding an element at one quotient.

This issue is explicit in Dolgushev--Guynee, *GT-shadows for the gentle version of the Grothendieck--Teichmueller group*, arXiv:2401.06870v2, Corollary 5.4, Section 5: genuine shadows are exactly those lying in the images from every refining normal subgroup. Their Theorem 5.2 identifies the inverse limit with the gentle group. This source is used only to locate the realization issue; it is not used to infer a nonzero value.

The present record has not produced the infinite independent family in `V_P`, a single nonzero element of `V_P`, or a counterexample to their existence. Therefore the release gate requested in the task remains open at this point.

The obstruction record rules out an unrestricted finite-pair lifting argument. It does not settle the specific quadratic fibers required by the advertised theorem. The independent attempt therefore supplies no certification of that theorem and no mathematical refutation of it.

## Opened sources and external-file hashes

1. Vasily A. Dolgushev and Jacob J. Guynee, *GT-shadows for the gentle version of the Grothendieck--Teichmueller group*, arXiv:2401.06870v2 (29 January 2024). Opened URL: <https://arxiv.org/html/2401.06870v2>. Exact relevant locators: Theorem 5.2; Corollary 5.4; Proposition 5.5. Fetched file: `tmp/external/blind_quadratic_second/Dolgushev_Guynee_2401.06870v2.html`. SHA-256: `34cae84db191e2bb6e3d03ecc21c371619c7d9e87000aac150c7732a3f5cc8e4`.
2. David Harbater and Leila Schneps, *Fundamental groups of moduli and the Grothendieck--Teichmuller group*. Opened URL: <https://webusers.imj-prg.fr/~leila.schneps/HS.pdf>. Exact relevant locator: Section 0.1, PDF pages 2--3, definitions and Main Theorem; used to check the supplied definition against the literature, not as a strictness result. Fetched file: `tmp/external/blind_quadratic_second/Harbater_Schneps_HS.pdf`. SHA-256: `9544957dc56e3e0c30e40100c174c94a43229a10250c8a0e35a97df95e4802d0`.
3. Ivan Marin, *Characters of the Grothendieck--Teichmuller group through rigidity of the Burau representation*, Annales de la Faculte des Sciences de Toulouse 17 (2008), 765--780. Opened URL: <https://www.numdam.org/item/10.5802/afst.1202.pdf>. Relevant locator: Section 4, classical `B3 -> SL2(Z)` representation. Consulted as orientation for the independently derived matrix calculation in Section 3; that calculation is proved in full above. Fetched file: `tmp/external/blind_quadratic_second/Marin_2008_Burau.pdf`. SHA-256: `5d698c8a980567bb127028c3e24f5e13e9192bb5c771e2f518781e96e551428f`.

Additional opened primary sources, not used as theorem inputs in the proofs above:

- Pierre Guillot, *The Grothendieck--Teichmuller group of PSL(2,q)*, <https://arxiv.org/pdf/1604.04415>, Theorem 1.1 and Sections 2--4. These results compute finite groups. Fetched file: `tmp/external/blind_quadratic_second/Guillot_PSL2_1604.04415.pdf`. SHA-256: `16a2496e4c4929570bbc8d330070dea92f0a08cb0d1dad01a2a9dbcee834cdea`.
- Pierre Guillot, *The Grothendieck--Teichmuller group of a finite group and G-dessins d'enfants*, <https://arxiv.org/pdf/1407.3112>, Introduction and finite-quotient definitions. Fetched file: `tmp/external/blind_quadratic_second/Guillot_finite_1407.3112.pdf`. SHA-256: `416c0a91ef7bbb2eb7b8e615d8d209083232965f1151c3e2832256110806784b`.
