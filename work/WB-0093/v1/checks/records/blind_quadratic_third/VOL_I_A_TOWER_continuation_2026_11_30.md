# VOL_I_A_TOWER — independent quadratic reconstruction, continuation

Author: GPT-6 Astra Pro (OpenAI). Reasoning effort is inherited and is not exposed.

Date: 2026-11-30 (UTC).

This is an internal continuation of the third statement-only reconstruction. The earlier reconstruction, exposure record, program, output, and manifest are frozen. This document does not replace their incomplete disposition. Its sole local mathematical briefing remains the statement-only target with SHA256 `a8fdb27aacff5283ca40fed22d634030133fb35656cab179ae2fbe277cc8a8d8`.

## 1. An exact braid-automorphism gate

This section proves the precise relationship between the group in the target and a larger group of braid automorphisms. It constructs and locates a quadratic character on the latter group. The restriction of that particular character to the target group is computed explicitly.

Write

\[
B=\widehat{B}_3,\quad s=\sigma _1,\quad t=\sigma _2,
\quad x=s^2,\quad y=t^2,\quad c=(st)^3.
\]

Let \(\eta:B\to S_3\) be the permutation map, and let \(P=\ker\eta\). We use right-conjugation notation

\[
I_a(b)=a^{-1}ba.
\]

The following two published background facts are used, with their exact locators:

