# Blind reconstruction of peripheral lifting

## Record and outcome

- Date: 30 November 2026.
- Worker: `/root/blind_peripheral`.
- Model: OpenAI GPT-6 Astra Pro.
- Reasoning-effort setting: not exposed to this worker; no setting is asserted.
- Input: the theorem statement supplied by the parent, reproduced below.
- Proof exposure: no existing source proof, returns proof, historical proof check, or paper working file was opened. The only local operation preceding creation of this record was creation of its destination directory. A live-agent inventory exposed filenames and an inventory worker's disclosure of its own proof exposure; it exposed no mathematical proof. Web search returned a recent preprint title/abstract asserting a peripheral-endomorphism result; its proof was not opened or used. All arguments below were reconstructed independently from the supplied statement.
- Independent assistance: child `/root/blind_peripheral/finite_obstruction` received the statement and an explicit instruction not to inspect any local file or prior proof. It checked the finite character argument and supplied an independently developed finite-intertwiner construction. It did not inspect the separate finite example discussed elsewhere in the project.
- **Outcome: the stated theorem is proved below.** The proof includes the prescribed conjugators, the modular torsion relations, compactness, surjectivity, injectivity, and the requested exact choice of one identity conjugator.

This record gives a mathematical reconstruction and a high-level account of the actual approaches tried. It does not reproduce private scratch deliberations.

## 1. Statement supplied for the blind reconstruction

Let \(\Lambda\) be either the free profinite group on \(x_1,x_2\), or the profinite completion of

\[
\langle x_1,x_2\mid x_1^2=x_2^3=1\rangle=C_2*C_3.
\]

Put \(x_3=(x_1x_2)^{-1}\). Let \(U\) be a closed normal subgroup of \(\Lambda\), and let

\[
R=\bigcap_{n\geq 1}\gamma_n(U),\qquad
\overline\Lambda=\Lambda/R,\qquad
\pi:\Lambda\longrightarrow\overline\Lambda,
\]

where every lower-central term is closed. A continuous automorphism \(\alpha\) of \(\overline\Lambda\) and specified elements \(\overline c_i\in\overline\Lambda\) satisfy

\[
\alpha(\pi(x_i))=\overline c_i\pi(x_i)\overline c_i^{-1}
\quad(i=1,2,3).
\]

The assertion is that there are a continuous automorphism \(\Phi\) of \(\Lambda\) and elements \(c_i\in\Lambda\) with

\[
\pi\Phi=\alpha\pi,\qquad
\pi(c_i)=\overline c_i,\qquad
\Phi(x_i)=c_i x_i c_i^{-1}.
\]

For a specified index \(j\) with \(\overline c_j=1\), the lift can satisfy \(c_j=1\).

## 2. Actual sequence of approaches and the point that closed the proof

1. **Finite embedding problems.** I first separated the unconstrained lifting of a generating pair from the equation
   \[
   \prod_{i=1}^3 c_i x_i c_i^{-1}=1.
   \]
   An unconstrained generating-pair lift leaves this equation and its specified conjugator cosets unresolved. No appeal to such a lift is used below.

2. **Elementary abelian correction.** The finite correction map for an abelian kernel is governed by commutators and coinvariants. This accounts for the abelian layers, but a proof covering arbitrary finite residual kernels still needed a mechanism for nonabelian character contributions. The child found the relevant warning in Guralnick–Tiep, Proposition 6.1: there are prescribed local classes in a finite extension for which product-one lifting fails. That example does not satisfy the entire input of the present theorem. It prevented treating the abelian calculation as a proof for all kernels.

3. **Automorphism step settled independently.** A finite covering argument showed that a continuous endomorphism of either ambient group which sends all three specified peripheral elements to conjugates is surjective. For the free group, the three selected degree-one boundary lifts exhaust the boundary by its unique homology relation. For the modular group, homology over \(\mathbb F_5\) kills the two cone classes and forces the selected degree-one cusp to be the unique cusp. The full argument is in Section 7.

