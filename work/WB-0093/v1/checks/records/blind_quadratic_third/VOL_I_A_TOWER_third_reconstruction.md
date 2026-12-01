# Third isolated reconstruction: quadratic characters of the gentle group

**Author:** GPT-6 Astra Pro (OpenAI). Reasoning effort inherited and not exposed.  
**Date:** 30 November 2026.  
**Record type:** Internal proof reconstruction and exact obstruction record; this is not a new paper.

## 0. Result of this reconstruction

**The full target has not been proved or refuted by this reconstruction.** In particular, this record does not construct a nonzero continuous quadratic character of \(H\) vanishing on \(G\), and does not certify the claimed full profinite surjection.

The following results are proved here:

1. The relevant character spaces have dimension at most \(\aleph_0\). The full space \(\operatorname{Hom}_{\mathrm{cts}}(H,\mathbf F_2)\) has dimension exactly \(\aleph_0\), with infinitely many independent characters already supplied by the multiplier. This does not establish a lower bound on the kernel of restriction to \(G\) or to \(G_{\mathbf Q}\).
2. There is an explicit quotient and duality description reducing the target to infinitude of the actual character space vanishing on \(G\). The maps from \(H_1\), the normal-closure quotient, and its abelianization are all given.
3. Every actual \(g\in H\) satisfies
   \[
   f_g\bmod\gamma_3(\widehat F_2)
   =[x,y]^{(\lambda_g^2-1)/24}.
   \]
   Thus the class-two coefficient is zero on \(H_1\).
4. An explicit finite pair in \(\operatorname{UT}_3(\mathbf F_3)\) satisfies the two cycles and the invertibility requirement, but has no multiplier-one lift even to \(\operatorname{UT}_3(\mathbf Z/9\mathbf Z)\). This is a direct counterexample to unrestricted finite-pair lifting in the multiplier-one problem.
5. A cofinal, fully invariant system of finite quotients gives an exact construction of \(H\) and \(H_1\) as inverse limits of finite test sets. The image at any finite level is proved to be the intersection of images from all refinements. No surjectivity of an individual projection is assumed.

The first attempted route used finite permutation models. Its missing full-image assertion was isolated. The second route worked directly with the stated equations, proved the class-two formula and the concrete obstruction, and then supplied the exact inverse-limit construction. The remaining issue is specified in Section 8.

## 1. Target, exposure, and established arithmetic input

The sole construction-specific briefing read was

`VOL_I_A_TOWER/records/VOL_I_A_TOWER_quadratic_statement_only_target.md`,

whose SHA-256 was verified as

`a8fdb27aacff5283ca40fed22d634030133fb35656cab179ae2fbe277cc8a8d8`.

No attached paper, companion proof or audit, earlier reconstruction, root review, or other local theorem-proof record was read. No other worker was asked for proof hints. Published references were searched and opened as permitted; the separate exposure record gives their exact access scope and cached-source hashes.

Write \(F=\widehat F_2\), and retain every definition and multiplication convention of the target. All commutator and power-generated subgroups below are closed. In particular,

\[
\gamma_2(F)=F',\qquad \gamma_3(F)=\overline{[F,F']}.
\]

The permitted based embedding \(\iota:G_{\mathbf Q}\hookrightarrow G\) is used with \(\lambda\circ\iota=\chi\), the cyclotomic character. Exact opened reference: Harbater–Schneps [HS], Section 0.1, author-PDF page 3, and Section 0.2, author-PDF pages 4–5. Those passages give the embedding, the based lift, and the equality of the multiplier with the cyclotomic character.

The character \(\chi:G_{\mathbf Q}\to\widehat{\mathbf Z}^{\times}\) is onto: its projection to \((\mathbf Z/n\mathbf Z)^{\times}\) is the Galois action on \(\mathbf Q(\zeta_n)\), and is onto for every \(n\). The full image is compact, hence closed, and the finite projections make it dense. The same surjectivity is explicitly used in Dolgushev–Guynee [DG], Remark 2.9.