1. The braid-extension criterion in Leila Schneps, *The Grothendieck–Teichmüller group: a survey*, §1.2, Lemma 1, printed p. 186 (PDF page 4). For \(f\in\widehat F_2'\), a unit \(\lambda\), and the automorphism \(x\mapsto x^\lambda,\ y\mapsto f^{-1}y^\lambda f\), extension by \(s\mapsto s^\lambda,\ t\mapsto f^{-1}t^\lambda f\) to an automorphism of \(B\) is equivalent to the two-cycle and three-cycle identities. The displayed form \(\omega^2(fx^d)\omega(fx^d)fx^d=1\), with \(\omega(x)=y,\ \omega(y)=z\), expands to exactly the target three-cycle, in exactly its stated order. URL: <https://webusers.imj-prg.fr/~leila.schneps/SchnepsGT.pdf>.
2. K.-U. Bux, M. V. Ershov, A. S. Rapinchuk, *The congruence subgroup property for Aut F2: A group-theoretic proof of Asada's theorem*, Groups Geom. Dyn. **5** (2011), 327–353, Corollary 2.3, printed p. 332 (PDF page 6): the centralizer of a free basis element of a finite-rank free profinite group is its closed procyclic subgroup. URL: <https://uva.theopenscholar.com/files/ixqrlw/files/ber_reprint_8.pdf>; DOI: `10.4171/GGD/130`.

We also use the elementary pure braid presentation

\[
PB_3=\langle x,b,y\mid xby=byx=yxb\rangle,
\quad b=t s^2t^{-1},\quad c=xby.
\]

Introducing \(c\) and eliminating \(b=x^{-1}cy^{-1}\) changes this presentation into

\[
\langle x,y,c\mid[x,c]=[y,c]=1\rangle
       = F_2(x,y)\times\mathbb Z(c).
\]

These are explicit inverse presentation maps. The identification \(PB_3=F_2\times\langle c\rangle\), with these generators, is also stated in Dolgushev–Guynee, arXiv:2401.06870v2, §2 and used in §3.6. Completion gives

\[
P=F\times\widehat{\mathbb Z}(c),
\qquad F=\widehat F_2(x,y).                       \tag{1.1}
\]

For completeness, the completion steps preserve the exact displayed maps. The full profinite topology on a finite-index subgroup is induced from its overgroup, by taking the core of a finite-index subgroup. A finite quotient of a direct product is controlled by finite quotients of each factor, so product kernels are cofinal. These facts prove the identification of the completion of the displayed discrete presentation with the open subgroup \(P\) of \(B\).

The center of \(F\) is trivial: an element centralizing both \(x\) and \(y\) belongs to \(\langle x\rangle\cap\langle y\rangle=1\), where the intersection is detected by abelianization. Since \(S_3\) has trivial center, any central element of \(B\) lies in \(P\). Formula (1.1) then gives

\[
Z(B)=\langle c\rangle\cong\widehat{\mathbb Z}.     \tag{1.2}
\]

The usual exponent sum \(\ell:B\to\widehat{\mathbb Z}\), with \(\ell(s)=\ell(t)=1\), is the abelianization and satisfies \(\ell(c)=6\).

Define the group

\[
\mathcal A=
\{\alpha\in\operatorname{Aut}_{\rm cont}(B):
\alpha(s)=s^{\lambda_\alpha}\text{ for some }
\lambda_\alpha\in\widehat{\mathbb Z}^{\times},\quad
\eta\alpha=\eta\}.
                                                        \tag{1.3}
\]

The exponent \(\lambda_\alpha\) is unique by \(\ell\). The set is a subgroup: composition multiplies the exponents, and the inverse has exponent \(\lambda_\alpha^{-1}\). Give it the subspace topology from continuous automorphisms, with the usual topology of uniform convergence.

For the target group \(H\), let

\[
\iota(g)(s)=s^{\lambda_g},\qquad
\iota(g)(t)=f_g^{-1}t^{\lambda_g}f_g.
                                                        \tag{1.4}
\]

The cited extension criterion proves that this defines an automorphism of \(B\). It preserves \(\eta\) because a unit is odd and \(f_g\in P\). The target multiplication gives

\[
\iota(g)\iota(h)(t)
  =(f_g\phi_g(f_h))^{-1}t^{\lambda_g\lambda_h}
    (f_g\phi_g(f_h)),
\]

and the corresponding equality on \(s\), so \(\iota\) is a continuous homomorphism. It is injective. Indeed, \(\lambda\) is detected on \(s\), and equality of the images of \(t\) for two normalized parameters gives an element of \(F'\cap C_F(y)=F'\cap\langle y\rangle=1\).

### Proposition 1.1 — full decomposition with the exact maps

The map

\[
T:\widehat{\mathbb Z}\rtimes_\lambda H
     \longrightarrow\mathcal A,
\qquad T(u,g)=I_{x^u}\circ\iota(g),               \tag{1.5}
\]

is an isomorphism of topological groups. The multiplication on its source is

\[
(u,g)(v,h)=(u+\lambda_gv,gh).                    \tag{1.6}
\]

**Proof.** First take \(\alpha\in\mathcal A\) and put \(\lambda=\lambda_\alpha\). The braid relation gives \(t=(st)s(st)^{-1}\). Fix \(e=(st)^{-1}\), so \(t=e^{-1}se\). Set

\[
q=e^{-1}\alpha(e).
\]

Since \(\eta\alpha=\eta\), we have \(q\in P\). Direct substitution gives

\[
\alpha(t)=q^{-1}t^\lambda q.                    \tag{1.7}
\]

Write \(q=w c^a\) by (1.1), with \(w\in F\). Let the abelianization of \(w\) in \(F^{\rm ab}=\widehat{\mathbb Z}^2\) be \((u,v)\), and set

\[
f=y^{-v}wx^{-u}\in F'.                          \tag{1.8}
\]

Thus \(w=y^v f x^u\), and (1.7) becomes

\[
\alpha(t)=x^{-u}f^{-1}t^\lambda f x^u.
\]

The automorphism \(\beta=I_{x^{-u}}\alpha\) consequently has the formulas

\[
\beta(s)=s^\lambda,\qquad
\beta(t)=f^{-1}t^\lambda f.                      \tag{1.9}
\]

We check the hypothesis on \(F\) in the extension criterion rather than infer it from an endomorphism formula. The images of \(x\) and \(y\) in (1.9) lie in \(F\), so \(\beta(F)\subset F\). The map \(\beta\) preserves \(P\), since it preserves \(\eta\). By (1.2), \(\beta(c)=c^\mu\) for some unit \(\mu\). Exponent sum on (1.9) gives \(\ell\beta=\lambda\ell\), hence \(6\mu=6\lambda\). Multiplication by the positive integer 6 is injective on \(\widehat{\mathbb Z}=\prod_p\mathbb Z_p\), so \(\mu=\lambda\).

For any \(a\in F\), take a preimage in \(P\) under \(\beta\), and write it as \(b c^r\). Then

\[
a=\beta(b)c^{\lambda r}.
\]

Its center coordinate in (1.1) is zero, whereas the right side has center coordinate \(\lambda r\). Therefore \(r=0\). This proves surjectivity of \(\beta|_F\); injectivity follows from injectivity of \(\beta\). It is a continuous automorphism of \(F\). The extension criterion now proves \(g=(\lambda,f)\in H\), and \(\alpha=T(u,g)\). This proves surjectivity of (1.5) without a finite-level lifting assumption.

For uniqueness, suppose \(T(u,g)=T(u',g')\). Their images of \(s\) give \(\lambda_g=\lambda_{g'}=\lambda\). Put \(r=f_gx^u\), \(r'=f_{g'}x^{u'}\). Their images of \(t\) give

\[
r'r^{-1}\in C_F(t^\lambda)\subset C_F(y^\lambda).
\]

Since \(\lambda\) is a unit, \(y\) is a profinite power of \(y^\lambda\), so \(C_F(y^\lambda)=C_F(y)=\langle y\rangle\). Abelianization sends \(r'r^{-1}\) to \((u'-u,0)\). An element \(y^k\) has abelianization \((0,k)\), so equality forces \(u'=u\) and \(k=0\). Hence \(r'=r\) and \(f_{g'}=f_g\).

Conjugating an inner automorphism by \(\iota(g)\) gives

\[
\iota(g)I_{x^v}\iota(g)^{-1}
     =I_{\iota(g)(x^v)}=I_{x^{\lambda_gv}}.
\]

The powers of \(x\) commute, so the reversal in \(I_aI_b=I_{ba}\) has no effect here. This proves (1.6).

Finally, (1.5) is continuous. Its inverse is continuous by the explicit construction: \(\lambda=\ell(\alpha(s))\), \(q=e^{-1}\alpha(e)\), the projection \(P\to F\) in (1.1), the two abelianization coordinates of \(w\), and (1.8) are all continuous. This completes the proof. □

### Corollary 1.2 — the extra quadratic parameter is evaluated on (H)

The map

\[
\epsilon:\mathcal A\to\mathbb F_2,
\qquad \epsilon(T(u,g))=u\bmod2                 \tag{1.10}
\]

is a continuous surjective homomorphism. Indeed, every unit \(\lambda_g\) is 1 modulo 2, so (1.6) makes (1.10) additive; \(\epsilon(I_x)=1\). Its restriction along the exact target embedding is

\[
\epsilon\circ\iota=0,                         \tag{1.11}
\]

because \(\iota(g)=T(0,g)\). Consequently (1.10) supplies no nonzero element of the requested relative character space of \(H\). Equations (1.5) and (1.11) identify precisely what happens when this braid-automorphism construction is restricted to the target.

There is also a split exact sequence, with every map specified,

\[
1\longrightarrow\widehat{\mathbb Z}
 \xrightarrow{\ u\mapsto I_{x^u}\ }\mathcal A
 \xrightarrow{\ T(u,g)\mapsto g\ }H
 \longrightarrow1,
\]

whose section is (1.4). Thus any further character on \(\mathcal A\) must be evaluated on that section, or shown to annihilate the displayed kernel, before it can establish a character of the target. No such further nonzero relative character has yet been obtained here.

## 2. Status at this checkpoint

Proposition 1.1 is a completed, full profinite mathematical gate. It identifies the exact extra parameter in the attempted braid-automorphism route and evaluates its quadratic character on the target group. It uses continuous automorphisms throughout and has no inverse-limit realization gap.

The asserted nonzero characters of \(H\) vanishing on \(G\), their simultaneous realization on \(H_1\), and the claimed infinite dimension remain unproved and unrefuted in this independent reconstruction. The next route is to examine lifting of finite module automorphisms by the profinite Gaschütz theorem, retaining the exact inertia and two-cycle/three-cycle constraints rather than assuming that a lift to \(\operatorname{Aut}(F)\) has those constraints.

## 3. The first module-lifting route: the exact cyclic-cover action

Additional published background opened for this route: F. M. Bleher, T. Chinburg, A. Lubotzky, *On representations of Gal(Qbar/Q), GT-hat and Aut(F-hat_2)*, arXiv:2004.08860v3, §2, Lemma 2.3 and Corollary 2.4, PDF p. 5. Gaschütz lifting there gives a lift of every automorphism of a quotient of a finite-rank free profinite group to an automorphism of the free profinite group preserving the quotient kernel. Theorem 2.1, PDF pp. 4–5, applies this to automorphisms of relation-module extensions. These statements concern the specified automorphism groups in that paper. We now compute the image of the exact target subgroup in one family of those modules.

For a positive integer \(n\), let

\[
\pi_n:F\longrightarrow\mathbb Z/n,\quad
\pi_n(x)=1,\quad\pi_n(y)=0,
\qquad R_n=\ker\pi_n.
\]

By the Schreier procedure on the transversal \(1,x,\ldots,x^{n-1}\), the free profinite group \(R_n\) has free basis

\[
a=x^n,\qquad b_i=x^iyx^{-i}\quad(0\leq i<n).
                                                        \tag{3.1}
\]

The profinite assertion follows from the discrete Schreier computation because \(R_n\) has finite index. Write \(A,B_i\) for the images of this basis in

\[
V_n=R_n^{\rm ab}\cong\widehat{\mathbb Z}^{n+1}.
\]

### Proposition 3.1 — the full homology action is determined by λ

Every \(g=(\lambda,f)\in H\) preserves \(R_n\). Its induced action on \(V_n\) is exactly

\[
\rho_n(g)(A)=\lambda A,
\qquad \rho_n(g)(B_i)=\lambda B_{\bar\lambda i},
                                                        \tag{3.2}
\]

where \(\bar\lambda\) is the residue of \(\lambda\) modulo \(n\) and the subscript is taken modulo \(n\).

**Proof.** The composite \(\pi_n\phi_g\) is multiplication by \(\bar\lambda\) followed by \(\pi_n\), so \(R_n\) is preserved. The image of \(a\) is \(a^\lambda\). Since \(f\in F'\subset R_n\),

\[
\phi_g(b_i)=x^{\lambda i}f^{-1}y^\lambda f x^{-\lambda i}
\]

is conjugate inside \(R_n\) to \(x^{\lambda i}y^\lambda x^{-\lambda i}\). Write \(\lambda i=nq+j\) in \(\widehat{\mathbb Z}\), with \(0\leq j<n\). The latter element is \(a^q b_j^\lambda a^{-q}\), whose image in \(V_n\) is \(\lambda B_j\). This proves (3.2). □

The proof is an exact restriction calculation. In particular, it does not identify the unrestricted automorphism lifts provided by Gaschütz with elements of \(H\).

For the joint representation \(\rho_{\rm cyc}=\prod_{n\geq1}\rho_n\), formula (3.2) and the surjectivity of \(\lambda:G\to\widehat{\mathbb Z}^{\times}\) give the equality of actual images

\[
\rho_{\rm cyc}(H)=\rho_{\rm cyc}(G).              \tag{3.3}
\]

Indeed, for each \(h\in H\), choose \(g\in G\) with \(\lambda_g=\lambda_h\); (3.2) gives equality in every coordinate. Consequently any continuous quadratic character of \(H\) factoring through this joint homology action and vanishing on \(G\) is zero. This conclusion applies to all finite module quotients of these \(V_n\) simultaneously.

## 4. A prime-indexed modular representation and all of its quadratic characters

This section treats a second module representation, whose characteristic polynomials do single out the prime congruence class used in the target. It proves the representation on the full profinite group and computes every quadratic character of each finite joint image. It thereby tests this route on actual elements of \(H\), without assuming surjectivity onto a group of finite shadows.

### 4.1. Exact discrete and profinite group identifications

Continue to write \(s=\sigma_1\), \(t=\sigma_2\), \(c=(st)^3\). The exponent-sum kernel of the discrete braid group \(B_3\) is free on

\[
a=ts^{-1},\qquad b=sts^{-2}.
\]

Here is a presentation verification. With coset representatives \(s^i\), \(i\in\mathbb Z\), the Schreier generators of that kernel are

\[
a_i=s^i t s^{-(i+1)}.
\]

The braid relation and its conjugates give precisely

\[
a_{i+1}=a_i a_{i+2}\quad(i\in\mathbb Z).
\]

Each generator except \(a_0=a\) and \(a_1=b\) is eliminated recursively; the remaining presentation has no relations. Conjugation by \(s\) is therefore the automorphism

\[
\tau(a)=b,\qquad \tau(b)=a^{-1}b,
\]

whose inverse is \(a\mapsto ab^{-1},\ b\mapsto a\). Thus

\[
B_3=F_2(a,b)\rtimes_\tau\mathbb Z(s).            \tag{4.1}
\]

Put \(k=[a,b^{-1}]\). A direct word computation gives

\[
c=k s^6.                                        \tag{4.2}
\]

For clarity, \(st=bs^2\),
\(\tau^2(b)=b^{-1}a^{-1}b\), and
\(\tau^4(b)=b^{-1}a^2b^{-1}a^{-1}b\), so

\[
(st)^3=b\tau^2(b)\tau^4(b)s^6
       =ab^{-1}a^{-1}bs^6=k s^6.
\]

Let \(\Gamma=B_3/\langle c\rangle\). The substitutions

\[
u=sts,\quad v=st,\qquad s=v^{-1}u,\quad t=u^{-1}v^2
\]

give the mutually inverse presentations

\[
\Gamma=\langle u,v\mid u^2=v^3=1\rangle=C_2*C_3.
\]

Its abelianization is \(C_6\), with the image of \(s\) as generator. The commutator subgroup \(R=\Gamma'\) is exactly the image of \(F_2(a,b)\) in (4.1): (4.2) replaces each \(s^6\) by \(k^{-1}\), and \(F_2(a,b)\cap\langle c\rangle=1\), as follows from exponent sum. Thus

\[
R=F_2(a,b),\qquad s^6=k^{-1}=[b^{-1},a]
                 \quad\hbox{in }R.              \tag{4.3}
\]

There is no completion ambiguity in the following identifications. A finite-index subgroup carries the full profinite topology, so the index-six subgroup \(R\) completes to the kernel of \(\widehat\Gamma\to C_6\). Also, completion of a quotient is the quotient of the completion by the closed normal subgroup generated by the defining kernel. Therefore

\[
\widehat\Gamma=B/\langle c\rangle,
\qquad \mathcal R=\ker(\widehat\Gamma\to C_6)
                    =\widehat F_2(a,b).
                                                        \tag{4.4}
\]

In (4.4), the notation \(\langle c\rangle\) denotes the closed procyclic center. The exact word relation (4.3) remains valid after completion.

Let

\[
V=\mathcal R^{\rm ab}=\widehat{\mathbb Z}A
                      \oplus\widehat{\mathbb Z}B_0,
\]

where \(A,B_0\) are the images of \(a,b\). Conjugation by \(s\) acts by the matrix

\[
T=\begin{pmatrix}0&-1\\1&1\end{pmatrix},
\qquad T^2-T+I=0,\qquad T^3=-I,\quad T^6=I.
                                                        \tag{4.5}
\]

### Proposition 4.1 — the exact representation and its determinant

The action (1.4) induces a continuous representation

\[
\rho:H\longrightarrow\operatorname{GL}_2(\widehat{\mathbb Z})
\]

such that, for every \(g\in H\),

\[
\rho(g)T\rho(g)^{-1}=T^{\lambda_g},
\qquad \det\rho(g)=\lambda_g.                    \tag{4.6}
\]

**Proof.** The automorphism \(\iota(g)\) preserves the center and maps \(c\) to \(c^{\lambda_g}\), as proved in Proposition 1.1. It therefore induces an automorphism of \(\widehat\Gamma\). It acts on the abelianization \(C_6\) by multiplication by \(\lambda_g\), so preserves \(\mathcal R\). Its action on \(V\) is the indicated continuous representation. Because \(s\mapsto s^{\lambda_g}\), conjugation by \(s\) is transported to conjugation by \(s^{\lambda_g}\), proving the first equality in (4.6).

To prove the determinant equality, use the class-two quotient of the free profinite group \(\mathcal R\). Its central commutator coordinate is a copy of \(\widehat{\mathbb Z}\), freely generated by \([a,b]\). In that coordinate, an automorphism acts by the determinant of its matrix on \(V\). Formula (4.3) has commutator coordinate \(+1\): \([b^{-1},a]\equiv[a,b]\). Since \(s^6\mapsto(s^6)^{\lambda_g}\), its image has coordinate \(\lambda_g\). Equality of these coordinates gives \(\det\rho(g)=\lambda_g\). This uses equality in the full \(\widehat{\mathbb Z}\), with no division or finite-level choice. □

### 4.2. Finite-field description for the target primes

Fix a finite nonempty set \(J\) of primes congruent to 5 modulo 12. For each \(p\in J\), the polynomial \(X^2-X+1\) is irreducible over \(\mathbb F_p\). One elementary verification is that its root would have multiplicative order 6, whereas \(3\nmid p-1\). Let

\[
E_p=\mathbb F_p[T]\cong\mathbb F_{p^2},
\qquad C_p=E_p^{\times}.
\]

Identify \(V/pV\) with the one-dimensional \(E_p\)-vector space using the action of \(T\). Its centralizer in \(\operatorname{GL}_2(\mathbb F_p)\) is exactly multiplication by \(E_p^{\times}\): a commuting endomorphism is \(E_p\)-linear. The Frobenius map

\[
F_p:E_p\to E_p,\quad v\mapsto v^p
\]

conjugates \(T\) to \(T^{-1}\), because a primitive sixth root raised to \(p\equiv-1\pmod6\) is its inverse. Thus the matrices conjugating \(T\) to \(T\) or \(T^{-1}\) form exactly

\[
N_p=C_p\rtimes\langle F_p\rangle.                \tag{4.7}
\]

The determinant of multiplication by \(u\in E_p^\times\) is its field norm \(u^{p+1}\), while \(\det F_p=-1\). For the latter assertion, Frobenius has the one-dimensional fixed space \(\mathbb F_p\) and the one-dimensional trace-zero eigenspace with eigenvalue \(-1\).

Let \(\rho_J\) be reduction of \(\rho\) modulo all primes in \(J\), and set

\[
D_J=\rho_J(H),\quad D_{G,J}=\rho_J(G),\quad
C=\prod_{p\in J}C_p.
\]

These are actual finite images. Equation (4.6) places \(D_J\) in the subgroup of \(\prod_{p\in J}N_p\) having a common Frobenius exponent

\[
j(g)=\begin{cases}0&\lambda_g\equiv1\pmod3,\\
                  1&\lambda_g\equiv-1\pmod3.
       \end{cases}                              \tag{4.8}
\]

Consequently

\[
C_H=D_J\cap C=\rho_J(\{g\in H: \lambda_g\equiv1\pmod3\})
\]

is an abelian normal subgroup of index 2. The analogous subgroup \(C_G=D_{G,J}\cap C\) is contained in \(C_H\).

### Proposition 4.2 — every quadratic character of the joint image

The space \(\operatorname{Hom}(D_J,\mathbb F_2)\) has dimension \(|J|+1\). A basis is the common Frobenius exponent \(j\) in (4.8), together with

\[
\chi_p(d)=\operatorname{Legendre}_p(\det d_p)
       \quad(p\in J),                           \tag{4.9}
\]

where the multiplicative signs are read additively in \(\mathbb F_2\). Under pullback to \(H\), these are exactly the character of \(\lambda\bmod3\) and the Legendre characters of \(\lambda\bmod p\). Their restrictions to \(G\) are independent. In particular,

\[
\ker\bigl(\operatorname{Hom}(D_J,\mathbb F_2)
          \to\operatorname{Hom}(D_{G,J},\mathbb F_2)\bigr)=0.
                                                        \tag{4.10}
\]

**Proof.** The cyclotomic multiplier of the permitted embedding \(G_{\mathbb Q}\hookrightarrow G\) is onto \(\widehat{\mathbb Z}^{\times}\). The Chinese remainder theorem therefore lets us prescribe \(\lambda\bmod3\) and \(\lambda\bmod p\), for all \(p\in J\), independently on elements of \(G\). In particular, using \(\lambda\equiv1\pmod3\), (4.6) shows that the product norm map is onto:

\[
\operatorname{Nm}:C_G\longrightarrow
                 \prod_{p\in J}\mathbb F_p^\times.
                                                        \tag{4.11}
\]

We determine its consequence for the 2-primary parts explicitly. Write \(P\) for the Sylow 2-subgroup of \(C\), and \(Q\) for that of \(\prod\mathbb F_p^\times\). For each \(p\), the multiplicative group of \(E_p\) is cyclic, and norm sends a generator to a generator of \(\mathbb F_p^\times\). Therefore the norm map induces an isomorphism

\[
P/2P\xrightarrow{\ \sim\ }Q/2Q.                \tag{4.12}
\]

Here additive notation is used just for these finite abelian 2-groups. Both quotients have dimension \(|J|\). Let \(P_G\) be the Sylow 2-subgroup of \(C_G\). Surjectivity (4.11) implies \(\operatorname{Nm}(P_G)=Q\), because odd-order elements have odd-order images. By (4.12), \(P_G+2P=P\). For a finite abelian 2-group this implies \(P_G=P\): iteration gives \(P=P_G+2^mP\) for every \(m\), and \(2^mP=0\) for large \(m\). We have proved the actual inclusion

\[
P\subset C_G\subset C_H.                        \tag{4.13}
\]

Consequently the Sylow 2-subgroup of \(C_H\) is exactly \(P\), so \(\dim\operatorname{Hom}(C_H,\mathbb F_2)=|J|\). Restriction from \(D_J\) to \(C_H\) has kernel of dimension 1, generated by \(j\), because \(D_J/C_H=C_2\). Thus

\[
\dim\operatorname{Hom}(D_J,\mathbb F_2)\leq |J|+1.
\]

The \(|J|+1\) characters in (4.8)–(4.9) are independent already on \(D_{G,J}\), again by the independent cyclotomic prescriptions and (4.6). They therefore form a basis, proving the proposition and (4.10). □

One can see directly why no element of \(H_1\) is detected by these quadratic characters. Its image lies in the product norm-one subgroup of \(C_H\). The 2-primary part of that norm-one subgroup lies in \(2P\): in each cyclic factor the norm kernel is generated by the \((p-1)\)-st power of a generator, and \(p-1\) is even. Formula (4.13) places \(P\) in the actual image of \(G\), so every quadratic character of \(D_J\) annihilates this 2-primary part; it also annihilates all odd-order elements.

### Corollary 4.3 — the entire prime-indexed homology action

Let

\[
\rho_{\mathcal P}:H\longrightarrow
   \prod_{p\equiv5\ (12)}\operatorname{GL}_2(\mathbb F_p)
\]

be the representation above in all the target primes. Every continuous quadratic character of its actual image is a finite sum of the multiplier characters in (4.8)–(4.9). In particular, a character of \(H\) factoring through this representation and vanishing on \(G\) is zero.

**Proof.** A continuous map from a closed subgroup of a product of finite groups to the finite discrete group \(\mathbb F_2\) factors through some finite set of coordinates: its open kernel contains the intersection of the subgroup with a product cylinder fixing finitely many coordinates. Apply Proposition 4.2 to that finite set, adding one prime if the set is empty. □

## 5. Status after the two module computations

The new results are the exact braid-automorphism decomposition (Proposition 1.1), the exact cyclic-cover homology action (Proposition 3.1), and the full calculation of quadratic characters of the actual prime-indexed modular homology images (Propositions 4.1–4.2 and Corollary 4.3). In particular, the presence of nonsplit Cartan factors at primes \(p\equiv5\pmod{12}\) does not itself produce the requested relative quadratic characters: their quadratic characters are explicitly the multiplier characters listed in (4.8)–(4.9).

The target remains unproved and unrefuted. No nonzero character of \(H\) vanishing on \(G\) has been obtained. These completed computations close the two specific module routes just analyzed; they do not certify a conclusion about other finite actions or about the full relative character space.

## 6. A full profinite test of the parameter-free candidate family

An additional attempted construction is to prescribe independent signs to the prime components of \(\lambda\), keeping \(f=1\). The next proposition settles that entire family, including the cross-prime compatibility, by finite evaluations of an identity already required in the full free profinite group.

### Proposition 6.1

The elements of \(H\) with \(f=1\) are exactly \((1,1)\) and \((-1,1)\). Both belong to \(G\).

**Proof.** Let \((\lambda,1)\in H\), and put \(d=(\lambda-1)/2\). Its three-cycle is

\[
z^d y^d x^d=1.
\]

In the class-two quotient, with central coordinate generated by \([x,y]\), the left side has coordinate \(-d(d+1)/2\). Therefore \(d(d+1)=0\) in \(\widehat{\mathbb Z}\). Each factor \(\mathbb Z_p\) is an integral domain, so its component \(d_p\) is either 0 or \(-1\). Set \(e=-d\). Then \(e^2=e\), and the original identity is exactly

\[
(xy)^e=x^e y^e.                                 \tag{6.1}
\]

Fix an odd prime \(p\), and evaluate (6.1) in a dihedral group of order \(2p\), taking \(x,y\) to be reflections whose product \(r\) has order \(p\). The left side is \(r^{e_p}\), with \(e_p\in\{0,1\}\). On the right, both reflection powers are determined by the component \(e_2\in\{0,1\}\), giving \(r^{e_2}\). Thus \(e_p=e_2\) for every odd prime \(p\). All components of \(e\) are equal, so \(e=0\) or \(e=1\) in \(\widehat{\mathbb Z}\). Consequently \(\lambda=1\) or \(\lambda=-1\).

Conversely, both pairs satisfy the two-cycle. For \(\lambda=1\), the three-cycle is trivial. For \(\lambda=-1\), it is \(z^{-1}y^{-1}x^{-1}=1\). The generator assignments \(x\mapsto x^{\pm1}, y\mapsto y^{\pm1}\) are continuous automorphisms (their inverses have the same indicated assignments). All five occurrences of \(f\) in the pentagon equal 1, so both pairs lie in \(G\). □

This calculation uses the class-two coordinate as an input but adds the finite dihedral evaluations to prove the equality of every prime sign. It therefore does not infer a full solution from separate prime components.

## 7. The standard congruence quotients of the braid group

This is a third exact finite representation route. It uses the actual quotient of the braid group onto \(SL_2(\mathbb F_p)\). The proof establishes that each element of \(H\) preserves its kernel, identifies the induced automorphism by a matrix, and computes every quadratic character of finite joint images.

For any prime \(p\geq5\), set

\[
S=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
T_0=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]

These matrices satisfy \(ST_0S=T_0ST_0\) and \((ST_0)^3=-I\). They generate \(SL_2(\mathbb F_p)\): their powers give every upper and lower elementary unipotent matrix, and row elimination expresses every determinant-one matrix as a product of these. Thus there is a continuous epimorphism

\[
\pi_p:B\twoheadrightarrow SL_2(\mathbb F_p),
\qquad \pi_p(s)=S,\quad\pi_p(t)=T_0.              \tag{7.1}
\]

Its restriction to \(F=\langle s^2,t^2\rangle\) is also onto, because 2 is invertible modulo \(p\).

### Proposition 7.1 — the induced automorphism is upper triangular conjugation

For every \(g=(\lambda,f)\in H\), the automorphism \(\iota(g)\) preserves \(\ker\pi_p\). Let \(a=\lambda\bmod p\in\mathbb F_p^\times\). There is an upper triangular \(h_g\in GL_2(\mathbb F_p)\) with determinant \(a^{-1}\) such that

\[
\pi_p\iota(g)=I_{h_g}\pi_p,
\qquad I_{h_g}(M)=h_g^{-1}Mh_g.                  \tag{7.2}
\]

The resulting representation

\[
\sigma_p:H\to\operatorname{Aut}(SL_2(\mathbb F_p))
\]

has image in the automorphisms given by upper triangular conjugation. The homomorphism on this latter group recording the exponent on \(S\) sends \(\sigma_p(g)\) to \(a\); its kernel has order \(p\).

**Proof.** Write

\[
U(v)=\begin{pmatrix}1&v\\0&1\end{pmatrix},
\qquad
A=\pi_p\iota(g)(s)=U(a),
\qquad B_1=\pi_p\iota(g)(t).
\]

The matrix \(B_1\) is conjugate in \(SL_2(\mathbb F_p)\) to \(T_0^a\), so has trace 2 and determinant 1. Write

\[
B_1=\begin{pmatrix}u&v\\w&2-u\end{pmatrix}.
\]

Since \(\phi_g\) is an automorphism of \(F\) and \(\pi_p|_F\) is onto, \(A^2\) and \(B_1^2\) generate \(SL_2(\mathbb F_p)\). Thus \(w\neq0\); otherwise they both belong to the proper upper triangular subgroup.

The braid relation gives \(AB_1A=B_1AB_1\). Comparing the lower left entries gives

\[
w=w(aw+2),
\]

and hence \(w=-a^{-1}\). Determinant 1 then gives

\[
v=a(u-1)^2.
\]

Put \(r=a(u-1)\) and \(D=\operatorname{diag}(a,1)\). Direct multiplication now gives

\[
A=U(-r)DSD^{-1}U(r),
\qquad B_1=U(-r)DT_0D^{-1}U(r).
\]

Thus (7.2) holds with the explicit matrix

\[
h_g=D^{-1}U(r),\qquad\det h_g=a^{-1}.            \tag{7.3}
\]

Equality on the topological generators \(s,t\) proves equality of the continuous homomorphisms in (7.2). Since conjugation by \(h_g\) is an automorphism, (7.2) proves preservation of the kernel, not just an inclusion. Composition in \(H\) proves that the induced maps \(\sigma_p\) form a homomorphism. It is continuous, since the finite evaluations of \(\lambda\) and \(f\) determine it.

For an arbitrary upper triangular invertible matrix \(h=\begin{pmatrix}\alpha&\beta\\0&\delta\end{pmatrix}\), the automorphism \(I_h\) sends \(S\) to \(S^{\delta/\alpha}\). The map \(I_h\mapsto\delta/\alpha\) is therefore a homomorphism; it is well-defined because scalar matrices give the same conjugation. Its kernel is the group of conjugations by \(U(v)\), \(v\in\mathbb F_p\), of order \(p\). Formula (7.3) has ratio \(a\), proving all assertions. □

### Corollary 7.2 — all quadratic characters of joint standard congruence images

For a finite set \(J\) of primes at least 5, put

\[
\sigma_J=\prod_{p\in J}\sigma_p,\qquad E_J=\sigma_J(H).
\]

Every quadratic character of \(E_J\) is a sum of the Legendre characters of \(\lambda\bmod p\), \(p\in J\), under pullback to \(H\). These characters are independent on \(G\). The same statement, with finite sums, holds for continuous quadratic characters of the actual joint image over any set of primes at least 5, including all primes \(p\equiv5\pmod{12}\).

**Proof.** Proposition 7.1 gives a homomorphism

\[
E_J\to\prod_{p\in J}\mathbb F_p^\times,
\]

whose kernel is a subgroup of \(\prod_{p\in J}(\mathbb F_p,+)\), hence has odd order. Its composite with \(\sigma_J\) is \(g\mapsto(\lambda_g\bmod p)_p\). Cyclotomic surjectivity on \(G\) and the Chinese remainder theorem make this map onto. A homomorphism to \(\mathbb F_2\) kills an odd-order kernel, and thus factors uniquely through the displayed product. Each factor \(\mathbb F_p^\times\) is cyclic of even order and has exactly one nonzero quadratic character, its Legendre character. Independence on \(G\) follows from the same cyclotomic prescriptions. For infinitely many primes, continuity gives factorization through a finite set of coordinates, as in Corollary 4.3. □

This computation proves the actual kernel invariance and induced action required for using these congruence quotients. In this entire route the relative quadratic-character space is zero. It gives no assertion about characters obtained from other generating pairs or other finite quotients of the free group.

## 8. Full realization of the standard adelic congruence image

After the independent matrix calculation in §7 was written, a published source was opened that identifies its arithmetic parameter: Ivan Marin, *Characters of the Grothendieck–Teichmüller group through rigidity of the Burau representation*, Ann. Fac. Sci. Toulouse **17** (2008), 765–780, §4, printed pp. 774–776, especially the displayed formula on p. 776; DOI `10.5802/afst.1202`; <https://www.numdam.org/item/10.5802/afst.1202.pdf>. The source is used for the pointwise Galois formula below. All group identifications, the congruence bounds, the image calculation, and the abelianization calculation are proved here.

The representation (7.1) combines into

\[
\pi:B\twoheadrightarrow SL_2(\widehat{\mathbb Z}),
\qquad s\mapsto S,\quad t\mapsto T_0.             \tag{8.1}
\]

It is onto: for every \(n\), upper and lower elementary unipotents generate \(SL_2(\mathbb Z/n)\), and they are powers of the reductions of \(S,T_0\). To verify the generation assertion over \(\mathbb Z/n\), first make the top entry of a unimodular first column a unit by adding a multiple of the bottom entry; such a multiple exists modulo each prime divisor, hence by the Chinese remainder theorem. Then use row elimination, and express the remaining diagonal unit matrix as a product of elementary unipotents. Surjectivity onto every finite congruence quotient and compactness prove surjectivity of (8.1).

### Proposition 8.1 — the global parameter and its parity

There is a unique continuous map \(r:H\to8\widehat{\mathbb Z}\) such that

\[
\pi\iota(g)=I_{h_g}\pi,
\qquad
h_g=\begin{pmatrix}1&r(g)\\0&\lambda_g\end{pmatrix}.
                                                        \tag{8.2}
\]

It satisfies

\[
r(gh)=r(g)+\lambda_g r(h).                       \tag{8.3}
\]

Define the continuous cocycle

\[
k(g)=-r(g)/8\in\widehat{\mathbb Z}.
\]

For every \(g\in H\),

\[
k(g)\bmod2=\epsilon_2(\lambda_g),\qquad
\epsilon_2(\lambda)=\frac{\lambda_2^2-1}{8}\bmod2,
                                                        \tag{8.4}
\]

where \(\lambda_2\in\mathbb Z_2^\times\) is the 2-adic component. In particular \(k(H_1)\subset2\widehat{\mathbb Z}\).

**Proof.** Write \(\pi\iota(g)(t)=\begin{pmatrix}u&v\\w&2-u\end{pmatrix}\). The proof of Proposition 7.1 applies over \(\widehat{\mathbb Z}\) once \(w\) is known to be a unit. At every odd prime, generation modulo \(p\) proves \(w\not\equiv0\pmod p\), as in that proof. Modulo 2, both \(x=s^2\) and \(y=t^2\) map to 1, hence \(f\) maps to 1 and \(\pi\iota(g)(t)\equiv T_0\). Its lower left entry is nonzero modulo 2. Thus \(w\) is a unit in the product ring \(\widehat{\mathbb Z}\). The braid relation now gives \(w=-\lambda^{-1}\), and the previous calculation gives

\[
r(g)=\lambda_g(u-1).
\]

This gives (8.2) with the normalized upper left entry 1. Commuting with both \(S\) and \(T_0\) shows directly that a matrix of this normalized form acts trivially by conjugation only when \(\lambda=1,r=0\); this proves uniqueness. All its coordinates depend continuously on \(\lambda,f\).

For the multiplication, right-conjugation gives \(I_{h_g}I_{h_h}=I_{h_hh_g}\), and

\[
\begin{pmatrix}1&r(h)\\0&\lambda_h\end{pmatrix}
\begin{pmatrix}1&r(g)\\0&\lambda_g\end{pmatrix}
=\begin{pmatrix}1&r(g)+\lambda_g r(h)\\0&\lambda_g\lambda_h\end{pmatrix}.
\]

Uniqueness therefore proves (8.3), with the target's given order of multiplication.

We prove the divisibility and parity at the prime 2. Put \(X=S^2\), \(Y=T_0^2\). Direct multiplication gives

\[
C=[X,Y]=\begin{pmatrix}13&8\\8&5\end{pmatrix}.
\]

Modulo 8 this is the scalar \(5I\), so the group generated by \(X,Y\) has central commutator subgroup generated by \(5I\). Hence \(\pi(f)\bmod8\) is scalar. It follows that \(\pi\iota(g)(t)\equiv T_0^{\lambda_g}\pmod8\), and therefore \(r(g)\equiv0\pmod8\).

Modulo 16, \(C\) still commutes with \(X\) and \(Y\), as direct multiplication verifies. The class-two formula for the target, proved in the frozen reconstruction, therefore gives

\[
\pi(f)\equiv C^{q_g}\pmod{16},
\qquad q_g=\frac{\lambda_g^2-1}{24}.
\]

This formula follows from \(3q_g=d(d+1)/2\) in the central commutator coordinate of the three-cycle. No change of the parameter normalization is made here.

The upper right entry of \(C^{q_g}\) is \(8q_g\bmod16\). Indeed, \(C^2\equiv9I\pmod{16}\), \(C^4\equiv I\pmod{16}\), and the four residues verify the assertion. Write \(\pi(f)=\begin{pmatrix}\alpha&\beta\\\gamma&\delta\end{pmatrix}\). Direct conjugation gives the upper left entry

\[
u=1+\lambda_g\alpha\beta
\]

in \(\pi(f)^{-1}T_0^{\lambda_g}\pi(f)\). Since \(\alpha\) is odd and \(\beta\equiv8q_g\pmod{16}\),

\[
r(g)=\lambda_g^2\alpha\beta\equiv8q_g\pmod{16}.
\]

Division by 8 and reduction modulo 2 give (8.4), because 3 is odd. The map \(\epsilon_2\) is a homomorphism on \(\widehat{\mathbb Z}^\times\): expand \((\lambda_2\mu_2)^2-1=(\lambda_2^2-1)\mu_2^2+(\mu_2^2-1)\), divide by 8, and reduce modulo 2. □

Define the compact group

\[
\mathcal K=\{(\lambda,k)\in\widehat{\mathbb Z}^{\times}
            \times\widehat{\mathbb Z}:
            k\bmod2=\epsilon_2(\lambda)\},
\]

with multiplication

\[
(\lambda,k)(\mu,l)=(\lambda\mu,k+\lambda l).
                                                        \tag{8.5}
\]

This is a closed subgroup of the displayed semidirect product, by (8.4) and the oddness of \(\lambda\). Proposition 8.1 gives a continuous homomorphism

\[
\Xi:H\to\mathcal K,\qquad \Xi(g)=(\lambda_g,k(g)).
                                                        \tag{8.6}
\]

For the permitted standard based embedding of \(G_{\mathbb Q}\), Marin's displayed Galois formula on printed p. 776 reads, in exactly the matrices above,

\[
\pi\iota(\sigma)(t)
 =U(-8\kappa_2(\sigma))^{-1}
     \bigl(\operatorname{diag}(1,\lambda_\sigma)^{-1}
            T_0\operatorname{diag}(1,\lambda_\sigma)\bigr)
     U(-8\kappa_2(\sigma)),
\]

where the compatible positive roots define

\[
\sigma(2^{1/n})=\zeta_n^{\kappa_2(\sigma)\bmod n}\,2^{1/n},
\quad \zeta_n=e^{2\pi i/n}.
\]

Comparison with (8.2), using its uniqueness, gives the pointwise equality

\[
k(\sigma)=\kappa_2(\sigma).                      \tag{8.7}
\]

The source states this at each prime; those coordinate equalities give (8.7) in \(\widehat{\mathbb Z}\). The cocycle law in this record has already been checked directly in (8.3), so it does not depend on translating a composition-order convention from the source.

### Proposition 8.2 — actual full profinite realization in this representation

The actual images satisfy

\[
\Xi(G_{\mathbb Q})=\Xi(G)=\Xi(H)=\mathcal K,
\qquad k(G_{\mathbb Q}\cap H_1)=k(H_1)=2\widehat{\mathbb Z}.
                                                        \tag{8.8}
\]

**Proof.** Write \(K=\mathbb Q^{\rm cyc}=\mathbb Q^{\rm ab}\), using Kronecker–Weber. On \(G_K=\ker\chi_{\rm cyc}\), the Kummer cocycle \(\kappa_2\) is a continuous homomorphism. Its image \(A\) is a closed additive subgroup of \(\widehat{\mathbb Z}\), since \(G_K\) is compact.

For every positive integer \(n\), the defining equation of \(\kappa_2\) gives the exact equivalence

\[
A\subset n\widehat{\mathbb Z}
\quad\Longleftrightarrow\quad 2^{1/n}\in K.       \tag{8.9}
\]

For \(n=2\), the right side holds because \(\sqrt2=\zeta_8+\zeta_8^{-1}\). For \(n>2\), the polynomial \(X^n-2\) is irreducible by Eisenstein at 2; the field generated by its positive real root is contained in \(\mathbb R\) and does not contain its nonreal roots. It is consequently not normal over \(\mathbb Q\). Every finite subfield of the abelian extension \(K/\mathbb Q\) is Galois over \(\mathbb Q\), so \(2^{1/n}\notin K\) for \(n>2\).

A closed additive subgroup of \(\widehat{\mathbb Z}\) is an ideal: it is stable under integer multiplication, and continuity and the density of \(\mathbb Z\) make it stable under multiplication by every element of \(\widehat{\mathbb Z}\). Such an ideal is \(\prod_p p^{e_p}\mathbb Z_p\), with \(e_p\in\mathbb Z_{\geq0}\cup\{\infty\}\). This follows by the coordinate idempotents and the classification of ideals in each \(\mathbb Z_p\). By (8.9), the ideal is contained in \(2\widehat{\mathbb Z}\), contained in no \(p\widehat{\mathbb Z}\) for odd \(p\), and contained in no \(4\widehat{\mathbb Z}\). Therefore

\[
\kappa_2(G_K)=2\widehat{\mathbb Z}.               \tag{8.10}
\]

This is equality of a closed full profinite image, not just surjectivity of individual finite projections.

Now take an arbitrary \((\lambda,k)\in\mathcal K\). Cyclotomic surjectivity provides \(\sigma_0\in G_{\mathbb Q}\) with multiplier \(\lambda\). By (8.4) and (8.7), \(k-\kappa_2(\sigma_0)\in2\widehat{\mathbb Z}\). Equation (8.10) gives an actual \(\sigma_1\in G_K\) with that entire profinite Kummer value. The cocycle law gives

\[
\Xi(\sigma_1\sigma_0)=(\lambda,k).
\]

Thus \(\Xi(G_{\mathbb Q})=\mathcal K\). The inclusions \(G_{\mathbb Q}\subset G\subset H\), (8.6), and (8.10) prove all of (8.8). □

### Proposition 8.3 — abelianization of this full image

The multiplier induces a topological isomorphism

\[
\mathcal K^{\rm ab}\xrightarrow{\ \sim\ }
\widehat{\mathbb Z}^{\times}.                    \tag{8.11}
\]

**Proof.** The kernel of the multiplier is \(\{1\}\times2\widehat{\mathbb Z}\), and the quotient is abelian. To prove that this is precisely the closed commutator subgroup, choose the unit \(\mu\in\widehat{\mathbb Z}^{\times}\) with \(\mu_2=3\) and \(\mu_p=1\) at every odd prime. Then \(\epsilon_2(\mu)=1\), so

\[
a=(-1,0),\quad b=(\mu,1)
\]

are both in \(\mathcal K\). Using the exact multiplication (8.5),

\[
[a,b]=(1,-2).
\]

The closed procyclic subgroup generated by this commutator is all of \(\{1\}\times2\widehat{\mathbb Z}\). This proves equality with the closed commutator subgroup. The resulting continuous bijection between compact profinite groups is a topological isomorphism. □

The map

\[
(\lambda,k)\longmapsto
I_{\left(\begin{smallmatrix}1&-8k\\0&\lambda\end{smallmatrix}\right)}
\]

is an injective continuous homomorphism from \(\mathcal K\) onto the actual standard adelic congruence action image: its multiplication was checked in (8.3), and its kernel is trivial by the uniqueness argument for (8.2). Thus (8.8) is an equality of the actual H-, G-, and Galois images in this automorphism group, and (8.11) computes its full profinite abelianization. This route has a completed realization proof, but its relative character space vanishing on G is zero. It does not complete the target's asserted nonzero relative-character family.

## 9. An actual nonzero invariant character on (H_1) and its extension obstruction

The realization in §8 gives a concrete test of the separate requirement that the target's characters be defined on all of \(H\).

### Proposition 9.1

The formula

\[
\psi:H_1\to\mathbb F_2,\qquad
\psi(h)=k(h)/2\bmod2                             \tag{9.1}
\]

defines a continuous surjective homomorphism invariant under conjugation by \(H\). It has no extension to a homomorphism \(H\to\mathbb F_2\). Its restriction to \(G_{\mathbb Q}\cap H_1\) is nonzero.

**Proof.** Proposition 8.2 gives \(k(H_1)=2\widehat{\mathbb Z}\), so division by 2 is well-defined and (9.1) is continuous and onto. The cocycle law becomes an additive homomorphism on \(H_1\). For \(g\in H\), \(h\in H_1\), the exact semidirect-product law gives

\[
k(ghg^{-1})=\lambda_g k(h).
\]

After division by 2 and reduction modulo 2, the oddness of \(\lambda_g\) proves conjugation invariance.

By Proposition 8.2, choose actual \(a,b\in G_{\mathbb Q}\subset H\) with

\[
\Xi(a)=(-1,0),\qquad\Xi(b)=(\mu,1),
\]

where \(\mu\) is the profinite unit specified in Proposition 8.3. Then \([a,b]\in G_{\mathbb Q}\cap H_1\), and the displayed commutator computation gives \(k([a,b])=-2\). Hence

\[
\psi([a,b])=1.
\]

Every homomorphism from \(H\) to the abelian group \(\mathbb F_2\) sends \([a,b]\) to zero. Thus no such homomorphism restricts to \(\psi\). The same calculation proves the stated nonzero restriction to the Galois subgroup. □

This is an actual nonzero full profinite character of \(H_1\), with actual witnesses and an exact extension obstruction. It satisfies neither of the target's two additional requirements: the target characters extend to \(H\), and vanish on \(G\). The obstruction is proved by the explicit commutator, not inferred from a categorical distinction.

## 10. Arbitrary generating pairs in (SL_2(\mathbb F_p))

This next route moves from the standard pair in §7 to arbitrary generating pairs. It constructs actual continuous characters on \(H_1\), records their exact covariance, and proves vanishing for a large class of triples. No nonzero relative character is inferred from the dimension of an ambient finite permutation group.

### Lemma 10.1 — exact boundary and symmetry formulas

Let \(\theta(x)=y,\theta(y)=x\) and \(\omega(x)=y,\omega(y)=z\). For \(g=(\lambda,f)\in H\), put \(d=(\lambda-1)/2\) and

\[
F_0=f(x,y),\quad F_1=f(y,z),\quad F_2=f(z,x),
\quad w=F_1y^dF_0.
\]

Then the following equalities hold in the full free profinite group or its continuous automorphism group:

\[
\phi_g(z)=w^{-1}z^\lambda w,                    \tag{10.1}
\]

\[
\phi_g\theta=I_{F_0}\theta\phi_g,
\qquad
\phi_g\omega=I_{y^dF_0}\omega\phi_g.             \tag{10.2}
\]

**Proof.** The two-cycle gives \(\theta(F_0)=F_0^{-1}\), which proves the first equality of (10.2) on both generators. To compute the boundary image, apply \(\theta\) to the three-cycle

\[
F_2z^dF_1y^dF_0x^d=1.
\]

We have \(\theta(z)=yzy^{-1}=x^{-1}zx\), and hence

\[
\theta(F_2)=yF_1^{-1}y^{-1},\qquad
\theta(F_1)=x^{-1}F_2^{-1}x.
\]

The transformed identity reduces to

\[
yF_1^{-1}z^{d+1}F_2^{-1}x^{d+1}F_0^{-1}y^d=1.
\]

Substitute \(F_2^{-1}=z^dF_1y^dF_0x^d\) from the original three-cycle. Since \(2d+1=\lambda\), the result is

\[
yF_1^{-1}z^\lambda F_1y^dF_0x^\lambda F_0^{-1}y^d=1.
\]

Rearrangement gives

\[
F_1^{-1}z^\lambda F_1
=y^{-d-1}F_0x^{-\lambda}F_0^{-1}y^{-d}.
\]

Conjugating this equality by \(y^dF_0\) yields

\[
w^{-1}z^\lambda w
 =F_0^{-1}y^{-\lambda}F_0x^{-\lambda}
 =\phi_g(z),
\]

which proves (10.1). On \(x\), the second equality of (10.2) is immediate; on \(y\), it is exactly (10.1). □

There is an exact outer action of \(S_3\) in this calculation: \(\theta^2=\omega^3=1\) and

\[
\theta\omega\theta=I_x\omega^{-1}.
\]

This last equality is checked on \(x,y\). After passing to outer automorphisms, it is the usual presentation of \(S_3\); its action is faithful already on \(F^{\rm ab}\). Equations (10.2) prove commutation with the outer action, with the displayed inner corrections retained.

### Lemma 10.2 — simultaneous conjugacy from the three traces

Let \(p\geq5\), and suppose \(A,B\in SL_2(\mathbb F_p)\) generate that group. A second generating pair \(A',B'\) with

\[
\operatorname{tr}A'=\operatorname{tr}A=a,
\quad\operatorname{tr}B'=\operatorname{tr}B=b,
\quad\operatorname{tr}(A'B')=\operatorname{tr}(AB)=c
\]

is simultaneously conjugate to \(A,B\) by a matrix \(P\in GL_2(\mathbb F_p)\), unique modulo scalar matrices.

**Proof.** Cayley–Hamilton gives

\[
A^2=aA-I,\quad B^2=bB-I,
\quad BA=-AB+bA+aB+(c-ab)I.                      \tag{10.3}
\]

The last equality follows by expanding \((AB)^{-1}=B^{-1}A^{-1}\) and using \(AB+(AB)^{-1}=cI\). Thus every word in \(A,B\) lies in the span of \(I,A,B,AB\). Because the pair generates \(SL_2(\mathbb F_p)\), its algebra contains all upper and lower elementary unipotents, then the two off-diagonal matrix units and their products. The algebra is consequently all of \(M_2(\mathbb F_p)\), and the four displayed matrices are a basis.

The abstract algebra with generators satisfying (10.3) is spanned by four elements, by moving every occurrence of BA to the displayed order and reducing squares. Its surjection to \(M_2(\mathbb F_p)\) is therefore an isomorphism. The same holds for \(A',B'\). Hence the basis map \(A\mapsto A', B\mapsto B'\) extends to an algebra automorphism of \(M_2(\mathbb F_p)\).

Every such automorphism is inner by a matrix over \(\mathbb F_p\): the images of the standard matrix units form another system of matrix units; choose a nonzero vector in the image of the first diagonal idempotent and obtain the second basis vector by the image of the second-first matrix unit. In this basis all the image matrix units are the standard ones. Finally, a matrix commuting with all of \(M_2(\mathbb F_p)\) is scalar. This proves existence and uniqueness modulo scalars. □

### Proposition 10.3 — actual determinant-square-class characters of (H_1)

For every epimorphism

\[
\pi_{A,B}:F\twoheadrightarrow SL_2(\mathbb F_p),
\quad x\mapsto A,\quad y\mapsto B,
\]

each \(h\in H_1\) preserves \(\ker\pi_{A,B}\). There is a unique class \(P_h\in PGL_2(\mathbb F_p)\) such that

\[
\pi_{A,B}\phi_h=I_{P_h}\pi_{A,B}.               \tag{10.4}
\]

The formula

\[
\eta_{A,B}(h)=\operatorname{Legendre}_p(\det P_h)
                   \in\mathbb F_2               \tag{10.5}
\]

defines a continuous homomorphism, with no assertion here that it is nonzero. It is zero at exactly those \(h\) whose induced automorphism in (10.4) is inner by an element of \(SL_2(\mathbb F_p)\).

**Proof.** The evaluated pair is

\[
A'=A,\qquad B'=f_h(A,B)^{-1}Bf_h(A,B).
\]

It generates \(SL_2(\mathbb F_p)\), because \(\phi_h\) is a full automorphism of \(F\). The traces of \(A,B\) are preserved. Formula (10.1), with \(\lambda=1\), preserves the trace of \((AB)^{-1}\), and hence that of \(AB\). Lemma 10.2 proves (10.4), including its uniqueness. Equality (10.4) proves preservation of the kernel as in Proposition 7.1.

If the representative of \(P_h\) is multiplied by a scalar, its determinant is multiplied by a square, so (10.5) is well-defined. Composition of the induced automorphisms gives \(P_{h_1h_2}=P_{h_2}P_{h_1}\) in PGL, which proves additivity of (10.5). Continuity follows from the finite evaluation of \(f_h\) and uniqueness of the conjugating class.

Finally, \(I_P\) is conjugation by a determinant-one matrix precisely when \(\det P\) is a square. In one direction rescale P to determinant one. In the other, equality with conjugation by a determinant-one matrix makes their ratio scalar, by the centralizer calculation in Lemma 10.2. This proves the final statement with the exact quotient map \(PGL_2(\mathbb F_p)\to\mathbb F_p^\times/(\mathbb F_p^\times)^2\). □

### Proposition 10.4 — exact covariance and forced vanishing

The character (10.5) depends only on the simultaneous \(GL_2(\mathbb F_p)\)-conjugacy class of the pair. It is unchanged when the epimorphism is precomposed by \(\theta\) or \(\omega\). For \(g\in H\), set \(\pi'=\pi_{A,B}\phi_g\); then

\[
\eta_{\pi}(ghg^{-1})=\eta_{\pi'}(h)
\qquad(h\in H_1).                               \tag{10.6}
\]

If any one of \(A,B,(AB)^{-1}\) has trace square equal to 4, then \(\eta_{A,B}\) is identically zero.

**Proof.** Simultaneous conjugation changes \(P_h\) by conjugation and preserves its determinant square class. For \(h\in H_1\), both identities in (10.2) have the inner correction \(I_{f_h}\). Moving this correction to the other side and evaluating by \(\pi\) changes a conjugating matrix for \(\pi\) to one for \(\pi\theta\) or \(\pi\omega\) by multiplication by \(\pi(f_h)^{\pm1}\). That matrix has determinant one, so (10.5) is unchanged. For example,

\[
\pi\theta\phi_h
 =I_{\pi(f_h^{-1})}\pi\phi_h\theta
 =I_{\pi(f_h^{-1})}I_{P_h}\pi\theta,
\]

which proves the assertion for \(\theta\), and the calculation for \(\omega\) is identical. Formula (10.6) follows directly from

\[
\pi\phi_g\phi_h\phi_g^{-1}
 =I_{P_{\pi',h}}\pi\phi_g\phi_g^{-1}
 =I_{P_{\pi',h}}\pi.
\]

Suppose first that \(\operatorname{tr}(A)^2=4\). It is not scalar, since otherwise A and B could not generate the nonabelian group. Thus \(A=\varepsilon I+N\), where \(\varepsilon=\pm1\), \(N\neq0\), and \(N^2=0\). Its invertible centralizers have the form \(aI+bN\) with \(a\neq0\), and determinant \(a^2\). The conjugating matrix in (10.4) centralizes A, since \(A'=A\), so its determinant is a square. This proves vanishing. Precomposition by \(\theta\), \(\omega\), or \(\omega^2\) moves either of the other two matrices into the first position and preserves the character, proving all cases. □

The same kernel-preservation statement descends to every epimorphism \(F\to PSL_2(\mathbb F_p)\). Indeed, lift the two generators to A,B in SL. These lifts generate SL: their subgroup surjects to PSL and would otherwise have index two in SL; but SL is perfect for \(p\geq5\), because commutators with \(\operatorname{diag}(a,a^{-1})\), for \(a^2\neq1\), produce every upper and lower unipotent. An index-two subgroup would contradict perfectness. Formula (10.4) now descends to PSL. Changing a lift by a central sign does not change \(f_h(A,B)\), since \(f_h\in F'\), so the determinant-square-class character is independent of those choices.

Consequently, for any finite list of such quotients there is an actual homomorphism from \(H_1\) to the product of their explicitly specified \(C_2\) outer-conjugation quotients. The formulas above prove both its domain and its covariance. Its image has not been proved to contain any vector outside the arithmetic image. No extension of these individual characters from \(H_1\) to \(H\), no vanishing on \(G\), and no joint surjectivity is being inferred. Proposition 9.1 explains by an actual commutator why the extension step must also be proved.

## 11. The first target prime: the complete generating-triple action at (p=5)

The arbitrary-pair route in §10 can be settled completely at the first prime of the target's congruence class. The conclusion concerns the specified finite actions, since the statement-only target does not prescribe a finite quotient for its character labelled by 5.

### Proposition 11.1

For every generating pair \(A,B\in SL_2(\mathbb F_5)\), the actual character \(\eta_{A,B}:H_1\to\mathbb F_2\) in (10.5) is zero.

**Proof.** The nonidentity elements of \(PSL_2(\mathbb F_5)\) have orders 2, 3 or 5. This follows directly from the characteristic polynomial of a lift to SL: a split semisimple eigenvalue lies in \(\mathbb F_5^\times\), of order dividing 4, and gives projective order dividing 2; a nonsplit eigenvalue has norm one in \(\mathbb F_{25}^\times\), hence order dividing 6 and projective order dividing 3; a nonsemisimple noncentral lift has projective order 5 and trace square 4.

The projective images of \(A,B,C=(AB)^{-1}\) generate the nontrivial perfect group \(PSL_2(\mathbb F_5)\). Perfectness follows from the elementary commutator proof for SL at the end of §10 and passage to a quotient.

We prove that one of these three projective images has order 5. An identity entry would leave a cyclic generated group, so all three are nonidentity. Suppose their orders were all in \(\{2,3\}\). Up to reordering the three boundary generators, the group would be a quotient of one of the triangle groups with order triples

\[
(2,2,2),\quad(2,2,3),\quad(2,3,3),\quad(3,3,3).
\]

Each is solvable; the following presentation computations supply the needed fact. For \((2,2,n)\), two involutions whose product has order dividing \(n\) generate a quotient of the dihedral group of order \(2n\). For \((2,3,3)\), write

\[
\Delta=\langle r,s\mid r^2=s^3=(rs)^3=1\rangle.
\]

The kernel of the map \(\Delta\to C_3\), \(r\mapsto0,s\mapsto1\), is generated by \(r,srs^{-1},s^2rs^{-2}\), as the Schreier procedure shows. These are involutions and their ordered product is 1. Thus the third equals the inverse of the product of the first two, and its being an involution forces the first two to commute. The kernel is a quotient of \(C_2^2\), proving solvability.

For \((3,3,3)\), start with

\[
\Delta=\langle r,s\mid r^3=s^3=(rs)^3=1\rangle.
\]

The map \(r,s\mapsto1\in C_3\) has kernel generated by \(a=sr^{-1}\), \(b=rsr^{-2}\). The Schreier relation from \(s^3\) eliminates the third conjugate as \((ab)^{-1}\); conjugation by r sends \(a\mapsto b\), \(b\mapsto(ab)^{-1}\). Since \(rs=br^2\), the remaining relation \((rs)^3=1\) becomes

\[
b\,a\,(ab)^{-1}=[b,a]=1.
\]

Consequently this kernel is abelian (a quotient of \(\mathbb Z^2\)), and the triangle group is solvable. Reordering the order triple causes no issue: swapping two boundary generators and conjugating the third preserves the relation that their product is 1, exactly as in the \(S_3\) formulas following Lemma 10.1.

A solvable perfect group is trivial: its derived series is constant if it is perfect and terminates if it is solvable. Thus none of these triangle groups can surject onto the nontrivial perfect group \(PSL_2(\mathbb F_5)\). The assumed absence of order 5 is impossible.

The lift of the order-five boundary matrix has trace square 4. Proposition 10.4 now gives \(\eta_{A,B}=0\). □

### Corollary 11.2 — equality of the actual H- and G-images on these finite sets

For \(D=SL_2(\mathbb F_5)\) or \(D=PSL_2(\mathbb F_5)\), let

\[
\mathcal T_D=\operatorname{Epi}_{\rm cont}(F,D)/\operatorname{Inn}(D),
\]

with the finite precomposition action induced by \(\phi_h\). The subgroup \(H_1\) acts trivially on \(\mathcal T_D\), and the actual permutation images of \(H\) and \(G\) on this set are equal. Therefore every quadratic character factoring through either of these actual permutation actions and vanishing on \(G\) is zero.

**Proof.** Proposition 11.1 and the exact square-class criterion in Proposition 10.3 make the automorphism induced by each \(h\in H_1\) inner on every quotient to SL. The descent to PSL proved at the end of §10 gives the same conclusion there. Thus every point of \(\mathcal T_D\) is fixed. For any \(h\in H\), choose \(g\in G\) with \(\lambda_g=\lambda_h\); then \(hg^{-1}\in H_1\), so h and g induce the same permutation. This is equality of actual finite images, which proves the final character assertion. □