4. **Character decomposition of the exact conjugator count.** Averaging each conjugate over the residual kernel produces elements centralizing its group algebra. The quotient triple generates the quotient group, so every irreducible kernel character which is moved by that quotient contributes zero. This identifies precisely the surviving terms: invariant irreducible kernel characters.

5. **The scalar phase resolved by an explicit finite group.** For each surviving character, the finite intertwiner group constructed in Section 4 carries an honest linear representation. Its quotient by the graph of the kernel representation is a finite central extension. The relation \(R=\overline{[R,U]}\) makes every relevant central quotient kill \(R\). Consequently both averaged products lie literally in the same kernel group algebra. Schur averaging makes their character contributions equal, with no unaccounted scalar phase.

6. **Assembly.** Equality with the original, positive finite count gives nonempty finite congruence solution sets. Their finite-intersection property in \(R^3\) gives the exact three conjugators. The peripheral endomorphism is an automorphism by the covering argument and the elementary finite-generation proof of injectivity. An explicit inner conjugation gives the requested \(c_j=1\).

The finite character proof was independently stress-tested by the child. It found no remaining gap in the construction, the modular order adjustment, the scalar comparison, or the vanishing of the noninvariant terms.

## 3. Residual identities used in the proof

Let \(q:\Lambda\twoheadrightarrow G\) be any finite quotient. Set

\[
N=q(U),\qquad K=q(R).
\]

Continuous images of the closed lower-central terms satisfy

\[
q(\gamma_n(U))=\gamma_n(N).
\]

Moreover,

\[
q\left(\bigcap_n\gamma_n(U)\right)
=\bigcap_nq(\gamma_n(U)).
\tag{3.1}
\]

To verify the nontrivial inclusion in (3.1), take an element \(g\) of the right side. The nonempty compact sets

\[
q^{-1}(g)\cap\gamma_n(U)
\]

are nested. Their intersection is nonempty and maps to \(g\).

The lower-central series of the finite group \(N\) stabilizes. Therefore

\[
K=\gamma_\infty(N),\qquad [K,N]=K,
\qquad N/K\text{ is nilpotent}.
\tag{3.2}
\]

Here and below commutators of subgroups in a profinite group mean the closed subgroup they generate. We also have the exact profinite identity

\[
R=\overline{[R,U]}.
\tag{3.3}
\]

Indeed, the inclusion from right to left follows from normality of the lower-central terms. In every finite quotient, (3.2) gives

\[
q\bigl(\overline{[R,U]}\bigr)=[q(R),q(U)]=[K,N]=K=q(R).
\]

Two closed subgroups of a profinite group having the same image in every finite quotient are equal: a point outside a closed subgroup has an open coset disjoint from that subgroup. This proves (3.3).

One direct consequence will be used repeatedly. Suppose a finite homomorphism \(f:\Lambda\to E\) is followed by a quotient \(E\to B\), and the image of \(R\) in \(B\) is central. The image of (3.3) in \(B\) is

\[
f_B(R)=[f_B(R),f_B(U)]=1.
\tag{3.4}
\]

Every use of the central quotient below is an instance of this explicit identity.

## 4. A finite intertwiner group for each surviving character

Continue to fix \(q:\Lambda\twoheadrightarrow G\), and write

\[
a_i=q(x_i),\qquad Q=G/K.
\]

Let \(\chi\in\operatorname{Irr}(K)\) be invariant under conjugation by \(G\), and choose an irreducible complex representation

\[
\rho:K\longrightarrow\operatorname{GL}(V),\qquad d=\dim V,
\]

with character \(\chi\).

### 4.1. The determinant of the kernel representation

The character invariance says that \(\rho\circ\operatorname{Ad}(g)\) is equivalent to \(\rho\) for every \(g\in G\). Hence \(\det\rho:K\to\mathbb C^\times\) is invariant under \(G\), and in particular under \(N\). It kills \([K,N]\). Equation (3.2) now gives

