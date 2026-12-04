# Paper04: independent geometric reconstruction bridge

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent review_s6_123. Date: 3 December 2026.

## 0. Exposure and relation to the arithmetic freeze

This continues RECON_ARITHMETIC_BLIND_REVIEW.md, which was frozen at 10:27:37 UTC with the arithmetic conclusions established and R(E) explicitly left open. **No Paper04 manuscript proof has been opened.** The following argument was reconstructed from the target statement, the already frozen arithmetic conclusions, and the external literature listed below.

After the arithmetic freeze, this reviewer opened the primary statements of Jarden–Petersen Theorem C(b), Asayama–Taguchi Proposition 3.3, and Asayama Theorem 1.4; Carlson–Haine–Wolf's reconstruction criterion, rigidity, point maps, Kummer sequences and amenability argument; Spieß–Szamuely's generalized Albanese construction and Proposition 4.3; Milne's Barsotti–Weil statement; and Conrad–Feng's construction of Weil duality. Carlson–Stix's point-theoretic/generalized-Jacobian discussion was also consulted as an external source. A MathOverflow answer was used solely to locate the primary Conrad–Feng notes; the proof below uses the primary source and an explicit cocycle calculation.

The curve version, the general Albanese version, and the finite-level extension calculation were sent to the coordinator for separate targeted checking before this file was saved. No Paper04 argument was supplied. At this writing that response is pending.

## 1. Precise sufficient hypotheses

Let k be a characteristic-zero field satisfying the following conditions, also after every finite extension:

1. The Kummer map on every semiabelian variety is injective, equivalently there are no nonzero points divisible by every positive integer.
2. The element 2 satisfies (S): if b belongs to L^times and alpha belongs to Zhat, then
   \[
   \kappa_L(b)=\alpha\kappa_L(2)
   \quad\Longrightarrow\quad
   \alpha\in\mathbf Z
   \]
   for every finite L/k.

The independent arithmetic proof gives these hypotheses for k=E, for every finite E over the almost-everywhere sampled fixed field. It in fact proves the scalar condition for every nontorsion element.

We prove R(k). The proof does not assume that the Tate module of Pic(X) vanishes for an open variety X. In particular, it does not infer that vanishing merely from Kummer faithfulness.

## 2. External geometric interfaces and their exact scope

Carlson, Haine, and Wolf (2024), Theorem 4.18, especially (1) and (5), reduce R(k) to the following assertion: for a regular connected affine finite-type k-scheme X with x_0 in X(k), every pinned relative geometric morphism

\[
\phi:X_{\mathrm{et}}\longrightarrow(\mathbf G_m)_{\mathrm{et}}
\]

has a geometric point function induced by a k-morphism X to G_m. Characteristic zero identifies absolute weak normalization with seminormalization, and a regular X is already absolutely weakly normal. Their Proposition 2.22 supplies the rigidity needed to obtain an equivalence of groupoids, rather than only a statement about isomorphism classes.

Their Proposition 3.6 supplies, for every algebraic L/k, a point map

\[
\phi(L):X(L)\longrightarrow L^\times,
\]

compatible with extension of fields and Galois action. Its construction is relative to the specified structural natural isomorphism. Pullback of Kummer classes is compatible with evaluation at these points.

Let B=Alb_X be the generalized Albanese semiabelian variety, pointed by the morphism

\[
\iota:X\longrightarrow B,\qquad \iota(x_0)=0.
\]

The required generalized Albanese universal property is recorded in Spieß and Szamuely (2000), Section 3, author pages 4–5. Their Proposition 4.3, author page 10 in arXiv:math/0009017v1, gives a natural exact sequence over an algebraically closed field:

\[
0\longrightarrow D\longrightarrow
\pi_1(X_{\bar k})^{\mathrm{ab}}
\longrightarrow T(B)\longrightarrow0,
\tag{1}
\]

where D is finite. We use characteristic zero, so tame and full étale fundamental groups agree. The smooth compactification required there exists for the present smooth quasi-projective X in characteristic zero. The sequence is natural, hence Galois-equivariant.