It follows that

\[
\lambda(G)=\lambda(H)=\widehat{\mathbf Z}^{\times},
\qquad H=H_1G.
\tag{1}
\]

Indeed, for \(h\in H\), choose \(g\in G\) with \(\lambda_g=\lambda_h\). Then \(hg^{-1}\in H_1\), so \(h=(hg^{-1})g\). This argument uses no continuous choice of \(g\).

## 2. Countability and the multiplier characters

### 2.1. Countably many continuous quadratic characters

The group \(F\) has a countable basis of open normal subgroups. There are countably many finite groups up to isomorphism, and a homomorphism from \(F\) into a fixed finite group is determined by the images of \(x,y\), giving only finitely many such homomorphisms. Their kernels form a countable cofinal family.

The spaces \(\widehat{\mathbf Z}^{\times}\) and \(F'\) consequently have countable clopen bases. The topology stipulated for \(H\) is the subspace topology in their product, so \(H\) has a countable clopen basis. Compactness shows that every clopen subset of \(H\) is a finite union of members of this basis. There are therefore only countably many clopen subsets.

A continuous map \(H\to\mathbf F_2\) is determined by the clopen inverse image of \(1\). Hence, with

\[
\begin{aligned}
X(H)&=\operatorname{Hom}_{\mathrm{cts}}(H,\mathbf F_2),\\
V_G&=\{\theta\in X(H):\theta|_G=0\},\\
V_{\mathbf Q}&=\{\theta\in X(H):\theta|_{\iota(G_{\mathbf Q})}=0\},
\end{aligned}
\]

one obtains the proved bounds

\[
\dim_{\mathbf F_2}V_G
\leq\dim_{\mathbf F_2}V_{\mathbf Q}
\leq\dim_{\mathbf F_2}X(H)
\leq\aleph_0.
\tag{2}
\]

### 2.2. The full character space already has countably infinite dimension

For every odd prime \(\ell\), let

\[
\epsilon_\ell:\widehat{\mathbf Z}^{\times}\to\mathbf F_2
\]

be reduction modulo \(\ell\), followed by the quadratic-residue character, with squares assigned \(0\) and nonsquares assigned \(1\). These are continuous homomorphisms. They are linearly independent: for a fixed prime in any finite list, choose the corresponding \(\mathbf Z_\ell^{\times}\)-coordinate to be a nonsquare and every other prime coordinate to be \(1\). Evaluation on this unit singles out that coefficient.

Surjectivity of \(\lambda\) makes \(\lambda^*:X(\widehat{\mathbf Z}^{\times})\to X(H)\) injective. Thus

\[
\dim_{\mathbf F_2}X(H)=\aleph_0.
\tag{3}
\]

Moreover,

\[
\lambda^*X(\widehat{\mathbf Z}^{\times})\cap V_{\mathbf Q}=0,
\tag{4}
\]

because restriction of \(\epsilon\circ\lambda\) to \(G_{\mathbf Q}\) is \(\epsilon\circ\chi\), and \(\chi\) is onto. Equations (3)–(4) exhibit exactly why the infinite rank of the full character space does not supply the lower bound requested for either kernel of restriction.

### 2.3. An exact splitting for restriction to the Galois subgroup

For this paragraph only, use the established Kronecker–Weber identification

\[
G_{\mathbf Q}^{\mathrm{ab}}\xrightarrow[\chi]{\sim}
\widehat{\mathbf Z}^{\times}.
\]

It is explicitly recalled in Guillot [Gu], Section 2.4, author-PDF page 6. For \(\theta\in X(H)\), let \(c_\theta\in X(\widehat{\mathbf Z}^{\times})\) be the unique character satisfying

\[
\theta\circ\iota=c_\theta\circ\chi.
\]

Then the actual linear map

\[
P:X(H)\to V_{\mathbf Q},
\qquad P(\theta)=\theta-c_\theta\circ\lambda
\tag{5}
\]

satisfies \(P^2=P\) and has kernel \(\lambda^*X(\widehat{\mathbf Z}^{\times})\). Therefore

\[
X(H)=\lambda^*X(\widehat{\mathbf Z}^{\times})\oplus V_{\mathbf Q}.
\tag{6}
\]

This is a proved splitting with an undetermined second summand. No positive dimension for that summand follows from (6).

## 3. Exact quotient and duality reduction of the target

### 3.1. The normal-closure quotient is already an image of \(H_1\)

Let \(N\) be the target's closed normal closure of \(G\) in \(H\), and set

\[
Q=(H/N)^{\mathrm{ab}}.
\]

Equation (1) proves surjectivity of \(H_1\to H/N\): the \(G\)-factor of every element is killed. Consequently the inclusion followed by quotient induces a topological isomorphism

\[
H_1/(H_1\cap N)\xrightarrow{\sim}H/N.
\tag{7}
\]

The map is a continuous bijection from a compact group to a Hausdorff group. Composing with abelianization gives a continuous surjection \(H_1\to Q\).

Let \(L\) be the closed subgroup of \(H\) generated by \(N\), \(H'\), and all squares \(h^2\). It is normal, and define

\[
E_G=H/L=Q/2Q.
\tag{8}
\]

The equality in (8) is induced by the quotient map \(H\to Q\); the kernel of \(Q\to Q/2Q\) is the image of the square-generated subgroup. The image \(2Q\) is closed, being the continuous image of the compact abelian group \(Q\). Thus \(E_G\) is a compact elementary abelian 2-group and a continuous image of \(H_1\).

Every character in \(V_G\) kills \(N\), \(H'\), and all squares. Conversely, every continuous character of \(E_G\) pulls back to a member of \(V_G\). The resulting exact isomorphism is

\[
\operatorname{Hom}_{\mathrm{cts}}(E_G,\mathbf F_2)
\xrightarrow{\sim}V_G,
\qquad \eta\longmapsto\eta\circ(H\to E_G).
\tag{9}
\]

### 3.2. Evaluation on an actual basis is a topological isomorphism

Choose a vector-space basis \((\eta_j)_{j\in J}\) of the left side of (9). By (2), \(|J|\leq\aleph_0\). Consider the explicit map

\[
\operatorname{ev}:E_G\longrightarrow\prod_{j\in J}\mathbf F_2,
\qquad e\longmapsto(\eta_j(e))_{j\in J}.
\tag{10}
\]

It is continuous. It is injective because finite quotients separate points of the profinite group \(E_G\); each finite quotient is an elementary abelian 2-group, and a linear functional on such a quotient detects any specified nonzero point. That character is a finite linear combination of basis characters.

Every finite coordinate projection of (10) is onto. A proper image in a finite-dimensional \(\mathbf F_2\)-space would have a nonzero annihilating linear functional, producing a nontrivial linear relation among the selected basis characters. The image of (10) is compact and hence closed, while surjectivity onto all finite coordinate products makes it dense. It is the entire product. Thus (10) is a topological group isomorphism.

This proves, with all maps specified,

\[
H_1\twoheadrightarrow Q\twoheadrightarrow E_G
\xrightarrow{\sim}\prod_{j\in J}\mathbf F_2,
\qquad |J|=\dim_{\mathbf F_2}V_G\leq\aleph_0.
\tag{11}
\]

### 3.3. The precise remaining assertion in the target

The set \(\mathcal P=\{p:p\text{ prime},\ p\equiv5\pmod{12}\}\) is countably infinite. An elementary proof of infinitude suffices here. For any finite product \(P\) of such primes, the integer \(4P^2+1\) is \(2\bmod3\). Every prime divisor \(q\) is odd, divides no factor of \(P\), and has \(-1\) as a square modulo \(q\), so \(q\equiv1\pmod4\). At least one prime divisor is \(2\bmod3\), because their product, with multiplicities, is \(2\bmod3\). That prime is \(5\bmod12\) and is absent from \(P\).

The required joint map in the target supplies a linearly independent family \((\vartheta_p)_{p\in\mathcal P}\) in \(V_G\): a nonzero finite linear combination cannot vanish on a group mapping onto the corresponding finite product. In the reverse direction, (11) realizes every basis of \(V_G\) by coordinate functionals with a jointly surjective map from \(H_1\). Thus the target assertion about the prime-indexed family is equivalent to \(|J|=\aleph_0\). Its stated consequences are encoded by the maps from \(Q\) and \(H_1\) in (11), the inclusion \(V_G\subset V_{\mathbf Q}\), the bound (2), and detection of an element outside \(G\) by a nonzero character in \(V_G\).

Thus the exact unresolved value in this reconstruction is

\[
\boxed{\dim_{\mathbf F_2}V_G=\aleph_0.}
\tag{12}
\]

No value for \(|J|\) beyond the bound in (11) is assigned here. In particular, the coordinate description (11) does not supply missing independent characters.

## 4. Direct calculation in the full class-two quotient

This section derives an unconditional constraint on every actual element of \(H\) directly from the two displayed cycle relations.

### 4.1. The class-two quotient and its exact coordinates

Let \(c=[x,y]=xyx^{-1}y^{-1}\). The group \(F/\gamma_3(F)\) is explicitly isomorphic to \(\widehat{\mathbf Z}^{,3}\) with the operation

\[
(a,b,k)(a',b',k')
=(a+a',\ b+b',\ k+k'-a'b).
\tag{13}
\]

The element \((a,b,k)\) represents \(x^a y^b c^k\). To verify the isomorphism completely, the group in (13) is realized as the upper-unitriangular matrices

\[
(a,b,k)\longmapsto
\begin{pmatrix}1&a&ab+k\\0&1&b\\0&0&1\end{pmatrix}
\tag{14}
\]

over \(\widehat{\mathbf Z}\). Matrix multiplication gives (13). Its standard \(x=(1,0,0)\), \(y=(0,1,0)\) topologically generate it, and their commutator is \(c=(0,0,1)\). The universal map from \(F\) onto this group kills \(\gamma_3(F)\).

In the reverse direction, every discrete word in \(x,y\) has the form \(x^a y^b c^k\) modulo \(\gamma_3(F)\). The continuous map from \(\widehat{\mathbf Z}^{,3}\) to \(F/\gamma_3(F)\) given by this expression has compact image containing the dense set of these discrete words, so it is onto. Composing with (14) recovers its three coordinates, proving injectivity. Both maps are continuous, hence are inverse topological isomorphisms.

The commutator subgroup of this quotient consists exactly of \(c^k\), with \(k\in\widehat{\mathbf Z}\), and the exponent is unique. In particular, for the actual \(f_g\in F'\), write

\[
f_g=c^\alpha\pmod{\gamma_3(F)}
\tag{15}
\]

for its unique \(\alpha\in\widehat{\mathbf Z}\).

### 4.2. Evaluation of the three-cycle

In (13), \(z=(xy)^{-1}=(-1,-1,-1)\), and direct commutator calculation gives

\[
[z,x]=[y,z]=[x,y]=c.
\tag{16}
\]

For \(d=(\lambda_g-1)/2\), the power formula and multiplication in (13) give

\[
z^d=(-d,-d,-d(d+1)/2),
\qquad z^d y^d x^d=c^{-d(d+1)/2}.
\tag{17}
\]

The half-integer notation in (17) is the unique profinite integer whose double is \(d(d+1)\). The product is even in \(\mathbf Z_2\); at other primes 2 is a unit. The formula follows first for integer exponents and then for profinite exponents by continuity and density.

Evaluation of (15) at each pair in (16) gives \(c^\alpha\). All these elements are central. The target's three-cycle is therefore exactly

\[
c^{3\alpha-d(d+1)/2}=1.
\]

Uniqueness of the central coordinate yields

\[
3\alpha=d(d+1)/2,
\qquad 24\alpha=\lambda_g^2-1.
\tag{18}
\]

Multiplication by 24 is injective on \(\widehat{\mathbf Z}=\prod_\ell\mathbf Z_\ell\). Every profinite unit has square 1 modulo 8 and modulo 3, so \(\lambda_g^2-1\in24\widehat{\mathbf Z}\). Consequently

\[
\boxed{f_g\bmod\gamma_3(F)
=[x,y]^{(\lambda_g^2-1)/24}.}
\tag{19}
\]

The two-cycle is consistent with this result because exchanging \(x,y\) replaces \(c\) by \(c^{-1}\).

For \(g\in H_1\), equation (19) gives

\[
f_g\in\gamma_3(F).
\tag{20}
\]

Thus the multiplier-one parameter map to this class-two quotient is the constant identity. This direct route supplies no nonzero target character from the class-two coefficient.

## 5. A concrete finite solution with an obstructed lift

Let \(U_n=\operatorname{UT}_3(\mathbf Z/n\mathbf Z)\), for \(n=3,9\). Take

\[
x_n=\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix},
\quad
y_n=\begin{pmatrix}1&0&0\\0&1&1\\0&0&1\end{pmatrix},
\quad c_n=[x_n,y_n].
\]

These matrices generate \(U_n\). Its commutator subgroup is the central cyclic group \(\langle c_n\rangle\), of order \(n\). The finite evaluations used below are intrinsic: for the odd integers \(n=3,9\), the group \(U_n\) is the free class-two, exponent-\(n\) group on these two generators. Indeed, collecting words gives at most \(n^3\) normal forms \(x_n^a y_n^b c_n^k\), and the displayed matrix group has exactly \(n^3\) distinct such forms. Every element has exponent dividing \(n\), by the class-two power formula and divisibility of \(n(n-1)/2\) by \(n\). Thus the quotient kernel is the fully invariant closed subgroup generated by \(\gamma_3(F)\) and all \(n\)-th powers. Reduction of matrix entries gives the explicit quotient

\[
\pi:U_9\twoheadrightarrow U_3,
\qquad x_9\mapsto x_3,
\quad y_9\mapsto y_3,
\quad c_9\mapsto c_3.
\tag{21}
\]

At multiplier exactly \(1\), set \(f=c_n^k\). Exchanging the arguments in this commutator word replaces it by its inverse, so the two-cycle holds for every \(k\). Equation (16), valid in each of these matrix groups, makes the three-cycle precisely

\[
c_n^{3k}=1.
\tag{22}
\]

The induced map on generators is \(x_n\mapsto x_n\), \(y_n\mapsto c_n^{-k}y_n c_n^k=y_n\). Hence the required endomorphism is the identity automorphism.

For \(n=3\), every \(k\in\{0,1,2\}\) satisfies (22). In particular, the finite pair \((1,c_3)\) satisfies both cycles, has its parameter in the commutator subgroup, and induces an automorphism.

For \(n=9\), equation (22) permits exactly \(k\in\{0,3,6\}\). All these exponents reduce to zero modulo 3. Thus

\[
(1,c_3)\text{ has no multiplier-one lift through (21).}
\tag{23}
\]

In particular, it is not the parameter reduction of any element of \(H_1\). This also follows from (20). The obstruction in (23) is already visible at one explicit finer quotient; there is no unproved passage to an infinite tower in this counterexample.

The companion Python check enumerates exactly the exponents in (22) using matrix multiplication, verifies both cycle words, and verifies the conjugation formula. Its output is recorded separately. The displayed algebraic computation is the proof; the finite enumeration checks the signs and the reduction map.

The scope of this result is precise. It refutes a general inference from satisfaction of finite cycle and invertibility tests to realization in \(H_1\). It does not refute the target theorem, whose proposed characters may involve other quotients.

## 6. An explicit cofinal inverse system for the full definitions

### 6.1. Fully invariant finite quotients

For an integer \(m\geq1\), define

\[
K_m=\bigcap_{\substack{D\text{ finite},\ |D|\leq m\\
\psi:F\to D\text{ continuous}}}\ker\psi,
\qquad R_m=F/K_m.
\tag{24}
\]

There are only finitely many finite groups of bounded order up to isomorphism, and finitely many homomorphisms to each, so \(K_m\) is open and \(R_m\) is finite. The kernels decrease with \(m\), and their intersection is trivial. Every open normal subgroup of \(F\) contains one of them: take \(m\) at least the order of the associated finite quotient.

Each \(K_m\) is fully invariant. For any continuous endomorphism \(u:F\to F\), composing a map \(\psi\) occurring in (24) with \(u\) gives another such map. Thus \(u(K_m)\subseteq K_m\). It follows in particular that every choice of images for \(x,y\) in \(R_m\) defines an endomorphism of \(R_m\), and evaluations of elements of \(R_m\) at such pairs are well-defined.

Let \(e_m\) be the exponent of \(R_m\), and put \(l_m=2e_m\). One has \(e_m\mid e_{m+1}\). Also every integer divides some \(e_m\), since the cyclic group of that order occurs among the quotients in (24). Consequently

\[
F\xrightarrow{\sim}\varprojlim_m R_m,
\qquad
\widehat{\mathbf Z}^{\times}\xrightarrow{\sim}
\varprojlim_m(\mathbf Z/l_m\mathbf Z)^{\times}.
\tag{25}
\]

The second isomorphism is the usual reduction map on units; cofinality of \(l_m\) proves injectivity, surjectivity, and compatibility with topology.

### 6.2. Finite tests retaining every defining requirement

Let \(x_m,y_m,z_m\) be the images of \(x,y,z\). Define the finite set \(A_m\) of pairs

\[
(a,b)\in(\mathbf Z/l_m\mathbf Z)^{\times}\times R_m'
\]

by the following three requirements:

\[
b(y_m,x_m)b(x_m,y_m)=1,
\tag{26}
\]

\[
b(z_m,x_m)z_m^{(a-1)/2}
b(y_m,z_m)y_m^{(a-1)/2}
b(x_m,y_m)x_m^{(a-1)/2}=1,
\tag{27}
\]

and the endomorphism

\[
x_m\mapsto x_m^a,\qquad
y_m\mapsto b^{-1}y_m^a b
\tag{28}
\]

is an automorphism of \(R_m\). In (27), \((a-1)/2\) is well-defined modulo \(e_m\): the representative \(a\) is odd and is specified modulo \(2e_m\). Condition (28) can equivalently be tested by whether the displayed images generate the finite group.

All expressions in (26)–(28) are well-defined by full invariance in Section 6.1. Reduction induces maps \(A_n\to A_m\) for \(n\geq m\). The cycle identities reduce literally. The generating pair in (28) at level \(n\) maps to a generating pair at level \(m\), proving preservation of the automorphism test.

Define

\[
A_m^{(1)}=\{b\in R_m':(1,b)\in A_m\}.
\tag{29}
\]

It too has reduction maps. The notation (29) fixes the multiplier at that finite level. The condition \(\lambda=1\) in the full group will be imposed at every level.

### 6.3. Reconstruction of the full elements

The canonical reduction maps give topological bijections

\[
H\xrightarrow{\sim}\varprojlim_m A_m,
\qquad
H_1\xrightarrow{\sim}\varprojlim_m A_m^{(1)}.
\tag{30}
\]

Here is the full proof, including invertibility. A compatible family of first coordinates gives a unique \(\lambda\in\widehat{\mathbf Z}^{\times}\) by (25). The second coordinates give a unique \(f\in F\). In fact \(f\in F'\): for each \(m\), the image of \(F'\) in \(R_m\) is exactly \(R_m'\); the nested compact sets of lifts in \(F'\) of the compatible second coordinates therefore have nonempty intersection, and uniqueness in (25) identifies that lift with \(f\).

The two cycle words are trivial in every \(R_m\), hence in \(F\). The endomorphism \(\phi(x)=x^\lambda\), \(\phi(y)=f^{-1}y^\lambda f\) is defined by freeness and preserves every \(K_m\). Its induced map \(\phi_m\) is an automorphism of every \(R_m\). A kernel element of \(\phi\) maps to the identity in every \(R_m\), proving injectivity. For \(v\in F\), the compact sets

\[
\{u\in F:\phi(u)\equiv v\pmod{K_m}\}
\]

are nonempty by surjectivity of \(\phi_m\) and are nested. Their intersection supplies an actual \(u\) with \(\phi(u)=v\). This proves surjectivity. A continuous bijection of the compact group \(F\) with itself is a homeomorphism, so \(\phi\) is a continuous automorphism as required.

Conversely, every element of \(H\) supplies compatible members of \(A_m\). Both constructions use the coordinate maps in the stated topology, proving (30). For \(A_m^{(1)}\), the multiplier is 1 modulo every \(l_m\), hence is exactly 1; the same proof gives the second isomorphism in (30).

### 6.4. The exact finite-image formula

For a fixed \(m\), let \(r_{n,m}\) denote reduction, and let \(r_m\) denote actual reduction from \(H\). Then

\[
r_m(H)=\bigcap_{n\geq m}r_{n,m}(A_n),
\tag{31}
\]

and, with the multiplier-one tests,

\[
r_m(H_1)=\bigcap_{n\geq m}r_{n,m}(A_n^{(1)}).
\tag{32}
\]

One inclusion follows from reduction of an actual element. For the reverse inclusion, a fixed member of the right side has a nonempty finite set of lifts at every level \(n\). These fibers form an inverse system. For any finite list of compatibility requirements, a lift at the largest involved level and its reductions satisfy all those requirements. The closed compatibility conditions therefore have the finite intersection property in the compact product of the finite fibers. Their intersection gives a compatible family, and (30) supplies the actual element. This proves (31)–(32) without surjectivity of the bonding maps.

Equations (31)–(32), rather than membership in a single \(A_m\), are the proven full realization tests. The inverse-limit characterization in [DG], Theorem 5.2 and Corollary 5.4, gives the corresponding all-refinement test in its braid-shadow formulation. The argument above derives a version directly from the target's free-group definitions.

## 7. Every actual quadratic character has a finite description

The following makes precise the role of actual finite images in the character question. For \(g\in H\), let \(\bar\phi_{g,m}\in\operatorname{Aut}(R_m)\) be the induced automorphism. Define the finite group

\[
U_m=(\mathbf Z/l_m\mathbf Z)^{\times}
\times\bigl(R_m'\rtimes\operatorname{Aut}(R_m)\bigr),
\]

where \((b,\alpha)(b',\alpha')=(b\alpha(b'),\alpha\alpha')\). The explicit continuous homomorphism

\[
\rho_m:H\to U_m,
\qquad
g\longmapsto
\bigl(\lambda_g\bmod l_m,\ f_g\bmod K_m,\ \bar\phi_{g,m}\bigr)
\tag{33}
\]

is a homomorphism by the multiplication law supplied in the target. The fully invariant kernels ensure that all automorphisms in (33) are defined.

The kernels of (33) form a neighborhood basis at the identity of \(H\). Indeed, \(\rho_m(g)=1\) is equivalent to the first coordinate being 1 and the second coordinate being 1; these also make the induced automorphism the identity. The moduli and kernels are cofinal in the coordinate topology by (25).

Put \(D_m=\rho_m(H)\), \(B_m=\rho_m(G)\). For each continuous character \(\theta\) of \(H\), its open kernel contains some \(\ker\rho_m\). It therefore factors uniquely as

\[
H\xrightarrow{\rho_m}D_m\xrightarrow{\bar\theta}\mathbf F_2.
\tag{34}
\]

For \(\theta\in V_G\), the second map in (34) vanishes on \(B_m\). Conversely, every such finite character pulls back to a member of \(V_G\). This gives an exact finite description of the character space using the actual images \(D_m\).

The projection forgetting \(\bar\phi_{g,m}\) identifies \(D_m\) with \(r_m(H)\), since the automorphism is determined by the first two coordinates. Thus the values of \(D_m\), and of its multiplier-one image, are controlled by (31)–(32). A character on a larger finite test group or permutation model yields a nonzero character of \(H_1\) only through its restriction to this actual image. This last restriction must be computed or proved nonzero; it is not supplied by the size of that finite model.

## 8. Failed route, correction, and outstanding proof obligation

The first route examined the finite models in Guillot's papers. The groups computed there can have many quadratic quotients. The missing step was a proof that the necessary elements occur in the actual image of the full \(H_1\), independently in all desired coordinates. No such lifting result was obtained.

There is a published concrete warning within that framework: [Gu], Proposition 3.1 and the immediately following paragraph, compute a nontrivial order-two \(\mathrm{GT}_1(D_n)\) for odd \(n\), while the maps from the full inverse limit factor through \(\mathrm{GT}_1(D_{4n})=1\). The displayed refinement map kills that finite order-two possibility. This observation was used to identify a proof obligation, not to assert a result about the target's unspecified characters.

The second route attacked the full equations. It produced the exact formula (19), the explicit obstruction (23), and the complete inverse-limit construction (30). It did not produce a compatible family outside the part annihilated by every character vanishing on \(G\). In particular, the following statements remain unproved in this record:

- existence of one nonzero element of \(V_G\);
- existence of infinitely many independent elements of \(V_G\), the precise requirement (12);
- the proposed prime-indexed surjection from \(H_1\);
- the asserted positive lower bound on \(\dim V_{\mathbf Q}\), beyond its inclusion of any eventually established \(V_G\);
- properness of \(G\subset H\).

All the countability bounds, the quotient and duality morphisms, the class-two formula, the finite obstruction, and the all-refinement criteria in this record are proved without these assertions. The rigorous correction established here is to the finite-realization inference: a single finite cycle-and-invertibility solution does not give an actual element of \(H_1\), and (23) exhibits its failed lift explicitly. The target theorem itself remains undecided by this reconstruction.

## References opened and used

- **[HS]** David Harbater and Leila Schneps, *Fundamental groups of moduli and the Grothendieck–Teichmüller group*, Transactions of the American Mathematical Society **352** (2000), 3117–3148. [Author PDF](https://webusers.imj-prg.fr/~leila.schneps/HS.pdf). Exact used locators: Section 0.1, author-PDF page 3 (the Galois embedding); Section 0.2, author-PDF pages 4–5 (based lift and cyclotomic multiplier).
- **[Gu]** Pierre Guillot, *The Grothendieck–Teichmüller group of a finite group and \(G\)-dessins d'enfants*, arXiv:1407.3112v3 (3 December 2015), published in *Symmetry in Graphs, Maps, and Polytopes*, Springer Proceedings in Mathematics & Statistics **159** (2016). [Opened PDF](https://arxiv.org/pdf/1407.3112). Exact used locators: Section 2.4, author-PDF page 6 (Kronecker–Weber form); Proposition 3.1 and following paragraph, author-PDF page 9 (finite order-two values and their vanishing under refinement). Section 7, author-PDF pages 24–25, was also read as context for the character question.
- **[DG]** Vasily A. Dolgushev and Jacob J. Guynee, *GT-shadows for the gentle version of the Grothendieck–Teichmueller group*, arXiv:2401.06870v2 (29 January 2024); Journal of Pure and Applied Algebra (2025), article 107819. [Opened HTML](https://arxiv.org/html/2401.06870v2), [cached PDF source](https://arxiv.org/pdf/2401.06870v2). Exact used locators: Remark 2.9 (surjectivity of the multiplier), Theorem 5.2 and Corollary 5.4 (inverse limit and all-refinement realization criterion), Proposition 5.5 (comparison with the two-cycle/three-cycle definition).

The external source files are kept only under `tmp/external/blind_quadratic_third/`, outside the deliverable tree. A further exploratory source and search-result exposure are listed in the separate exposure record.