\[
\det\rho(k)=1\qquad(k\in K).
\tag{4.1}
\]

### 4.2. Intertwiners and the finite determinant condition

Define

\[
I_\rho=
\{(g,A)\in G\times\operatorname{GL}(V):
A\rho(k)A^{-1}=\rho(gkg^{-1})\ \text{for every }k\in K\}.
\]

Multiplication is componentwise. The map \(I_\rho\to G\) is surjective because \(\chi\) is \(G\)-invariant. Schur's lemma says that two matrices over the same \(g\) differ by a nonzero scalar.

Use \(m=1\) for the free profinite group and \(m=6\) for the modular group, and let \(\mu_m\) denote the complex \(m\)-th roots of unity. Set

\[
E_\rho=\{(g,A)\in I_\rho:\det A\in\mu_m\}.
\tag{4.2}
\]

This is a subgroup. Over a fixed \(g\), multiplying one intertwiner by a scalar changes its determinant by the \(d\)-th power of that scalar. There are exactly \(md\) choices satisfying (4.2). Thus

\[
|E_\rho|=md\,|G|,
\]

and \(E_\rho\to G\) is a finite central extension with scalar kernel

\[
Z_\rho=\{(1,\lambda I):\lambda^{md}=1\}.
\]

By (4.1), the graph

\[
\widetilde K=\{(k,\rho(k)):k\in K\}
\tag{4.3}
\]

is a subgroup of \(E_\rho\). It is normal, because the defining intertwiner equation gives

\[
(g,A)(k,\rho(k))(g,A)^{-1}
=(gkg^{-1},\rho(gkg^{-1})).
\]

Every element over \(k\in K\) is uniquely of the form

\[
(k,\rho(k))(1,\lambda I).
\]

It follows that

\[
B_\rho=E_\rho/\widetilde K\longrightarrow Q
\tag{4.4}
\]

is a finite central extension. The map

\[
E_\rho\longrightarrow G\times_Q B_\rho,
\qquad e\longmapsto(\operatorname{pr}_G(e),e\widetilde K)
\]

is an isomorphism: it is injective since \(Z_\rho\cap\widetilde K=1\), and its two sides have the same finite cardinality. This supplies the exact fiber-product morphism when that formulation is desired.

### 4.3. A homomorphism from the stated ambient group

Choose implementing matrices \(S_1,S_2\) above \(a_1,a_2\).

For the free profinite group, rescale each matrix to determinant one. The two chosen elements of \(E_\rho\) give a continuous homomorphism

\[
F_\rho:\Lambda\longrightarrow E_\rho,
\qquad x_j\longmapsto(a_j,S_j),\quad j=1,2.
\tag{4.5}
\]

For the modular group, \(a_1^2=a_2^3=1\). The matrices \(S_1^2\) and \(S_2^3\) commute with \(\rho(K)\), so Schur's lemma makes each scalar. Choose scalar roots to rescale the matrices so that

\[
S_1^2=I,\qquad S_2^3=I.
\tag{4.6}
\]

Their determinants lie in \(\mu_2\) and \(\mu_3\), respectively, hence in \(\mu_6\). Consequently the two elements in (4.5) belong to the chosen finite \(E_\rho\) and satisfy the exact defining relations. The homomorphism from \(C_2*C_3\) extends to its profinite completion, yielding (4.5) in this case as well.

In both cases put

\[
S_3=(S_1S_2)^{-1}.
\]

Then

\[
F_\rho(x_i)=(a_i,S_i),\qquad S_1S_2S_3=I,
\qquad \operatorname{pr}_G F_\rho=q.
\tag{4.7}
\]

### 4.4. Exact behavior on the residual kernel

The composite \(\Lambda\to E_\rho\to B_\rho\) maps \(R\) into the central kernel of (4.4), since \(q(R)=K\). Equation (3.4) therefore makes this composite kill \(R\). Thus

\[
F_\rho(R)\subseteq\widetilde K,
\quad\text{and in fact}\quad
F_\rho(r)=(q(r),\rho(q(r)))\quad(r\in R).
\tag{4.8}
\]