Finally, the Barsotti–Weil isomorphism

\[
\operatorname{Ext}^1_k(A,\mathbf G_m)\simeq A^\vee(k)
\tag{2}
\]

for an abelian variety A is Milne (2008), Chapter I, Proposition 9.3, printed page 41/PDF page 47. The relevant Weil duality and its line-bundle construction are Conrad and Feng (2015), Theorem 8.1.3 and Section 8.2, printed/PDF pages 79–84. The finite-level extension-to-Kummer calculation needed below is given explicitly in Section 6; it is not asserted merely by citing a rational splitting principle.

## 3. Normalize the pinned map and factor its geometric character

A regular connected finite-type scheme over the perfect field k is smooth and integral. Its rational point implies geometric connectedness, so the generalized Albanese above applies.

Put a_0=phi(k)(x_0). Compose phi with multiplication by a_0^{-1} on G_m, and write phi again for the resulting normalized map. Thus phi(x_0)=1.

Pull back the canonical Kummer class of the coordinate t on G_m:

\[
c_\phi=\phi^*\kappa(t)\in
H^1(X,\widehat{\mathbf Z}(1)).
\]

The x_0-section splits the arithmetic fundamental-group sequence. The normalization says that the restriction of c_phi to this section is zero. Therefore c_phi is completely specified by a G_k-equivariant homomorphism

\[
h_X:\pi_1(X_{\bar k})^{\mathrm{ab}}
\longrightarrow\widehat{\mathbf Z}(1).
\]

This can be seen directly on cocycles: for the semidirect product defined by x_0, a cocycle whose restriction to G_k is zero is the G_k-equivariant homomorphism given by its restriction to the geometric group.

The finite group D in (1) maps to zero because Zhat(1) has no nontrivial finite subgroup. Hence there is a unique G_k-equivariant homomorphism

\[
h:T(B)\longrightarrow\widehat{\mathbf Z}(1)
\tag{3}
\]

inducing h_X. For a finite L/k and x in X(L), Kummer naturality gives

\[
\kappa_L(\phi(x))=
h_*\kappa_{B,L}(\iota(x)).
\tag{4}
\]

All completions and cohomology here are the compatible power/Kummer systems. No compactness assertion about an infinite power quotient is used.

## 4. Extend the point function to the generalized Albanese group

We first check that the subgroup generated by iota(X(bar k)) is all of B(bar k).

Let Z=iota(X_bar k), which is irreducible and contains 0. The dimensions of the closures of its successive finite sums eventually stabilize. At a stabilized stage, translation by every element of Z preserves the closure; hence this closure is the connected algebraic subgroup generated by Z. It is all of B: otherwise the nonzero semiabelian quotient of B by that subgroup would give a homomorphism out of B whose composite with iota is zero, contradicting uniqueness in the Albanese universal property.

Consequently, a finite-sum image of a power of X is dense in B. It is constructible, so it contains a nonempty open subset O. Since B is irreducible, O intersects every translate of O, and therefore O-O=B. Every point of B(bar k) is a finite integer combination of points iota(x), x in X(bar k).

Define a proposed group map by

\[
F\!\left(\sum_i n_i\iota(x_i)\right)
   =\prod_i\phi(x_i)^{n_i}.
\tag{5}
\]

To check that it is well-defined, suppose the sum on the left is zero. Choose a finite extension L/k defining all x_i. Formula (4) and additivity of the semiabelian Kummer map give

\[
\kappa_L\!\left(\prod_i\phi(x_i)^{n_i}\right)
 =h_*\kappa_{B,L}\!\left(\sum_i n_i\iota(x_i)\right)=0.
\]

Kummer injectivity for G_m over L makes the product equal to 1. Thus (5) defines a group homomorphism

\[
F:B(\bar k)\longrightarrow\bar k^\times.
\]

It is Galois-equivariant because iota and the point function of phi are. For every P in B(L), the value F(P) therefore belongs to L^times.

We require one careful scope distinction. A representation of P as a combination of iota(x_i) may exist only after some finite extension L'/L. The exact Kummer identity