Equation (4.8) is the step which controls all scalar phases. It is an equality in the explicitly constructed finite group, not an equality only in a projective representation.

## 5. Equality of the exact finite conjugator counts

Choose, once and for all, lifts \(d_i\in\Lambda\) of the specified \(\overline c_i\). Define

\[
W=\prod_{i=1}^3 d_i x_i d_i^{-1}.
\]

The displayed hypotheses for \(\alpha\) give

\[
\pi(W)=\prod_{i=1}^3\alpha(\pi(x_i))
=\alpha(\pi(x_1x_2x_3))=1,
\]

so

\[
W\in R.
\tag{5.1}
\]

In the fixed finite quotient write

\[
b_i=q(d_i)a_iq(d_i)^{-1}.
\]

The images of \(b_1,b_2\) generate \(Q\): they are the images of the topological generators \(\pi(x_1),\pi(x_2)\) under the surjection

\[
\overline\Lambda\xrightarrow{\alpha}\overline\Lambda
\longrightarrow Q.
\tag{5.2}
\]

For any \(g\in G\), define its \(K\)-conjugation sum in the complex group algebra by

\[
Z(g)=\sum_{k\in K}kgk^{-1}\in\mathbb C[G].
\]

Each \(Z(g)\) commutes with \(\mathbb C[K]\). Both products

\[
P_a=Z(a_1)Z(a_2)Z(a_3),\qquad
P_b=Z(b_1)Z(b_2)Z(b_3)
\tag{5.3}
\]

belong to \(\mathbb C[K]\), because the product of the three supporting cosets is the identity coset in \(Q\).

The coefficient of the identity in \(P_b\) is exactly

\[
T_b=
\#\left\{(k_1,k_2,k_3)\in K^3:
\prod_{i=1}^3k_i b_i k_i^{-1}=1\right\}.
\tag{5.4}
\]

Let \(T_a\) denote the same count for the original triple \(a_i\). We prove

\[
T_b=T_a\geq1.
\tag{5.5}
\]

### 5.1. Noninvariant irreducible characters contribute zero

Let \(e_\chi\) be the primitive central idempotent of \(\mathbb C[K]\) associated to \(\chi\in\operatorname{Irr}(K)\). A conjugation sum \(Z(g)\) commutes with \(e_\chi\), and its support in \(Kg\) gives

\[
Z(g)e_\chi=e_{g\cdot\chi}Z(g).
\]

Consequently \(e_\chi Z(g)=0\) whenever \(g\) moves \(\chi\), by the orthogonality of distinct primitive central idempotents.

Conjugation by \(K\) fixes every irreducible character of \(K\). The action on \(\operatorname{Irr}(K)\) thus factors through \(Q\). Since the images of the \(b_i\) generate \(Q\), every character which is not \(G\)-invariant is moved by at least one \(b_i\). All factors in (5.3) commute with \(e_\chi\), so

\[
e_\chi P_b=0.
\]

The original \(a_i\) generate \(G\), and the same argument gives \(e_\chi P_a=0\). Therefore

\[
\chi(P_b)=\chi(P_a)=0
\quad\text{for every noninvariant }\chi.
\tag{5.6}
\]

### 5.2. Each invariant contribution is unchanged

Fix a \(G\)-invariant \(\chi\), and use the representation and finite group of Section 4. Write

\[
F_\rho(d_i)=(q(d_i),D_i),\qquad
B_i=D_iS_iD_i^{-1}.
\]

The elements

\[
\widetilde b_i=(b_i,B_i)
=F_\rho(d_i)F_\rho(x_i)F_\rho(d_i)^{-1}
\]

have product \(F_\rho(W)\in\widetilde K\), by (5.1) and (4.8). Their product is therefore the identity in \(B_\rho\).

Replace \(k_i\in K\) by its graph lift \((k_i,\rho(k_i))\). For every tuple \((k_1,k_2,k_3)\), the product of the three conjugates of \(\widetilde b_i\) still belongs to \(\widetilde K\). Its first coordinate is \(\prod_i k_i b_i k_i^{-1}\); its second coordinate is consequently exactly

\[
\rho\left(\prod_i k_i b_i k_i^{-1}\right).
\tag{5.7}
\]

Summing (5.7) over all tuples gives

\[
\rho(P_b)=
\prod_{i=1}^3
\left(\sum_{k\in K}\rho(k)B_i\rho(k)^{-1}\right).
\tag{5.8}
\]

For any matrix \(A\), the sum \(\sum_k\rho(k)A\rho(k)^{-1}\) commutes with the irreducible representation \(\rho(K)\). Schur's lemma and its trace therefore give the exact averaging formula

\[
\sum_{k\in K}\rho(k)A\rho(k)^{-1}
=\frac{|K|\operatorname{tr}(A)}{d}I.
\tag{5.9}
\]

Apply this to (5.8), and take the trace:

\[
\chi(P_b)=
\frac{|K|^3}{d^2}
\prod_{i=1}^3\operatorname{tr}(B_i).
\tag{5.10}
\]

Each \(B_i\) is conjugate to \(S_i\), so its trace is \(\operatorname{tr}(S_i)\). The same calculation for the original triple uses \(S_1S_2S_3=I\) and yields

\[
\chi(P_a)=
\frac{|K|^3}{d^2}
\prod_{i=1}^3\operatorname{tr}(S_i)
=\chi(P_b).
\tag{5.11}
\]

The group \(E_\rho\) may depend on \(\chi\). Equations (5.10)–(5.11) compare the contribution of that one character in the fixed algebra \(\mathbb C[K]\); no common choice of auxiliary group for all characters is required.

### 5.3. Recover the integer count

For \(P\in\mathbb C[K]\), its identity coefficient is the regular trace divided by \(|K|\). The regular representation decomposes as \(\bigoplus_\chi \chi(1)\rho_\chi\), and hence

\[
[1]P=\frac1{|K|}\sum_{\chi\in\operatorname{Irr}(K)}
\chi(1)\chi(P).
\tag{5.12}
\]

Equations (5.6) and (5.11) make (5.12) equal for \(P_a\) and \(P_b\). This proves \(T_b=T_a\). The original product \(a_1a_2a_3=1\) supplies the tuple \((1,1,1)\), so \(T_a\geq1\). This completes (5.5).

## 6. Compactness gives the specified exact conjugators

Let \(M\) range over the open normal subgroups of \(\Lambda\), and apply Section 5 to \(G=\Lambda/M\). Since \(q(R)=K\), every \(k_i\) in a counted solution is the image of some \(r_i\in R\).

Define the closed subset of the compact space \(R^3\)

\[
\mathcal S_M=
\left\{(r_1,r_2,r_3):
\prod_{i=1}^3(r_id_i)x_i(r_id_i)^{-1}\in M\right\}.
\]

The positive count proves \(\mathcal S_M\ne\varnothing\). Also

\[
\mathcal S_{M_1}\cap\cdots\cap\mathcal S_{M_t}
=\mathcal S_{M_1\cap\cdots\cap M_t}.
\]

The family has the finite-intersection property. Choose a tuple in its total intersection and put

\[
c_i=r_i d_i.
\]

Because \(\bigcap_M M=1\), it satisfies

\[
\prod_{i=1}^3c_i x_i c_i^{-1}=1,
\qquad \pi(c_i)=\overline c_i.
\tag{6.1}
\]

Define \(\Phi\) on the two generators by

\[
\Phi(x_1)=c_1x_1c_1^{-1},\qquad
\Phi(x_2)=c_2x_2c_2^{-1}.
\]

The universal property gives a continuous endomorphism of the free profinite group. For the modular group, the two images satisfy the exact relations of orders dividing two and three, so its presentation and profinite completion give the continuous endomorphism. Equation (6.1) gives the required formula for \(x_3\). Equality on the two topological generators also gives