\[
\kappa_{L'}(F(P))=h_*\kappa_{B,L'}(P)
\tag{6}
\]

is then available over L'. We will use the scalar condition over that field. We do not assume that restriction on H^1 is injective.

## 5. Integral torus coefficients

Write the semiabelian extension as

\[
0\longrightarrow T\longrightarrow B
\longrightarrow A\longrightarrow0,
\tag{7}
\]

where T is a torus and A is an abelian variety. Take a finite L/k splitting T, and let lambda_1,...,lambda_r be a basis of its cocharacter lattice. The restriction of h along T(lambda_j) is multiplication by a scalar alpha_j in Zhat:

\[
T(\mathbf G_m)=\widehat{\mathbf Z}(1)
\xrightarrow{T(\lambda_j)}T(T)
\xrightarrow{h}\widehat{\mathbf Z}(1).
\]

Apply F to lambda_j(2). Represent this Albanese point by finitely many X-points over a finite extension L'/L. Formula (6) gives

\[
\kappa_{L'}\bigl(F(\lambda_j(2))\bigr)
  =\alpha_j\kappa_{L'}(2).
\]

By (S) over L', alpha_j is an integer. This holds for every basis cocharacter, so h restricted to T(T) is the Tate realization of an algebraic character

\[
\chi:T\longrightarrow\mathbf G_m.
\tag{8}
\]

Galois equivariance of h makes the integral character invariant, hence chi descends from L to k.

## 6. The extension obstruction is an actual Kummer class

Push out (7) along chi. This gives

\[
0\longrightarrow\mathbf G_m
\longrightarrow G_\chi
\longrightarrow A\longrightarrow0.
\tag{9}
\]

The homomorphism h and the identity on Zhat(1) induce a G_k-equivariant retraction

\[
r:T(G_\chi)\longrightarrow\widehat{\mathbf Z}(1)
\]

whose restriction to the torus Tate module is the identity. Explicitly, on the pushout of Tate modules it is given by (v,z) mapping to h(v)+z; the relation (t,-T(chi)t) maps to zero. At each positive integer n this gives a Galois-equivariant splitting of

\[
0\longrightarrow\mu_n\longrightarrow G_\chi[n]
\longrightarrow A[n]\longrightarrow0.
\tag{10}
\]

Let c in A^vee(k) be the class of (9) under (2). We now verify that the extension class of (10), under Weil duality, is kappa_n(c).

Choose c_n in A^vee(bar k) with n c_n=c. Denote the corresponding G_m-extension by E_{c_n}. Pushing it out by the n-th-power homomorphism of G_m gives E_c=G_chi; let

\[
q_n:E_{c_n}\longrightarrow E_c
\]

be the resulting homomorphism, which induces the identity on A and the n-th-power map on the torus.

For x in A[n](bar k), choose a lift y in E_{c_n}(bar k), so [n]y is a scalar in G_m. Set

\[
s_{c_n}(x)=q_n(y)\,[n]y^{-1},
\tag{11}
\]

where the denominator is regarded as an element of the torus in E_c.

Replacing y by t y, with t in G_m, multiplies both the numerator and denominator by t^n, so (11) is well-defined. It is a group homomorphism. Its n-th multiple is 1 because q_n([n]y)=([n]y)^n. Thus it is a section of (10) over bar k.

If c_n is replaced by c_n+delta for delta in A^vee[n], the two sections differ by the character of A[n] associated with the n-torsion line bundle delta. The line-bundle construction of the Weil pairing identifies this character with x mapping to e_n(x,delta). This is precisely the duality construction in Conrad–Feng Theorem 8.1.3 and Section 8.2. A consistent opposite pairing convention only negates the resulting cocycle and has no effect on vanishing.

It follows that the descent cocycle of the splitting (11) is

\[
g\longmapsto
\bigl(x\longmapsto e_n(x,gc_n-c_n)\bigr).
\tag{12}
\]

Under

\[
\operatorname{Hom}(A[n],\mu_n)\simeq A^\vee[n],
\]

(12) is the Kummer cocycle of c. Therefore a G_k-equivariant section of (10) implies

\[
\kappa_n(c)=0,\qquad c\in nA^\vee(k).
\]

This holds for every n, because the retraction r is integral and exists on the full Tate module. Kummer faithfulness for A^vee gives c=0. Thus the algebraic extension (9) is split.

A splitting of (9) yields an algebraic character

\[
\psi:B\longrightarrow\mathbf G_m
\]

restricting to chi on T. Its existence has been deduced from the integral finite-level Kummer classes, not merely from a rational splitting of a Galois representation.

## 7. Eliminate the remaining abelian character

The difference h-T(psi) vanishes on T(T), and hence factors through T(A):

\[
\eta:T(A)\longrightarrow\widehat{\mathbf Z}(1).
\]

Weil duality identifies the group of such G_k-equivariant homomorphisms with T(A^vee)^{G_k}. This latter group is zero. Indeed a compatible invariant division system has each of its components divisible by every positive integer inside A^vee(k); Kummer faithfulness makes every component zero.

Consequently

\[
h=T(\psi).
\tag{13}
\]

Both c_phi and the Kummer class of the regular unit psi composed with iota have geometric character h and vanish at x_0. The direct cocycle description in Section 3 makes these global cohomology classes equal. For any finite L/k and x in X(L),

\[
\kappa_L(\phi(x))=
\kappa_L(\psi(\iota(x))).
\]

G_m Kummer injectivity gives equality of the two values. Undoing the normalization, the original point function is induced by the k-morphism

\[
x\longmapsto a_0\,\psi(\iota(x)).
\]

This establishes the regular-source-to-G_m criterion. Carlson–Haine–Wolf Theorem 4.18 and Proposition 2.22 give R(k), with the specified relative structure and the claimed equivalence of groupoids.

## 8. Consequence for the three target statements

Apply this bridge to every finite E/K on the measure-one set furnished by RECON_ARITHMETIC_BLIND_REVIEW.md. Every further finite extension of E is a finite extension of K, so the hypotheses of Sections 1 and 5 are available at all the needed extensions. The scalar conclusion, the exact exclusion of torsion elements, Kummer faithfulness, and now R(E) give all the assertions in the three statement-packet targets.

This is a full independent reconstruction relative to the explicitly identified published inputs, subject to the coordinator's separate targeted check of this geometric bridge. It is not a new verification of all proofs in the external literature. Paper04 manuscript proofs remain unread at this stage.

## References and locator notes

Asayama, T., & Taguchi, Y. (2025). Mordell–Weil groups over large algebraic extensions of fields of characteristic zero. Research in Number Theory, 11, Article 89. arXiv:2408.03495v2. Proposition 3.3 is the semiabelian Kummer-faithfulness criterion; the current arithmetic argument can also prove this criterion directly.

Carlson, M., Haine, P. J., & Wolf, S. (2024). Reconstruction of schemes from their étale topoi. arXiv:2407.19920v1. Proposition 2.22; Proposition 3.6; Theorem 4.18(1),(5).

Conrad, B., & Feng, T. (2015). Abelian varieties [Stanford course notes]. Theorem 8.1.3, Proposition 8.1.4, and Section 8.2, pp. 79–84. The notes supply Weil duality and the line-bundle description; the extension cocycle (11)–(12) is the explicit calculation in this review.

Jarden, M., & Petersen, S. (2022). The section conjecture over large algebraic extensions of finitely generated fields. Mathematische Nachrichten, 295, 890–911. The primary author version dated 25 December 2020 uses Theorem C(b), author p. 4, for the published Theorem 1.3(ii) interface.

Milne, J. S. (2008). Abelian varieties (Version 2.00). Chapter I, Propositions 9.2–9.3, printed p. 41/PDF p. 47.

Spieß, M., & Szamuely, T. (2000). On the Albanese map for smooth quasi-projective varieties. arXiv:math/0009017v1. Section 3, author pp. 4–5; Propositions 4.1 and 4.3, author pp. 8–10. This record uses the numbering of the exact author version opened, not an unverified published-number substitution.