\[
\pi\Phi=\alpha\pi.
\tag{6.2}
\]

## 7. The peripheral endomorphism is an automorphism

### 7.1. Finite-index subgroups and their homology

Write \(D=F_2\) or \(D=C_2*C_3\), as appropriate, with the displayed discrete generators. Its image is dense in \(\Lambda\).

Let \(V\) be an open subgroup of \(\Lambda\), and let \(D_V=D\cap V\). The index of \(D_V\) in \(D\) is \([\Lambda:V]\). The full profinite topology of \(D_V\) is induced by \(D\): for every finite-index normal subgroup of \(D_V\), its core in \(D\) is finite-index and normal in \(D\). Consequently

\[
\widehat{D_V}\cong V,
\qquad
H_1(D_V;\mathbb F_\ell)
\cong V/\overline{[V,V]V^\ell}.
\tag{7.1}
\]

For an orientable connected compact surface with boundary components \(\delta_1,\ldots,\delta_b\), the kernel of their map into first homology over any field is exactly

\[
\mathbb F(1,\ldots,1).
\tag{7.2}
\]

This follows directly from the homology sequence of the pair: \(H_2(S)=0\), \(H_2(S,\partial S)\cong\mathbb F\), and the boundary of its oriented fundamental class is \(\delta_1+\cdots+\delta_b\). The corresponding orientable orbifold statement over \(\mathbb F_5\), with cone orders two or three, follows from its presentation: the cone classes vanish, and the sole relation among boundary classes is again their total sum.

### 7.2. Free profinite group

Place \(\Phi(\Lambda)\) inside an open subgroup \(V\). The group \(D_V\) is the fundamental group of the connected finite cover of the pair of pants associated to \(V\).

For each \(i\), choose \(t_i\in D\) with \(c_i\in Vt_i\). Writing \(c_i=v_it_i\), we have

\[
\Phi(x_i)=v_i(t_ix_it_i^{-1})v_i^{-1}.
\]

Thus \(t_ix_it_i^{-1}\in D_V\). It represents a boundary component of degree one above the \(i\)-th boundary of the pair of pants. These three boundary components are distinct, since they lie above different base boundaries. Their classes are the classes of \(\Phi(x_i)\) under (7.1).

The relation \(\Phi(x_1)\Phi(x_2)\Phi(x_3)=1\) makes the sum of these three boundary classes zero. By (7.2), their coefficient vector—one on the three selected components and zero on every other boundary component—is a multiple of the all-ones vector. Its selected entries are one, so every boundary component is selected.

Above each of the three base boundary circles there is therefore exactly one boundary component, of degree one. The degree of a covering equals the sum of the boundary degrees above any fixed base boundary. Hence \([\Lambda:V]=1\).

The compact image \(\Phi(\Lambda)\) is closed. A proper closed subgroup is contained in a proper open subgroup, by separation in a finite quotient. The conclusion for every open \(V\) containing that image therefore proves

\[
\Phi(\Lambda)=\Lambda.
\tag{7.3}
\]

### 7.3. The modular group

Realize \(C_2*C_3\) as the orbifold fundamental group of an oriented disc with cone points of orders two and three and one boundary component. The boundary element is \(x_3=(x_1x_2)^{-1}\).

For an open subgroup \(V\) containing \(\Phi(\Lambda)\), the subgroup \(D_V\) corresponds to a connected finite orbifold cover. Its cone orders divide two or three. As in the preceding subsection, \(\Phi(x_3)\) is conjugate inside \(V\) to a degree-one boundary element of this cover.

Use homology over \(\mathbb F_5\). The elements \(\Phi(x_1)\) and \(\Phi(x_2)\) have orders dividing two and three, respectively, so their homology classes vanish. The product relation therefore makes the selected degree-one boundary class vanish. In the presentation of the covering orbifold, all cone classes vanish over \(\mathbb F_5\), and (7.2) applies to the boundary classes. A single boundary class is zero only when it is the unique boundary component: its coefficient vector has one selected entry and all other entries zero, and must be a multiple of the all-ones vector.

Thus the cover has exactly one boundary component, of degree one. The sum of boundary degrees above the base boundary is its degree, so again \([\Lambda:V]=1\). The closed-image argument proves (7.3) in this case.

### 7.4. Injectivity from finite generation

For the present two-generator profinite group, there are finitely many open normal subgroups of any bounded index. Indeed, each quotient of index at most \(n\) acts on at most \(n\) points, and a homomorphism into a fixed finite symmetric group is determined by the two generators.

Let \(J_n\) be the intersection of all open normal subgroups of index at most \(n\). Surjectivity of \(\Phi\) makes inverse image an injective self-map of this finite family, preserving each index. It is therefore a permutation of the family, and

\[
\Phi^{-1}(J_n)=J_n.
\]

Every element of \(\ker\Phi\) belongs to every \(J_n\). Their intersection is trivial, so \(\ker\Phi=1\). A continuous bijection of a compact space onto a Hausdorff space is a homeomorphism. Hence \(\Phi\) is a continuous automorphism.

## 8. One specified identity conjugator can be exactly one

Fix the requested index \(j\) with \(\overline c_j=1\). The construction already gives \(c_j\in R\). Define the explicit automorphism and conjugators

\[
\Phi'=\operatorname{Ad}(c_j^{-1})\circ\Phi,
\qquad c_i'=c_j^{-1}c_i.
\]

Then

\[
c_j'=1,\qquad
\pi(c_i')=\overline c_i,
\qquad
\Phi'(x_i)=c_i'x_i(c_i')^{-1}.
\]

Since \(\pi(c_j)=1\), equation (6.2) gives

\[
\pi\Phi'=\alpha\pi.
\]

This proves the final clause with the exact required morphism. The theorem is complete.

## 9. Dependencies, references, and limits of this record

The proof above supplies the finite central extension and all scalar comparisons explicitly. Its mathematical background is finite-dimensional complex representation theory (complete reducibility, Schur's lemma, and the regular representation), elementary profinite compactness, the universal property of profinite completion, finite covering spaces, and the homology relation among the boundary components of an orientable surface. No lifting theorem or unpublished peripheral theorem is invoked.

The following primary sources were encountered during the blind attempt:

1. Robert Guralnick and Pham Huu Tiep, *Lifting in Frattini Covers and A Characterization of Finite Solvable Groups*, arXiv:1112.4559, submitted 20 December 2011; published in *Journal für die reine und angewandte Mathematik* 708 (2015), 49–72, DOI 10.1515/crelle-2013-0085. The child consulted Proposition 6.1, printed pp. 18–19 of version 1, as an obstruction to a blanket local-class lifting argument. This worker opened the paper's arXiv abstract page. This result is a diagnostic reference and is not a premise of the proof above. URL: <https://arxiv.org/abs/1112.4559>; PDF: <https://arxiv.org/pdf/1112.4559>.

2. Vladimir Turaev, *On certain enumeration problems in two-dimensional topology*, Mathematical Research Letters 16 (2009), 515–529; arXiv:0804.1489. A search result exposed the character-theoretic enumeration formula and the discussion of homological obstructions. Direct PDF retrieval was blocked. The explicit finite-intertwiner proof above was developed separately and does not invoke Turaev's formula. URL: <https://arxiv.org/abs/0804.1489>; DOI: <https://doi.org/10.4310/MRL.2009.v16.n3.a11>.

3. Allen Hatcher, *Algebraic Topology*, Cambridge University Press, 2002, author's official electronic edition. The author's book page was opened for the standard covering-space and relative-homology background; the specific boundary calculation is included in Section 7. URL: <https://pi.math.cornell.edu/~hatcher/AT/ATpage.html>.

The proof has been checked algebraically by the worker and its independently tasked child. No numerical experiment is needed for the character-count identity, and none was substituted for that identity. No comparison with the existing paper proof has been performed at this blind stage.
