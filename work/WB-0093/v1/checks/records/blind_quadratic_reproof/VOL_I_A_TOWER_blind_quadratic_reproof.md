# Independent statement-only re-proof attempt

**Model:** GPT-6 Astra Pro  
**Reasoning effort:** not exposed; no effort setting is claimed  
**Date:** 30 November 2026  
**Status:** the full assertion is neither proved nor refuted in this record.

This record contains original deductions from the supplied statement, complete proofs of useful representations and their character constraints, and an exact description of the remaining question. I did not open any pre-existing local source, paper, ledger, record, or another worker's file. The only local files read are this original record, the original programs created in this directory, and the explicitly identified public Ihara paper downloaded from its institutional preprint server. That external source and its reading derivatives are outside the deliverable payload; only its citation, public URL, SHA-256 digests, and page locators are retained below.

Web searches returned snippets from November 2026 notes about Nakamura–Schneps relations, elliptic-point characters, and invertibility of the Grothendieck–Teichmüller monoid. Later searches continued to return the monoid note, including an expanded abstract and a short proof-method excerpt, despite explicit domain and date exclusions. I did not open any of those notes and do not use their assertions or proof methods. The established external inputs actually used below are identified with opened locators where used: the Galois embedding and cyclotomic surjectivity in Section 10, Ihara's beta/gamma theorem and Furusho's normalization in Section 17, unrestricted free-profinite automorphism lifting in Section 18, and relative extension theory in Section 20. Standard free-group, finite-group, and surface arguments used for further deductions are supplied in the relevant sections.

**Current proved position.** Sections 14, 17, and 19 construct explicit continuous characters \(\theta_p=\Psi_p\circ\rho_{12,p}:H\to\mathbb F_2\) and prove \(\theta_p(P)=0\). Sections 18 and 22 realize every quadratic pattern in explicitly defined infinite metabelian and relative pro-p quotients. Section 21 proves the full profinite isomorphism \(\mathcal A\cong\widehat{\mathbb Z}\times H_1\), where \(\mathcal A\) is a specified automorphism stabilizer in \(C_2\amalg C_3\). The image of the actual full profinite \(H_1\) on these quadratic coordinates remains unknown in this reconstruction. In particular, nontriviality of even one of the constructed characters on \(H_1\), joint surjectivity, and the requested dimension lower bounds have not been proved.

## 1. The statement under investigation

Write \(F=\widehat F(x,y)\), \(z=(xy)^{-1}\), and use positive commutators
\[
[a,b]=aba^{-1}b^{-1}.
\]
The supplied group \(H\) consists of pairs \((\lambda,f)\in\widehat{\mathbb Z}^{\times}\times F'\) such that
\[
\phi(x)=x^\lambda,\qquad
\phi(y)=f^{-1}y^\lambda f
\]
is an automorphism and, with \(d=(\lambda-1)/2\),
\[
f(y,x)f(x,y)=1,
\]
\[
f(z,x)z^d f(y,z)y^d f(x,y)x^d=1.
\]
The subgroup \(P\) additionally satisfies the full profinite Drinfeld pentagon specified in the assignment. Put \(H_1=\ker(\lambda:H\to\widehat{\mathbb Z}^{\times})\).

The target is a family of continuous homomorphisms \(H\to\mathbb F_2\), zero on \(P\), indexed by primes \(p\equiv5\pmod {12}\), whose joint restriction to \(H_1\) is onto the whole product. The following work does not construct even one nonzero character with this required vanishing property. In particular, no dimension lower bound is claimed.

## 2. An exact boundary formula from the two supplied relations

This calculation is useful because it does not assume the pentagon. Write
\[
F_0=f(x,y),\qquad G=f(y,z),\qquad J=f(z,x).
\]
The three-cycle is
\[
Jz^dGy^dF_0x^d=1. \tag{2.1}
\]
Apply it with \((x,y)\) replaced by \((y,x)\). Its third argument is
\[
z'=(yx)^{-1}=x^{-1}zx=yzy^{-1}.
\]
Functoriality of evaluating a profinite word, together with the two-cycle, gives
\[
f(z',y)=yG^{-1}y^{-1},\qquad
f(x,z')=x^{-1}J^{-1}x,\qquad
f(y,x)=F_0^{-1}.
\]
After substituting these expressions, the swapped three-cycle becomes
\[
G^{-1}z^{d+1}J^{-1}x^{d+1}F_0^{-1}y^{d+1}=1. \tag{2.2}
\]
Equation (2.1) also gives
\[
J^{-1}=z^dGy^dF_0x^d.
\]
Substitution in (2.2) yields
\[
G^{-1}z^\lambda G
=y^{-(d+1)}F_0x^{-\lambda}F_0^{-1}y^{-d}.
\]
Conjugating this equality by \(F_0^{-1}y^{-d}\) proves
\[
\phi(z)=r z^\lambda r^{-1},\qquad
r=F_0^{-1}y^{-d}G^{-1}.
\]
Finally, a cyclic rearrangement of (2.1) says
\[
r=x^dJz^d.
\]
Thus an explicit formula, with the conjugator reduced by the commuting power of \(z\), is
\[
\boxed{\displaystyle
\phi(z)=x^d f(z,x)\,z^\lambda\,f(z,x)^{-1}x^{-d}.}
\tag{2.3}
\]
All substitutions occur in the given free profinite group. No finite approximation or extension to a braid group is used in this derivation.

## 3. Compactness, countability, and the exact quotient being asked for

### 3.1 Compactness and a countable base

A continuous endomorphism of the free profinite group \(F\) is determined by its values on \(x,y\). Consequently \(\operatorname{End}(F)\) is homeomorphic to \(F^2\). Its surjective elements form a closed subset: for every finite continuous quotient \(F\to Q\), the condition that the two images generate \(Q\) is a condition on a finite set, and the surjectivity condition is the intersection of these conditions. A closed subgroup of \(F\) surjecting onto every finite quotient is all of \(F\), by compactness and separation by finite quotients.

For completeness, a surjective endomorphism of a finitely generated profinite group is injective. There are finitely many open normal subgroups of any given index, because homomorphisms to a fixed finite group are determined by the images of a finite generating tuple. Inverse image under a surjective endomorphism permutes this finite collection. Thus every open normal subgroup \(N\) satisfies \(\psi^{-m}(N)=N\) for some positive \(m\). Since \(\ker\psi\subseteq\psi^{-m}(N)\), the kernel lies in every open normal subgroup and is trivial.

The automorphism condition in the definition of \(H\), as a condition on \((\lambda,f)\), is therefore closed. Word evaluation and profinite exponentiation are continuous, so the two defining equations are closed conditions as well. Hence \(H\) is compact. The pentagon is a closed condition, making \(P\) closed. The group \(H_1\) is closed.

There are countably many finite groups up to isomorphism and finitely many homomorphisms from \(F\) to any fixed finite group. This gives \(F\), and then \(H\), a countable base. A compact space with a countable base has only countably many clopen subsets: each clopen subset is a finite union of members of that base. In particular
\[
\left|\operatorname{Hom}_{\mathrm{cont}}(H,\mathbb F_2)\right|\leq\aleph_0.
\tag{3.1}
\]
This is an upper bound. It does not prove the requested lower bound.

### 3.2 A universal elementary abelian quotient

Let
\[
N_P=\overline{\langle\!\langle P\rangle\!\rangle}_H
\]
be the closed normal closure of \(P\), and define
\[
D_P=\overline{\langle P,\ [h,k],\ h^2\mid h,k\in H\rangle},
\qquad E_P=H/D_P.
\tag{3.2}
\]
The subgroup in (3.2) is normal: it contains every commutator, and a conjugate of a generator \(p\in P\) differs from \(p\) by a commutator. The quotient \(E_P\) is a compact abelian group of exponent two. Define
\[
V_P=\{\chi\in\operatorname{Hom}_{\mathrm{cont}}(H,\mathbb F_2):\chi(P)=0\}.
\]
Pullback along the quotient map is the explicit isomorphism
\[
\operatorname{Hom}_{\mathrm{cont}}(E_P,\mathbb F_2)
\overset{\sim}{\longrightarrow}V_P,
\qquad \eta\longmapsto\eta\circ q_P.
\tag{3.3}
\]
Its inverse sends \(\chi\) to \(hD_P\mapsto\chi(h)\); this is well-defined because every generator of \(D_P\) is in \(\ker\chi\).

Here is a direct proof of the product description, without invoking an unproved duality statement. Characters separate points of \(E_P\): a nonidentity point survives in a finite quotient, that quotient is a finite vector space over \(\mathbb F_2\), and a linear functional detects that point. Choose a basis \((\chi_i)_{i\in I}\) of \(V_P\). The map
\[
E_P\longrightarrow\prod_{i\in I}\mathbb F_2,
\qquad e\longmapsto(\chi_i(e))_{i\in I}
\tag{3.4}
\]
is injective by separation and the basis property. Every finite coordinate projection is onto: a proper subspace of a finite-dimensional vector space is annihilated by a nonzero linear functional, which would give a nontrivial finite relation among the chosen basis characters. The image of (3.4) is compact and hence closed. Surjectivity of every finite coordinate projection makes that image dense, so it is the whole product. Thus
\[
\boxed{E_P\simeq\prod_{i\in I}\mathbb F_2,
\qquad |I|=\dim_{\mathbb F_2}V_P\leq\aleph_0.}
\tag{3.5}
\]
The canonical morphism
\[
(H/N_P)^{\mathrm{ab}}\twoheadrightarrow E_P
\tag{3.6}
\]
is induced by the inclusion of its defining closed commutator subgroup in \(D_P\). Equivalently, \(E_P\) is its quotient by the closed subgroup of squares.

The unproved content of the assigned theorem is precisely that the set \(I\) in (3.5) is infinite. Equations (3.3)–(3.6) supply the exact morphisms relating its character and quotient formulations; they do not establish infinitude.

## 4. The cyclotomic coordinate already gives the reduction to H_1

Let \(G\subseteq P\) be the standard image of \(G_{\mathbb Q}\). The established embedding has \(\lambda|_G\) equal to the cyclotomic character. The cyclotomic character is onto \(\widehat{\mathbb Z}^{\times}\): for each \(n\), its projection is the isomorphism
\[
\operatorname{Gal}(\mathbb Q(\mu_n)/\mathbb Q)
\simeq(\mathbb Z/n\mathbb Z)^{\times},
\qquad \sigma(\zeta_n)=\zeta_n^{\chi_n(\sigma)},
\]
and the full image is compact with every finite coordinate projection onto. The opened sources are specified in Section 10.

For every \(h\in H\), choose \(\gamma\in G\) with \(\lambda(\gamma)=\lambda(h)\). Then
\[
h=(h\gamma^{-1})\gamma,\qquad h\gamma^{-1}\in H_1.
\tag{4.1}
\]
Consequently \(H=H_1G\). This is an equality of subsets proved by the displayed multiplication, not a claim of a direct or semidirect product.

The quotient map restricts to a surjective continuous homomorphism
\[
H_1\twoheadrightarrow H/N_P,
\qquad k\longmapsto kN_P.
\]
Its kernel is \(H_1\cap N_P\), so it induces the explicit isomorphism of profinite groups
\[
\boxed{H_1/(H_1\cap N_P)\simeq H/N_P.}
\tag{4.2}
\]
In particular the map \(H_1\to E_P\) is already onto, independently of the unknown size of \(E_P\).

Restriction gives an injective linear map
\[
V_P\hookrightarrow\operatorname{Hom}_{\mathrm{cont}}(H_1,\mathbb F_2).
\tag{4.3}
\]
Indeed, a character in its kernel vanishes on both factors in (4.1). Linear independence of characters in \(V_P\) is therefore preserved on restriction to \(H_1\). This fully proves the relation between the two surjectivity formulations in the assignment.

Also put
\[
V_G=\{\chi\in\operatorname{Hom}_{\mathrm{cont}}(H,\mathbb F_2):\chi(G)=0\}.
\]
The inclusions and upper bounds actually established here are
\[
V_P\subseteq V_G\subseteq\operatorname{Hom}_{\mathrm{cont}}(H,\mathbb F_2),
\qquad \dim V_P\leq\dim V_G\leq\aleph_0.
\tag{4.4}
\]
No nonzero member of the first space has been constructed in this work.

## 5. The prime index set, with an explicit arithmetic proof

The primes \(p\equiv5\pmod {12}\) form a countably infinite set. Here infinitude has an elementary proof. Given a finite set \(S\) of such primes, put
\[
n=2\prod_{p\in S}p,\qquad M=n^2+1.
\]
The number \(M\) is odd and \(M\equiv2\pmod3\). Every prime \(q\mid M\) is \(1\pmod4\), since \(-1\) is a quadratic residue modulo the odd prime \(q\). At least one prime factor of \(M\) is \(2\pmod3\), because their product with multiplicities is \(2\pmod3\). Such a factor is \(5\pmod {12}\). It lies outside \(S\), since \(M\equiv1\pmod p\) for each \(p\in S\).

Increasing enumeration gives a specific bijection \(\mathbb N\to\{p:p\equiv5\pmod {12}\}\). Reindexing product coordinates along this bijection gives a homeomorphism and group isomorphism with \(\mathbb F_2^{\mathbb N}\). The assigned statement imposes no further formula relating \(\theta_p\) to its prime label. Accordingly the exact unresolved assertion remains the infinitude in (3.5); the prime indexing alone supplies no construction of characters.

## 6. An explicit rank-two representation of H

This is a second, independent line of attack, carried through to a complete obstruction for the natural quadratic characters of the representation.

### 6.1 The degree-three kernel and its boundary words

Let
\[
\epsilon:F\twoheadrightarrow C_3,\qquad \epsilon(x)=\epsilon(y)=1,
\qquad K=\ker\epsilon.
\]
The equality \(\epsilon\phi=\lambda\epsilon\) shows that every element of \(H\) preserves \(K\). Use the transversal \(1,x,x^2\). Schreier rewriting gives the free profinite basis
\[
a=x^3,\quad b=yx^{-1},\quad c=xyx^{-2},\quad e=x^2y
\tag{6.1}
\]
of \(K\). The standard finite-index Schreier argument applies directly, or follows by completing the discrete index-three subgroup: the induced profinite topology on any finite-index subgroup of a group is its full profinite topology, since the core of every finite-index subgroup is again finite-index in the larger group.

The three boundary elements are
\[
a=x^3,\qquad B=y^3=bce,\qquad C=z^3=(cab e)^{-1}.
\tag{6.2}
\]
The last formula follows by rewriting the six letters of \((xy)^3\): their nontrivial Schreier factors, in order, are \(c,a,b,e\).

Put \(u=ab\) and \(v=c\). An exact multiplication gives
\[
aBC=abcb^{-1}a^{-1}c^{-1}=[u,v].
\tag{6.3}
\]
Moreover \(a,u,v,B\) is a free basis. Its inverse substitution is
\[
b=a^{-1}u,\qquad c=v,\qquad e=v^{-1}u^{-1}aB.
\]
These formulas supply both directions of the basis change.

### 6.2 Compactification and an explicit deck matrix

Kill the closed normal subgroup of \(K\) generated by \(a,B,C\). Equation (6.3) gives
\[
T=K/\overline{\langle\!\langle a,B,C\rangle\!\rangle}_K
\simeq\widehat{\mathbb Z}^{,2},
\tag{6.4}
\]
with basis the images of \(b,c\), equally the images of \(u,v\).

The normal closure here is stable under conjugation by \(F\). Each of \(x,y,z\) maps to a generator of \(C_3\). For any \(g\in F\), choose a power of the corresponding boundary generator with the same image as \(g\) in \(C_3\); their quotient lies in \(K\), and that power centralizes the boundary element. Thus its \(F\)-conjugacy orbit equals its \(K\)-conjugacy orbit. This proves the asserted stability without identifying different normal closures by assumption.

Conjugation by \(x\) sends
\[
b\longmapsto c,\qquad c\longmapsto (bc)^{-1}
\]
in \(T\). Its matrix in the basis \((b,c)\) is
\[
A=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},
\qquad A^2+A+I=0.
\tag{6.5}
\]
Consequently the quotient of \(F\) by the closed normal closure of \(x^3,y^3,z^3\) has the explicit form
\[
Q_3=T\rtimes_A C_3.
\tag{6.6}
\]
In additive notation for \(T\), the maps are
\[
x\longmapsto(0,1),\qquad y\longmapsto(b,1),
\]
with multiplication \((t,i)(s,j)=(t+A^i s,i+j)\). They satisfy the triangle relations. Conversely the rewriting above expresses every element using \(b,c,x\), with \([b,c]=1\), \(x^3=1\), and the conjugation action (6.5), proving the inverse presentation.

Formula (2.3) and the given formulas for \(x,y\) show that every element of \(H\) preserves the normal subgroup used in (6.6), and hence induces an automorphism of \(T\). This gives a continuous homomorphism
\[
\rho_3:H\longrightarrow\operatorname{GL}_2(\widehat{\mathbb Z}).
\tag{6.7}
\]
Since \(\phi(x)=x^\lambda\), its matrix satisfies
\[
\rho_3(h)A\rho_3(h)^{-1}=A^{\lambda(h)}.
\tag{6.8}
\]

### 6.3 A complete algebraic proof that the determinant is lambda

The action on \(K\) takes each of \(a,B,C\) to a conjugate within \(K\) of its \(\lambda\)-th power. For \(a\) this is direct, and for \(B\) the conjugator \(f\) lies in \(K\). For \(C\), use (2.3); multiplying its conjugator by a suitable power of \(z\) puts it in \(K\) and does not change its conjugation action on \(C\).

Form a class-two quotient \(E\) of \(K\) in which \(a,B,C\) are central. Explicitly, divide by the closed normal subgroup generated by \([K,[K,K]]\), \([a,K]\), \([B,K]\), and \([C,K]\). This quotient is preserved by the action. In it,
\[
\phi(a)=a^\lambda,\quad
\phi(B)=B^\lambda,\quad
\phi(C)=C^\lambda.
\]
Equation (6.3), centrality, and multiplicativity therefore give
\[
[\phi(u),\phi(v)]=\phi([u,v])=(aBC)^\lambda=[u,v]^\lambda.
\tag{6.9}
\]
In a class-two group, commutators are bilinear in the abelian coordinates. The central coordinates \(a,B\) contribute nothing. Writing the action induced on (6.4) as the matrix \(M\), we consequently obtain
\[
[\phi(u),\phi(v)]=[u,v]^{\det M}.
\tag{6.10}
\]
The element \([u,v]\) has infinite procyclic order in \(E\). For every \(n\), map \(u,v\) to the two standard elementary generators of the finite Heisenberg group \(\operatorname{UT}_3(\mathbb Z/n\mathbb Z)\), and map \(a,B\) to the identity. All the imposed relations hold, while \([u,v]\) maps to the central generator of exact order \(n\). Thus its profinite exponent is detected modulo every \(n\).

Comparing (6.9) and (6.10) proves the unconditional identity
\[
\boxed{\det\rho_3(h)=\lambda(h)\qquad(h\in H).}
\tag{6.11}
\]
This proof used the original profinite relations only through the boundary formula. It used no pentagon relation.

## 7. Why the natural quadratic characters from this representation give no required character

Fix an odd prime \(p\equiv2\pmod3\); this includes every prime in the assignment. Reduction of (6.7) gives
\[
\rho_{3,p}:H\longrightarrow\operatorname{GL}_2(\mathbb F_p).
\]
The polynomial \(X^2+X+1\) is irreducible over \(\mathbb F_p\). Indeed, a root would be a nonidentity cube root of unity in a group of order \(p-1\), whereas \(3\nmid p-1\). Therefore
\[
\mathbb F_p[A]\simeq\mathbb F_{p^2}.
\]
Every matrix commuting with \(A\) is in this field: \(b,Ab\) is a basis, so a commuting matrix is determined by its value on \(b\), which is exactly multiplication by a field element. Its invertible elements form \(\mathbb F_{p^2}^{\times}\), and its determinant is the field norm.

For \(h\in H_1\), equations (6.8) and (6.11) therefore give
\[
\rho_{3,p}(h)\in
T^1=\{t\in\mathbb F_{p^2}^{\times}:t^{p+1}=1\}.
\tag{7.1}
\]
The usual quadratic character on \(\mathbb F_{p^2}^{\times}\) is trivial on \(T^1\), because this cyclic subgroup is generated by a \((p-1)\)-st power and \(p-1\) is even. Hence applying this ambient quadratic character cannot give the desired nonzero restriction to \(H_1\).

There is a stronger conclusion that also deals with characters of the actual image group. Set \(J=\rho_{3,p}(H)\) and \(J_1=\rho_{3,p}(H_1)\). Every homomorphism
\[
\eta:J\longrightarrow\mathbb F_2
\tag{7.2}
\]
vanishes on \(J_1\). Here is a proof that does not assume \(J\) is the full normalizer.

Choose a Galois element \(s\) whose cyclotomic coordinate is \(1\pmod3\) and a generator of \(\mathbb F_p^{\times}\) modulo \(p\). Such an element exists by cyclotomic surjectivity and the Chinese remainder theorem. Its matrix is multiplication by some \(t\in\mathbb F_{p^2}^{\times}\), with norm a generator of \(\mathbb F_p^{\times}\). Let \(c\) be complex conjugation, viewed in \(G\subseteq H\). Equation (6.8) shows that conjugation by \(\rho_{3,p}(c)\) acts on the field \(\mathbb F_p[A]\) by its nontrivial automorphism, namely \(t\mapsto t^p\). Consequently
\[
[\rho_{3,p}(c),\rho_{3,p}(s)]=t^{p-1}\in J_1.
\tag{7.3}
\]
Take a generator \(w\) of \(\mathbb F_{p^2}^{\times}\), and write \(t=w^k\). The norm condition gives \(\gcd(k,p-1)=1\), so \(k\) is odd. Since \(w^{p-1}\) generates \(T^1\), the element in (7.3) has the full two-primary order of \(T^1\). Thus its cyclic subgroup contains the entire Sylow two-subgroup of \(J_1\). Every character (7.2) kills (7.3), since it is a commutator, and it kills every odd-order element. It therefore kills all of \(J_1\), as asserted.

In particular, every continuous character of \(H\) that factors through \(\rho_{3,p}\) and vanishes on \(G\) is zero: it vanishes on \(H_1\) by the preceding argument and on \(G\) by assumption, and (4.1) covers all of \(H\). This is an exact obstruction for this representation, not a claim about every possible representation of \(H\).

## 8. An explicit finite pair satisfying the local relations but not lifting with lambda one

The same representation supplies a concrete demonstration of why unconstrained finite-level lifting cannot be used.

Let
\[
Q_p=(\mathbb F_p)^2\rtimes_A C_3,
\qquad x=(0,1),\qquad y=(b,1),
\tag{8.1}
\]
where \(b=(1,0)\), \(c=Ab=(0,1)\), and \(p\equiv2\pmod3\). The order is \(3p^2\). The image of the derived subgroup of \(F\) is the whole translation subgroup because \(A-I\) is invertible modulo \(p\).

The substitutions \(\theta:(x,y)\mapsto(y,x)\) and \(\tau:(x,y)\mapsto(y,z)\) induce automorphisms of \(Q_p\). Their actions on translations are explicitly
\[
\theta(b)=-b,\quad\theta(c)=-c,
\qquad
\tau(b)=c,\quad\tau(c)=-b-c.
\tag{8.2}
\]
Thus \(\theta|_T=-I\) and \(\tau|_T=A\). These are statements about these substitutions; no assertion that these two matrices themselves form an \(S_3\)-representation is needed.

For every profinite word \(f\in F'\) whose image in \(Q_p\) is a translation \(t\), equation (8.2) gives
\[
f(y,x)+f(x,y)=-t+t=0,
\]
\[
f(z,x)+f(y,z)+f(x,y)=(A^2+A+I)t=0.
\tag{8.3}
\]
The additive notation is justified because all these evaluated values lie in the abelian translation subgroup. Hence every such \(t\) satisfies the two-cycle and the three-cycle locally at \(\lambda=1\).

The local endomorphism fixes \(x\) and sends
\[
y\longmapsto t^{-1}yt=(b+(A-I)t,1).
\]
Its action on translations is the commuting linear map taking \(b\) to
\[
v=b+(A-I)t.
\tag{8.4}
\]
Every nonzero \(v\) gives an automorphism because the field \(\mathbb F_p[A]\) acts simply transitively on nonzero images of the cyclic vector \(b\). Thus the local equations allow every scalar in \(\mathbb F_{p^2}^{\times}\). The determinant identity (6.11) restricts all genuine images from \(H_1\) to its norm-one subgroup.

For a fully explicit instance take \(p=5\), so
\[
A=\begin{pmatrix}0&4\\1&4\end{pmatrix},
\qquad
t=(1,3),\qquad
(A-I)t=(1,0).
\]
Then \(v=2b\), so the induced translation matrix is \(2I\). A word in the required positive-commutator convention evaluating to this \(t\) is
\[
\boxed{f=[x,y]^2\bigl(x[x,y]x^{-1}\bigr)^2.}
\tag{8.5}
\]
Indeed,
\[
[x,y]=(A-I)b=(4,1),\qquad
x[x,y]x^{-1}=A(4,1)=(4,3),
\]
and twice the sum of these two vectors is \((1,3)\) modulo five. Equations (8.3) prove both local relations. The map \((v,k)\mapsto(2v,k)\) is the resulting automorphism of the group of order 75.

Nevertheless its determinant on translations is \(4\pmod5\). The determinant identity (6.11) proves that no element of \(H_1\) can induce this map. More generally no element of \(H\) with \(\lambda\equiv1\pmod5\) can induce it.

This statement concerns lifting with the specified cyclotomic condition. It does not identify this pair with a fake shadow in every convention in the literature: some finite braid shadow conventions remember only a smaller modulus of \(\lambda\), which can permit a lift having a different value modulo five. No equivalence between those conventions is assumed here.

The original program `VOL_I_A_TOWER_blind_quadratic_reproof.py` independently checks the finite calculation, including the homomorphism property on all 75 squared ordered pairs. Its output was:

```text
group order: 75
positive-commutator word f: (1, 3, 0)
two-cycle: (0, 0, 0)
three-cycle at lambda=1: (0, 0, 0)
induced translation matrix: 2*I
determinant modulo 5: 4
automorphism verified on all group elements and products
full H_1 lifting is ruled out by the proved determinant identity
```

The mathematical nonlifting assertion follows from the preceding algebraic proof, not from the computation alone.

## 9. What has and has not been established

The proved statements in this record are:

1. The explicit third-boundary formula (2.3).
2. Compactness and countable basing of \(H\), with the upper bound (3.1).
3. The universal quotient and all character/product morphisms (3.2)–(3.6).
4. The exact quotient comparison (4.2), proving that every quotient killing \(P\) is already an image of \(H_1\).
5. The elementary infinitude of the specified prime set and its explicit reindexing relation.
6. The rank-two representation (6.7), its deck relation (6.8), and determinant identity (6.11).
7. Vanishing on \(H_1\) of every quadratic character of the actual finite image of this representation.
8. The explicit order-75 local example and its obstruction to lifting with cyclotomic coordinate one.

The unresolved mathematical task is to prove that the quotient \(E_P\) in (3.2) has infinitely many independent continuous characters. None of the results above supplies a nonzero character in \(V_P\), establishes the effect of the pentagon on an independently constructed nontrivial character, or supplies compatible profinite elements realizing arbitrary finite collections of character values. The local example proves a genuine restriction on one lifting strategy, while leaving the original theorem undecided.

The initial literature avenue through finite groups \(\mathrm{GT}(\mathrm{PSL}_2(\mathbb F_q))\) gave no usable profinite lifting theorem. Likewise the cyclic-cover calculation gives actual morphisms from \(H\), but its quadratic characters have just been proved insufficient. No surjection from \(H\) to a finite approximation group is inferred merely from the existence of that finite approximation.

## 10. Opened external locators and their exact use

### Inputs used in the proofs

- **David Harbater and Leila Schneps, “Fundamental groups of moduli and the Grothendieck–Teichmüller group.”** Opened author PDF: <https://webusers.imj-prg.fr/~leila.schneps/HS.pdf>. The author-PDF pages 2–4, Sections 0.1–0.2, give the defining two-cycle and three-cycle in the same convention, the standard embedding \(G_{\mathbb Q}\hookrightarrow\widehat{\mathrm{GT}}\), and identification of its exponent with the cyclotomic character. Used only for this established embedding and coordinate identification. Browser locator: `turn249883164view0`, especially lines 47–71, 105–114, and 153–176.
- **Keith Conrad, “Cyclotomic Extensions,” Theorem 2.5.** Opened author PDF: <https://kconrad.math.uconn.edu/blurbs/galoistheory/cyclotomic.pdf>, page 4. The theorem proves \(\operatorname{Gal}(\mathbb Q(\mu_n)/\mathbb Q)\simeq(\mathbb Z/n\mathbb Z)^\times\). Passing to the inverse limit by compactness supplies the surjectivity used in Sections 4 and 7. Browser locator: `turn882330391view0`, lines 219–293. This is a complete author-written exposition of the elementary input, not an assertion taken from a search snippet.

### Background checked but not used to establish a missing lift

- **Pierre Guillot, “An elementary approach to dessins d’enfants and the Grothendieck–Teichmüller group,”** L'Enseignement Mathématique 60 (2014), 293–375. Opened PDF: <https://ems.press/content/serial-article-files/44274>. Lemma 5.19, Proposition 5.20, and Theorem 5.21 identify the outer-automorphism formulation and its Galois action. Browser locator: `turn934152353view2`, with the end-of-paper passage also returned as `turn771647058view2`.
- **Pierre Guillot, “The Grothendieck–Teichmüller group of PSL(2,q).”** Opened PDF: <https://arxiv.org/pdf/1604.04415>. Theorem 1.1 concerns finite approximation groups. It was examined as a possible route; no statement in this record treats it as a surjectivity result from the full profinite group. Browser locator: `turn934152353view1`.
- **Pierre Guillot, “The Grothendieck–Teichmüller group of a finite group and G-dessins d’enfants.”** Opened PDF: <https://arxiv.org/pdf/1407.3112>. Consulted for the finite-group construction. Browser locator: `turn771647058view0`.
- **Vasily A. Dolgushev and Jacob J. Guynee, “GT-shadows for the gentle version of the Grothendieck–Teichmueller group,”** arXiv:2401.06870v2. Opened PDF: <https://arxiv.org/pdf/2401.06870>. Theorem 5.2 and Corollary 5.4, summarized in the introduction on pages 3–4, describe an inverse-limit reconstruction and a criterion requiring lifts through every refinement. No unrestricted transition surjectivity is taken from this paper. Browser locator: `turn928828130view0`, lines 204–228.
- **William Yun Chen and Pierre Deligne, “Arithmetic monodromy actions on pro-metabelian fundamental groups of once-punctured elliptic curves,”** arXiv:1710.05532v1. Opened PDF: <https://arxiv.org/pdf/1710.05532>. Consulted as background for the metabelian approach; no lifting statement for the group \(H\) in this assignment is taken from it. Browser locator: `turn808250513view0`.

The algebra in Sections 2, 3, 5–8 was worked out independently in this run. No proof of the target full profinite theorem was read or used.

## 11. Further proved reduction: a canonical projection to Galois-vanishing characters

This section records a further independent deduction after the initial checkpoint. It uses only the elementary quadratic case of cyclotomic containment, proved here, rather than assuming an identification of the whole abelianization of \(G_{\mathbb Q}\).

### 11.1 Every quadratic character of G_Q is cyclotomic

For an odd prime \(\ell\), let \(\varepsilon\) be the quadratic character of \(\mathbb F_\ell\), with \(\varepsilon(0)=0\), choose \(\zeta=\zeta_\ell\), and put
\[
\tau_\ell=\sum_{a\in\mathbb F_\ell}\varepsilon(a)\zeta^a.
\]
Complex conjugation gives \(\overline\tau_\ell=\varepsilon(-1)\tau_\ell\). Also
\[
\begin{aligned}
\tau_\ell\overline\tau_\ell
&=\sum_{b\ne0}\sum_t\varepsilon(t)\zeta^{b(t-1)}\\
&=(\ell-1)\varepsilon(1)-\sum_{t\ne1}\varepsilon(t)=\ell.
\end{aligned}
\]
In the first line set \(a=tb\), and use \(\varepsilon(b)^2=1\). In the second, the sum over \(b\ne0\) is \(\ell-1\) for \(t=1\) and \(-1\) otherwise, while the sum of a nontrivial multiplicative character is zero. It follows that
\[
\tau_\ell^2=\varepsilon(-1)\ell.
\]
Together with
\[
\sqrt{-1}=\zeta_4,\qquad
\sqrt2=\zeta_8+\zeta_8^{-1},
\]
these identities put \(\sqrt d\), for every squarefree integer \(d\), in a cyclotomic field. Every nonzero continuous character \(G_{\mathbb Q}\to\mathbb F_2\) cuts out a quadratic extension: its kernel has index two, and a degree-two extension of \(\mathbb Q\) is \(\mathbb Q(\sqrt d)\) for some squarefree \(d\). Thus each such character factors through a finite cyclotomic extension. Cyclotomic surjectivity makes the resulting character of \(\widehat{\mathbb Z}^{\times}\) unique.

### 11.2 The explicit character-space splitting

Write
\[
X_H=\operatorname{Hom}_{\mathrm{cont}}(H,\mathbb F_2),
\qquad X_{\mathrm{cyc}}=\operatorname{Hom}_{\mathrm{cont}}(\widehat{\mathbb Z}^{\times},\mathbb F_2).
\]
For each \(\chi\in X_H\), let \(\eta_\chi\in X_{\mathrm{cyc}}\) be the unique character satisfying
\[
\chi|_G=\eta_\chi\circ\lambda|_G.
\]
Define
\[
\mathcal P_G(\chi)=\chi-\eta_\chi\circ\lambda.
\tag{11.1}
\]
This is a well-defined linear map with image \(V_G\), kernel \(\lambda^*X_{\mathrm{cyc}}\), and \(\mathcal P_G|_{V_G}=\operatorname{id}\). The inverse maps in the resulting direct-sum identification are explicit:
\[
X_{\mathrm{cyc}}\oplus V_G\longrightarrow X_H,
\quad(\eta,\theta)\longmapsto\eta\circ\lambda+\theta,
\]
\[
X_H\longrightarrow X_{\mathrm{cyc}}\oplus V_G,
\quad\chi\longmapsto(\eta_\chi,\mathcal P_G(\chi)).
\tag{11.2}
\]
In particular \(\mathcal P_G(\chi)|_{H_1}=\chi|_{H_1}\). Equations (11.1)–(11.2) rigorously perform the subtraction of the Galois quadratic character. They leave two actual mathematical tasks: producing nonzero restrictions to \(H_1\), and establishing vanishing on \(P\) for the resulting characters. The subtraction itself proves neither task.

## 12. Further proved reduction: actual finite images are stable images

This section makes the compatibility requirement precise directly from the statement.

Let \(F_n\) be the intersection of the kernels of all homomorphisms from \(F\) to finite groups of order at most \(n\). This is an open fully invariant subgroup. Set \(E_n=F/F_n\), let \(e_n\) be its exponent, and choose
\[
a_n=\operatorname{lcm}(2e_n,n!).
\]
The \(F_n\) form a decreasing cofinal sequence of open neighborhoods, and \(a_n\mid a_{n+1}\) with \(n!\mid a_n\).

Define the finite set \(S_n\) of pairs
\[
(\bar\lambda,\bar f)\in(\mathbb Z/a_n\mathbb Z)^\times\times E_n'
\]
by checking the two-cycle, three-cycle, and automorphism conditions in \(E_n\). The value of \(d=(\bar\lambda-1)/2\) modulo \(e_n\) is well-defined because \(2e_n\mid a_n\). All substitutions descend because \(F_n\) is fully invariant. Every choice of generator images in \(E_n\) defines an endomorphism of \(E_n\): lift the images to \(F\), apply freeness there, and use full invariance. Reduction gives maps \(S_m\to S_n\) for \(m\ge n\); surjectivity of the local endomorphism at the larger level implies surjectivity at the smaller level.

There is a canonical homeomorphism of sets
\[
H\simeq\varprojlim_n S_n.
\tag{12.1}
\]
The forward map is residue evaluation. Conversely a compatible sequence gives a unique profinite unit \(\lambda\) and a unique \(f\in F'\). Membership in \(F'\) follows because the derived subgroups of finite quotients are exactly the images of \(F'\), and compactness produces compatible lifts. The equations hold in \(F\) because they hold in every cofinal finite quotient. The resulting endomorphism is onto every \(E_n\), hence onto \(F\), and then an automorphism by the argument of Section 3. This constructs the inverse of (12.1).

Let \(H_n\) be the actual residue image of \(H\) in \(S_n\). The precise formula is
\[
\boxed{H_n=\bigcap_{m\ge n}\operatorname{im}(S_m\longrightarrow S_n).}
\tag{12.2}
\]
The forward inclusion is immediate. For the reverse inclusion, fix a residue belonging to every image and consider, for each \(m\ge n\), its finite nonempty set of lifts in \(S_m\). These sets have an inverse-limit point: any finite collection of compatibility constraints is satisfied by a lift at the largest index involved, so compactness of their product applies. Equation (12.1) then gives the required element of \(H\). The descending sequence of images in (12.2) stabilizes, since \(S_n\) is finite, but this proof gives no usable uniform stabilization stage.

The actual images \(H_n\) are finite groups under the multiplication inherited from \(H\). This multiplication depends only on the residues: for composition, the second coordinate is
\[
f_{12}=f_1\,\phi_1(f_2),
\]
and full invariance of \(F_n\) makes its residue well-defined. Write \(P_n\) for the actual image of \(P\) in \(H_n\), and set
\[
W_n=\{\eta\in\operatorname{Hom}(H_n,\mathbb F_2):\eta(P_n)=0\}.
\]
The quotient maps \(H_{n+1}\twoheadrightarrow H_n\) give injective pullback maps between the \(W_n\). Every continuous character of \(H\) factors through some \(H_n\), since its open kernel contains a finite-residue neighborhood of the identity. Consequently there are exact identities
\[
V_P=\bigcup_n W_n
\quad\text{under pullback},\qquad
\dim_{\mathbb F_2}V_P=\sup_n\dim_{\mathbb F_2}W_n.
\tag{12.3}
\]
These identities locate the missing lower bound in actual stable images. Replacing \(H_n\) in (12.3) by the larger raw candidate set \(S_n\), or replacing \(P_n\) by a finite pentagon approximation without proving the relevant image equality, is not justified by (12.1). The order-75 construction in Section 8 exhibits concretely the need to retain the full cyclotomic condition while lifting.

**Status after these additional deductions:** no nonzero member of \(V_P\), and no infinite family of such members, has been produced. The full assigned theorem remains undecided by this independent work.

## 13. A third direct calculation: the elementary dihedral quadratic character

This section carries out another candidate construction and determines its value exactly on all of \(H\).

### 13.1 The class-two coefficient forced by the three-cycle

In the free class-two quotient of \(F\), put \(c=[x,y]\). Its commutator subgroup is the infinite procyclic central subgroup generated by \(c\). Thus the image of \(f\in F'\) is \(c^a\) for a unique \(a\in\widehat{\mathbb Z}\). The substitutions in the three-cycle all have the same commutator:
\[
[z,x]=[y,z]=[x,y]=c.
\]
Consequently that relation becomes
\[
c^{3a}z^dy^dx^d=1.
\]
For positive commutators the class-two power formula is
\[
(xy)^n=x^ny^n c^{-n(n-1)/2}.
\]
It holds for integer \(n\) by multiplication and then for profinite \(n\) by continuity. Applying it at \(n=-d\) gives
\[
z^dy^dx^d=c^{-d(d+1)/2}.
\]
Infinite procyclic order of \(c\), detected in finite Heisenberg quotients, now gives
\[
3a=\frac{d(d+1)}2,
\qquad
\boxed{24a=\lambda^2-1.}
\tag{13.1}
\]
Multiplication by 24 on \(\widehat{\mathbb Z}\) is injective. Also \(\lambda^2-1\) lies in \(24\widehat{\mathbb Z}\): a 2-adic unit has square one modulo eight, and a 3-adic unit has square one modulo three. Hence (13.1) determines the coefficient uniquely as \((\lambda^2-1)/24\). This coefficient is already determined without the pentagon.

### 13.2 The dihedral cocycle and its parity

Let
\[
\mathcal D=\widehat{\mathbb Z}\rtimes C_2
=\langle r,s\mid s^2=1,\ srs=r^{-1}\rangle
\]
in the profinite sense, with \(r\) generating the infinite procyclic factor. The explicit continuous homomorphism \(F\to\mathcal D\) sends \(x\mapsto r\), \(y\mapsto s\). Its commutator image is \(\langle r^2\rangle\). There is therefore a unique \(\kappa(h)\in\widehat{\mathbb Z}\) satisfying
\[
f_h(r,s)=r^{2\kappa(h)}.
\tag{13.2}
\]
The given automorphism sends the dihedral generators to
\[
r\longmapsto r^{\lambda(h)},\qquad
s\longmapsto r^{-4\kappa(h)}s.
\]
These formulas preserve the dihedral relations and define an automorphism because \(\lambda(h)\) is a unit. For the composition convention of the assignment,
\[
f_{hk}=f_h\,\phi_h(f_k),
\]
so evaluation on rotations proves the exact cocycle equation
\[
\kappa(hk)=\kappa(h)+\lambda(h)\kappa(k).
\tag{13.3}
\]
Modulo two every profinite unit acts as one, making \(\kappa\bmod2\) a continuous \(\mathbb F_2\)-character of \(H\).

Now reduce \(\mathcal D\) by \(r^4=1\), obtaining the dihedral group of order eight. It has nilpotency class two and \([r,s]=r^2\). The class-two calculation therefore says
\[
r^{2\kappa(h)}=f_h(r,s)=[r,s]^a=r^{2a},
\]
whence
\[
\boxed{\kappa(h)\equiv a\equiv\frac{\lambda(h)^2-1}{8}\pmod2.}
\tag{13.4}
\]
The second congruence follows from (13.1), since division by the odd number three does not change parity. The right side is a character of \(\widehat{\mathbb Z}^{\times}\): for odd units \(u,v\),
\[
\frac{u^2v^2-1}{8}
=v^2\frac{u^2-1}{8}+\frac{v^2-1}{8}
\equiv\frac{u^2-1}{8}+\frac{v^2-1}{8}\pmod2.
\]
It is also the quadratic character on \(\sqrt2=\zeta_8+\zeta_8^{-1}\): the residues \(1,7\pmod8\) fix \(\sqrt2\), while \(3,5\pmod8\) negate it.

Thus applying the Galois-normalization map (11.1) to \(\kappa\bmod2\) gives the zero character on all of \(H\). The formula proves the failure of this particular character construction exactly, including its morphism and its correction term. It gives no conclusion about other characters of \(H\).

## 14. A full-H candidate character from the conductor-twelve cover

The next construction reaches an actual family of continuous characters on \(H\), and then on \(H\) vanishing on \(G\). Their nonvanishing, their vanishing on \(P\), and their independence are not proved. The construction therefore provides candidates, not a proof of the assigned theorem.

### 14.1 The cover and its compact homology

Define
\[
\epsilon_{12}:F\twoheadrightarrow C_{12},\qquad
x\longmapsto1,\quad y\longmapsto1,
\qquad K_{12}=\ker\epsilon_{12}.
\]
This is the profinite completion of the connected degree-twelve cover of a three-holed sphere determined by the same homomorphism from its discrete free fundamental group. The boundary monodromies have orders \(12,12,6\), so the covering surface has four boundary circles: one over \(x\), one over \(y\), and two over \(z\). Its Euler characteristic is \(-12\). The equation \(2-2g-4=-12\) gives genus five.

The four boundary elements can be represented by
\[
x^{12},\qquad y^{12},\qquad z^6,\qquad xz^6x^{-1}.
\tag{14.1}
\]
Let \(L\) be their closed normal closure in \(K_{12}\), and put
\[
T_{12}=\bigl(K_{12}/L\bigr)^{\mathrm{ab}}
\simeq\widehat{\mathbb Z}^{10}.
\tag{14.2}
\]
Here the map is the abelianization of the fundamental group of the closed genus-five surface obtained by attaching disks to those four boundary circles. All group morphisms are the covering inclusion, the specified quotient by the elements (14.1), and abelianization.

Every element of \(H\) preserves \(K_{12}\), because \(\epsilon_{12}\phi=\lambda\epsilon_{12}\). The boundary formula (2.3) shows that it permutes the two conjugacy classes over \(z\) and takes each of the four boundary classes to the \(\lambda\)-th power of the appropriate boundary class. To see the claim about the two classes precisely, the two cosets are indexed by \(C_{12}/\langle-2\rangle=C_2\). The conjugator in (2.3) and multiplication by the odd unit \(\lambda\) induce a permutation of these two cosets. Multiplication of any resulting conjugator by a suitable power of \(z\) puts it into the chosen \(K_{12}\)-coset without changing its action on \(z^6\). Therefore \(L\) is preserved.

The action induces a continuous representation on (14.2). Its alternating intersection pairing has multiplier \(\lambda\). This follows by the same algebraic argument as Section 6.3 in any genus: choose a surface presentation with boundary product equal to \(\prod_{i=1}^g[u_i,v_i]\); pass to the class-two quotient making every boundary central; and compare the image of this product with its \(\lambda\)-th power. Permuting central boundary factors makes no difference. Bilinearity of commutators gives preservation, with multiplier \(\lambda\), of the corresponding alternating form. Each coefficient can be detected in finite class-two quotients, so the equality holds over \(\widehat{\mathbb Z}\).

Let \(D\) be the deck transformation induced by conjugation by \(x\). Since \(x^{12}\) acts trivially after abelianization, \(D^{12}=1\). Its interaction with the representation is
\[
\rho_{12}(h)D\rho_{12}(h)^{-1}=D^{\lambda(h)}.
\tag{14.3}
\]

### 14.2 The primitive summand has dimension four

Fix \(p\equiv5\pmod {12}\). The group algebra \(R=\mathbb F_p[C_{12}]\) is semisimple, since \(p\nmid12\). The chain complex of the cyclic cover of the two-circle spine of the three-holed sphere has
\[
C_1=R^2,\qquad C_0=R,
\qquad \partial(a,b)=(t-1)(a+b).
\tag{14.4}
\]
At a primitive twelfth root \(\zeta\), \(t-1\) is invertible, so the first homology is the one-dimensional eigenspace spanned by \((1,-1)\). Filling the boundary circles does not alter this eigenspace. The cycles over \(x\) and \(y\) contain the factor \(1+t+\cdots+t^{11}\), which is zero at \(\zeta\). A cycle over \(z\) contains the factor
\[
1+t^{-2}+t^{-4}+t^{-6}+t^{-8}+t^{-10},
\]
which is also zero at \(\zeta\), because \(\zeta^{-2}\) has order six. Its deck translate has the same vanishing factor.

It follows directly from (14.4) that the primitive twelfth-character summand
\[
V_p\subseteq T_{12}\otimes\mathbb F_p
\]
has dimension four, with one line for each of the exponents \(1,5,7,11\) over a splitting field. It is preserved by \(H\), since multiplication by \(\lambda\) permutes the primitive exponents. The intersection pairing restricts nondegenerately to \(V_p\): deck invariance pairs an eigenvalue only with its inverse, and the set of primitive twelfth roots is closed under inversion.

For \(p\equiv5\pmod {12}\), Frobenius has exactly the two orbits
\[
\{1,5\},\qquad\{7,11\},
\tag{14.5}
\]
while inversion interchanges them. Put \(k=\mathbb F_{p^2}\), choose a primitive twelfth root \(\zeta\in k\), and identify the two irreducible summands with \(k\) and its dual. In these coordinates,
\[
V_p=k\oplus k,\qquad
D(u,v)=(\zeta u,\zeta^{-1}v),
\]
\[
\langle(u,v),(u',v')\rangle
=\operatorname{Tr}_{k/\mathbb F_p}(uv'-vu').
\tag{14.6}
\]
Such coordinates exist because a nondegenerate deck-invariant pairing identifies the inverse eigensummand with the dual of the first, and the field trace identifies \(k\) with its \(\mathbb F_p\)-linear dual. Fix these coordinates once for each prime.

### 14.3 The finite normalizer and its character

Let \(J_p\) be the subgroup of \(\operatorname{GSp}(V_p)\) consisting of matrices \(B\) with
\[
BDB^{-1}=D^e\quad\text{for some }e\in(\mathbb Z/12\mathbb Z)^\times.
\]
The actual representation of \(H\) takes values in \(J_p\), by (14.3) and the multiplier calculation. The group \(J_p\) is generated by
\[
T(a,\mu):(u,v)\longmapsto(au,\mu a^{-1}v),
\qquad a\in k^\times,\quad\mu\in\mathbb F_p^\times,
\]
\[
F:(u,v)\longmapsto(u^p,v^p),\qquad
S:(u,v)\longmapsto(v,-u).
\tag{14.7}
\]
The multipliers are \(\mu,1,1\), respectively. Conjugation by \(F\) acts on \(D\) by exponent five; conjugation by \(S\) acts by exponent minus one. These generate \((\mathbb Z/12\mathbb Z)^\times\). A matrix commuting with \(D\) preserves its two irreducible summands, acts on each by a field scalar, and the multiplier condition forces the form \(T(a,\mu)\). Thus every element of \(J_p\) has a unique expression
\[
T(a,\mu)F^eS^f,\qquad e,f\in\{0,1\}.
\tag{14.8}
\]

Write \(\ell_k:k^\times\to\mathbb F_2\) for the quadratic character, with zero on squares. Define
\[
\Psi_p\bigl(T(a,\mu)F^eS^f\bigr)=\ell_k(a).
\tag{14.9}
\]
This is a genuine group homomorphism. All relations needed for checking it are explicit:
\[
FT(a,\mu)F^{-1}=T(a^p,\mu),
\]
\[
ST(a,\mu)S^{-1}=T(\mu a^{-1},\mu),
\]
\[
F^2=1,\qquad S^2=T(-1,1),\qquad FS=SF.
\tag{14.10}
\]
Quadratic characters are invariant under Frobenius. Every element of \(\mathbb F_p^\times\) is a square in \(k^\times\), so \(\ell_k(\mu a^{-1})=\ell_k(a)\). Also \(-1\) is a square in \(k\). Hence (14.9) respects every relation in (14.10) as well as multiplication in the scalar subgroup.

Composing the actual representation with (14.9) constructs a continuous character
\[
\psi_p:H\longrightarrow J_p\overset{\Psi_p}{\longrightarrow}\mathbb F_2.
\tag{14.11}
\]
Applying the proved projection (11.1) gives another actual continuous character
\[
\vartheta_p^G=\mathcal P_G(\psi_p),\qquad
\vartheta_p^G|_G=0,
\qquad
\vartheta_p^G|_{H_1}=\psi_p|_{H_1}.
\tag{14.12}
\]
The correction character of \(\widehat{\mathbb Z}^{\times}\) can be defined explicitly by
\[
\eta_p(u)=\psi_p(\iota(\sigma)),
\quad \chi_{\mathrm{cyc}}(\sigma)=u.
\]
This is independent of the chosen \(\sigma\) by Section 11.1, is continuous because the cyclotomic map is a quotient map of compact groups, and is the unique character making (14.12) vanish on \(G\).

### 14.4 Exact computational check and exact remaining gaps

The original program `VOL_I_A_TOWER_blind_quadratic_reproof_normalizer.py` verifies (14.9) on the entire normalizer at \(p=5\). It uses \(k=\mathbb F_5[\sqrt3]\), enumerates all \(4(p^2-1)(p-1)=384\) matrices in (14.8), and checks every ordered pair. Its output was:

```text
prime: 5
normalizer order: 384
character homomorphism checked on all ordered pairs
nonzero character values in the algebraic normalizer: 192
No claim is made that these elements lift to H or vanish on P.
```

The algebraic proof (14.10) establishes the character for every specified prime; the finite check only verifies the formula independently at the first prime.

No argument in this record proves that the actual image of \(H_1\) meets the nonzero-character part of \(J_p\). No argument proves \(\vartheta_p^G(P)=0\). No argument proves that the restrictions of distinct \(\vartheta_p^G\) to \(H_1\) are independent. The surjectivity of the character on the larger algebraic normalizer is not a surjectivity statement about the map from \(H\).

**Current status:** the conductor-twelve construction supplies genuine full-profinite candidate characters and an exact explanation for the residue class \(5\pmod {12}\). The three remaining properties just listed are the missing parts of a proof of the assigned theorem. They are not asserted here.

## 15. A concrete involution relevant to the candidate's vanishing

The conductor-twelve cover and an additional involution can be described by exact morphisms. Over \(\mathbb C\), its affine equation is
\[
u^{12}=t(t-1).
\]
Set \(w=2t-1\), choose a fixed \(\alpha\) with \(\alpha^{12}=4\), and set \(X=\alpha u\). The equation becomes
\[
w^2=1+X^{12}. \tag{15.1}
\]
The inverse formulas are \(t=(w+1)/2\) and \(u=X/\alpha\). This is the same cyclic cover as in Section 14: the simple zeros at \(t=0,1\) have monodromy one, and the pole at infinity has monodromy minus two.

The four deleted points on the compact model (15.1) are the two points with \(X=0\) and the two points above \(X=\infty\). The automorphism
\[
r:(X,w)\longmapsto(1/X,w/X^6) \tag{15.2}
\]
extends across those points on the smooth compact curve and exchanges the two pairs. It preserves the punctured curve and satisfies \(r^2=1\). The deck generator and hyperelliptic involution are
\[
D:(X,w)\longmapsto(\zeta X,w),\qquad
\iota:(X,w)\longmapsto(X,-w).
\]
A direct substitution gives
\[
rDr^{-1}=\iota D^{-1}. \tag{15.3}
\]

On compact homology in odd characteristic, \(\iota\) acts as \(-I\). Its quotient is the \(X\)-line, whose compact first homology vanishes; averaging and transfer for the order-two action show that its invariant subspace is zero. Its only possible eigenvalues are \(1,-1\), so it acts as \(-I\). On the primitive twelfth-character summand, \(D^6=-I\) as well. Hence the matrix \(R\) induced by \(r\) on \(V_p\) satisfies
\[
RDR^{-1}=D^5,\qquad R^2=I.
\tag{15.4}
\]
It preserves the intersection form, because a holomorphic curve automorphism preserves orientation. In the normalizer coordinates (14.7), it therefore has the form
\[
R=T(a,1)F,\qquad a^{p+1}=1.
\]
The map \(b\mapsto b/b^p\) from \(k^\times\) onto the norm-one subgroup is onto: its kernel is \(\mathbb F_p^\times\), so its image has size \(p+1\), equal to the size of that subgroup. Choose \(b\) with \(a=b/b^p\). Then
\[
R=T(b,1)F T(b,1)^{-1}. \tag{15.5}
\]

The scalar subgroup corresponding to multiplier one is \(\{T(t,1):t\in k^\times\}\). Its centralizer of \(R\) consists precisely of \(t=t^p\), hence of \(t\in\mathbb F_p^\times\). All these scalars are squares in \(k\). Therefore
\[
\Psi_p\bigl(C_{\{T(t,1)\}}(R)\bigr)=0.
\tag{15.6}
\]
In terms of the actual representation of \(H_1\), the subgroup
\[
\{h\in H_1:\rho_{12,p}(h)R=R\rho_{12,p}(h)\}
\]
has zero \(\psi_p\)-character.

This constructs an exact compatibility target, but establishes no inclusion of \(P\) into that subgroup. In particular, the involution (15.2) does not simply descend to the original three-punctured \(t\)-line: its new \(t\)-coordinate involves \(w/X^6\). The record does not assume that an automorphism of the original profinite free group must respect this additional map, or that the pentagon supplies that respect without a proof. The relation of the \(P\)-action to this involution and the realization of nonzero values by elements of \(H_1\) remain unproved.

## 16. Status at the first completed checkpoint

The strongest new construction is the family (14.11) of actual continuous characters on the full group \(H\), together with the canonical Galois-vanishing versions (14.12). A nonzero value on the algebraic normalizer, or on a finite approximation, has not been lifted to an element of \(H_1\). The defining full pentagon has not been shown to kill these characters. Joint independence has not been established. Thus this work does **not** prove the full theorem and does **not** refute it.

The original statement-only boundary was maintained throughout. All local mathematics and programs in this directory were produced in this run. The proven reductions, actual representations, exact finite calculations, and remaining gaps are retained here so that this attempt can be evaluated on its own merits without importing an existing argument.

## 17. Pentagon compatibility proved using the adelic beta cocycle

This section was obtained after the first checkpoint. It supersedes the earlier statements that pentagon vanishing remains unproved. The actual realization and joint independence problems remain open in this independent reconstruction.

### 17.1 Exact external input and conventions

The external result used here is Ihara's full profinite gamma-factorization theorem for the adelic beta multiplier. It is stated by Ihara in the opening paragraph, page 1, of *On beta and gamma functions associated with the Grothendieck–Teichmüller group. II*, RIMS preprint 1224 (February 1999), subsequently published in *J. reine angew. Math.* 527 (2000), 1–11. The publicly accessible original source was downloaded from

<https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1224.ps.gz>.

Source audit for Ihara, *On beta and gamma functions associated with the Grothendieck–Teichmüller group. II*, *J. reine angew. Math.* 527 (2000), 1–11 (SHA-256): decompressed PostScript, `1a4f582143babccec1f78adc505b585da42118d8e6b51152be345a22ac9e1aef`; PDF reading derivative, `8c792e0815673be87df6662050d15db63cfd38e5d74e6200642db34fd0f83f9a`; text reading derivative, `e3c285036e4389694cdee9d1cb23fe37fa1b0160989e66a4a32c0c1aadc8115b`. The gamma-factorization statement is on original page 1, opening paragraph; the full profinite group definition is on original page 3, opening paragraph. The source files themselves are excluded from the deliverable.

The exact multiplier convention is also given in Hidekazu Furusho, *Geometric and arithmetic subgroups of the Grothendieck–Teichmüller group*, *Math. Res. Lett.* 10 (2003), 97–108, §2.3, printed page 101 (PDF page 5):

<https://www.math.nagoya-u.ac.jp/~furusho/paper/GTA-mrl.pdf>.

Write
\[
R=\widehat{\mathbb Z}[[\widehat{\mathbb Z}^{,2}]],\qquad
c=[x,y],\qquad X=\bar x,\quad Y=\bar y.
\]
The module \(F'/F''\), with action induced by conjugation, is free cyclic over \(R\), generated by \(c\). If \(h=(\lambda,f)\in P\), then
\[
\phi_h(c)=B'_h(X,Y)c,\qquad
B'_h=\frac{X^\lambda-1}{X-1}\frac{Y^\lambda-1}{Y-1}B_h.
\tag{17.1}
\]
Ihara's theorem states that, on all finite-order characters, \(B_h\) factors as
\[
B_h(s,t)=\Gamma_h(s)\Gamma_h(t)\Gamma_h(s+t)^{-1}.
\tag{17.2}
\]
The gamma values lie in the product of Witt rings of algebraic closures of finite fields. In particular, evaluation on roots of order prime to \(p\), followed by reduction modulo \(p\), gives a multiplicative cocycle. We use only that cocycle consequence, and construct its finite cyclic splitting explicitly below. No claim about a pro-unipotent or merely pro-\(p\) version is substituted for the full profinite theorem.

For completeness, the PB4 pentagon in the assigned statement implies the five-cycle form used in these sources by the following explicit conversion. In \(PB_4\), put
\[
B=A_{12}A_{13}A_{23},\qquad D=A_{23}A_{24}A_{34}.
\]
The element \(B\) is central in the three-strand subgroup on strands 1,2,3; \(D\) is central in the three-strand subgroup on strands 2,3,4. Also \(A_{12}\) and \(A_{34}\) commute. Whenever \(t\) commutes with both \(u,v\) and \(f\in F'\),
\[
f(ut^r,vt^s)=f(u,v).
\tag{17.3}
\]
Indeed, the two homomorphisms from \(F\) differ by a central homomorphism through \(F^{ab}\), which is zero on \(F'\). Apply (17.3) to the three terms of the pentagon involving a product of generators. The assigned pentagon becomes
\[
f(A_{23},A_{34})f(B,D)f(A_{12},A_{23})
=f(A_{12},D)f(B,A_{34}).
\]
Taking the indicated inverses with the two-cycle relation and cyclically rotating the product yields
\[
f(A_{12},A_{23})f(A_{34},B)f(D,A_{12})
f(A_{23},A_{34})f(B,D)=1.                 \tag{17.4}
\]
Cap the boundary of the four-punctured disk by a fifth puncture. This gives a homomorphism of pure mapping class groups and hence of their profinite completions. Under this homomorphism,
\[
A_{12}\mapsto x_{12},\quad A_{23}\mapsto x_{23},\quad
A_{34}\mapsto x_{34},\quad B\mapsto x_{45},\quad D\mapsto x_{51}.
\tag{17.5}
\]
The last two equalities follow directly from the curves defining the twists: the curve enclosing 1,2,3 is the same unoriented separating curve as the curve enclosing 4,5, and the curve enclosing 2,3,4 is the same as the curve enclosing 5,1. A positive Dehn twist depends on the orientation of the surface and the curve's annular neighborhood, not on a choice of side. Thus (17.4) maps exactly to the five-cycle equation. Furusho's Remark 1.2, printed page 98, independently records this equivalence with precisely the PB4 equation of the assigned statement.

### 17.2 The actual scalar and its antidiagonal values

For \(h=(1,f)\in H_1\), write \(f=q_h(X,Y)c\) in the additive notation for \(F'/F''\). A direct commutator calculation gives
\[
\phi_h(c)=U_h(X,Y)c,\qquad
U_h(X,Y)=1+(X-1)(Y-1)q_h(X,Y).
\tag{17.6}
\]
To verify the sign, in the metabelian quotient conjugation gives
\(f^{-1}yf=((Y-1)q_hc)y\). Commuting this with \(x\) adds
\((X-1)(Y-1)q_hc\) to \(c\). For \(h\in P_1=P\cap H_1\), (17.1) therefore identifies \(U_h\) with \(B_h\), with no residual power factor.

For every finite field of odd characteristic and every nonzero \(\xi\), the boundary identity proved in Section 1 gives
\[
U_h(\xi,\xi^{-1})=1 \quad(h\in H_1).       \tag{17.7}
\]
Here is a finite-group verification of this specialization. Use the affine group with multiplication
\((a,r)(b,s)=(a+rb,rs)\), and the map
\[
x\mapsto(0,\xi),\qquad y\mapsto(1,\xi^{-1}).
\]
Its commutator subgroup consists of translations. Write the image of \(f\) as \((t,1)\). Then \(z\mapsto(-\xi,1)\) and
\[
\phi_h(z)\mapsto(-\xi+(\xi-1)t,1).
\]
But the exact boundary identity at \(\lambda=1\) says
\(\phi_h(z)=f(z,x)z f(z,x)^{-1}\). Both \(f(z,x)\) and \(z\) map to translations, so they commute. Consequently \((\xi-1)t=0\). For \(\xi\ne1\), this gives \(t=0\), and (17.6) gives (17.7). For \(\xi=1\), equation (17.7) follows directly from (17.6).

Fix \(p\equiv5\pmod {12}\), let \(k=\mathbb F_{p^2}\), and choose a primitive twelfth root \(\zeta\in k\). The explicit evaluation morphism is
\[
R\longrightarrow\mathbb F_p[C_{12}\times C_{12}]
\longrightarrow k,
\qquad X\longmapsto\zeta^a,\quad Y\longmapsto\zeta^b.
\tag{17.8}
\]
Set
\[
b_h(a,b)=U_h(\zeta^a,\zeta^b),\qquad a,b\in C_{12}.
\]
These values belong to \(k^\times\), because \(U_h\) is an automorphism multiplier. For \(h\in P_1\), (17.2) implies
\[
b_h(a,b)b_h(a+b,c)=b_h(b,c)b_h(a,b+c).      \tag{17.9}
\]
Equation (17.6) gives \(b_h(0,a)=b_h(a,0)=1\), and (17.7) gives \(b_h(a,-a)=1\). Since the coefficients after reduction lie in \(\mathbb F_p\),
\[
b_h(pa,pb)=b_h(a,b)^p.                    \tag{17.10}
\]
Using the opposite sign for the finite-order-character parameter in (17.2) composes (17.8) with \((a,b)\mapsto(-a,-b)\), which preserves (17.9) exactly. Thus this sign convention cannot change the needed cocycle identity.

### 17.3 A proved square identity on the cyclic cocycle group

Let \(\mathcal B_p\) be the group of normalized multiplicative cocycles
\(b:C_{12}\times C_{12}\to k^\times\) that satisfy
\(b(a,-a)=1\) and \(b(pa,pb)=b(a,b)^p\). Then
\[
b(1,1)\in(k^\times)^2\quad\text{for every }b\in\mathcal B_p.
\tag{17.11}
\]
We prove the assertion without assuming that a gamma splitting descends to \(k\). Put
\(C=\prod_{j=0}^{11}b(j,1)\), choose \(r\in\overline{\mathbb F}_p^\times\) with \(r^{12}=C\), and define
\[
g(0)=1,\qquad g(j+1)=g(j)r/b(j,1).
\]
Then \(g(12)=1\). The cocycle identity, by induction in its second argument, gives the exact factorization
\[
b(a,b)=g(a)g(b)/g(a+b).
\tag{17.12}
\]
In particular, \(g(-a)=g(a)^{-1}\), and \(g(6)^2=1\).

Define \(\kappa(a)=g(pa)/g(a)^p\). Equations (17.10) and (17.12) show
\(\kappa(a+b)=\kappa(a)\kappa(b)\). Hence \(\kappa(a)=\omega^a\) for some \(\omega^{12}=1\). Since \(p\) is odd,
\[
\omega^6=\kappa(6)=g(6)^{1-p}=1.
\tag{17.13}
\]
Because \(p\equiv5\pmod {12}\), the equations for \(a=1,5,2\) are
\[
g(5)=\omega g(1)^p,\qquad
g(1)=\omega^5g(5)^p,\qquad
g(2)^{p+1}=\omega^{-2}.
\]
They imply
\[
g(1)^{p^2-1}=\omega^{-(p+5)}.
\]
Consequently
\[
b(1,1)^{(p^2-1)/2}
=\frac{g(1)^{p^2-1}}{g(2)^{(p^2-1)/2}}
=\omega^{-(p+5)+(p-1)}
=\omega^{-6}=1.
\]
The cyclic multiplicative group of \(k\) has even order \(p^2-1\), so this is precisely the assertion that \(b(1,1)\) is a square. This proves (17.11).

### 17.4 Identification with the conductor-twelve character and vanishing on P

The inclusion \(F'\subset K_{12}\) induces
\[
F'/F''\longrightarrow K_{12}^{ab}
\longrightarrow T_{12}\otimes\mathbb F_p
\longrightarrow V_p.
\tag{17.14}
\]
On the \(D\)-eigenline with eigenvalue \(\zeta\), the cycle \(c\) is nonzero. In the two-edge chain model of Section 14 its image has coordinates
\((1-\zeta,\zeta-1)\); it therefore spans that one-dimensional eigenline. The boundary cycles vanish on this primitive summand. Thus (17.6) and the explicitly equivariant morphism (17.14) show that the scalar \(a\) in the normalizer coordinate \(T(a,1)\) for \(h\in H_1\) is exactly \(U_h(\zeta,\zeta)\), up to choosing the other Frobenius-conjugate eigenline. Frobenius preserves the quadratic character. Therefore
\[
\psi_p(h)=\ell_k\bigl(U_h(\zeta,\zeta)\bigr)\quad(h\in H_1).
\tag{17.15}
\]
For \(h\in P_1\), (17.9)–(17.11) give
\[
\psi_p(h)=0.                              \tag{17.16}
\]

Now take the actual character \(\vartheta_p^G\) constructed in (14.12). It agrees with \(\psi_p\) on \(H_1\), and vanishes on the standard Galois subgroup \(G\). Every \(h\in P\) has a factorization
\[
h=(h\gamma^{-1})\gamma,
\qquad \gamma\in G,\quad\lambda(\gamma)=\lambda(h),
\qquad h\gamma^{-1}\in P_1,
\]
by the proved cyclotomic surjectivity. Applying the character and (17.16) proves
\[
\boxed{\ \theta_p:=\vartheta_p^G:H\longrightarrow\mathbb F_2
\text{ is continuous and }\theta_p(P)=0\ }
\qquad(p\equiv5\pmod {12}).                \tag{17.17}
\]
This is an unconditional construction of characters with the required vanishing property. It includes the zero character as a possibility: nontriviality on \(H_1\), and independence of these characters, have not been established. The missing part of the assigned theorem has now been reduced to actual realization of independent nonsquare multipliers by full profinite elements of \(H_1\).

## 18. Exact metabelian realization, unrestricted lifting, and the remaining defect

This section carries the realization calculation through the entire free metabelian profinite quotient, rather than only one finite approximation. It also gives actual lifts to automorphisms of \(F\), with a precise statement of what the lift does and does not prove.

### 18.1 A subgroup of automorphisms of the metabelian quotient

Put \(M=F/F''\), and retain \(R\) and \(c\) from Section 17. Define \(\mathcal H_1^{\mathrm{met}}\) to be the subgroup of \(\operatorname{Aut}(M)\) consisting of automorphisms
\[
\alpha_q(x)=x,\qquad \alpha_q(y)=(q c)^{-1}y(qc),\quad q\in R,
\]
for which the two- and three-cycle words are equal to 1 in \(M\). Here \(qc\in M'\) uses the additive \(R\)-module notation. This is an explicitly defined group: the same composition calculation as for \(H\) applies in \(M\). There is an actual continuous homomorphism
\[
r_{\mathrm{met}}:H_1\longrightarrow\mathcal H_1^{\mathrm{met}}
\tag{18.1}
\]
induced by the characteristic quotient \(F\twoheadrightarrow M\). No surjectivity is asserted for (18.1).

Let \(Z=(XY)^{-1}\). The following calculation produces elements of the group just defined. Let \(U\in R^\times\) be invariant under permutations of \(X,Y,Z\), and suppose that
\[
q=(U-1)/((X-1)(Y-1))
\tag{18.2}
\]
is an element of \(R\), supported on components where \(X-1,Y-1,Z-1\) are units. Then \(\alpha_q\) belongs to \(\mathcal H_1^{\mathrm{met}}\).

Indeed, \(\alpha_q\) acts as the identity on \(M^{ab}\) and as multiplication by \(U\) on \(M'\), by (17.6). Both induced maps are automorphisms. The short exact sequence
\(1\to M'\to M\to M^{ab}\to1\) then proves directly that \(\alpha_q\) is injective and surjective. The two-cycle equation is \(q(X,Y)=q(Y,X)\), which follows from symmetry. For the three-cycle, direct commutator identities give
\[
[z,x]=Y^{-1}c,\qquad [y,z]=Zc.
\]
Thus its exponent in \(M'\) is
\[
Y^{-1}q(Z,X)+Zq(Y,Z)+q(X,Y).
\tag{18.3}
\]
On the support, multiply (18.3) by \((X-1)(Y-1)(Z-1)\). The result is \((U-1)\) times
\[
Y^{-1}(Y-1)+Z(X-1)+(Z-1)=ZX-Y^{-1}=0.
\]
Off the support, all three terms are zero because the support is invariant under those permutations. This proves the three-cycle equation exactly in \(M\).

For two such units, composition obeys
\[
q_{UV}=q_U+Uq_V,
\qquad \alpha_{q_U}\alpha_{q_V}=\alpha_{q_{UV}}.
\tag{18.4}
\]
Thus multiplication of the units is precisely the group operation, not just a linear approximation to it.

### 18.2 Fourier components at conductor twelve

Here is an explicit construction of units as in (18.2). The coefficient ring separates into its prime components
\[
R=\prod_\ell R_\ell,\qquad
R_\ell=\mathbb Z_\ell[[\widehat{\mathbb Z}^{,2}]].
\]
For fixed \(p\equiv5\pmod {12}\), write
\(\widehat{\mathbb Z}^{,2}=\mathbb Z_p^{,2}\times A^{(p')}\), where
\(A^{(p')}=\prod_{\ell\ne p}\mathbb Z_\ell^{,2}\). Finite-order characters of \(A^{(p')}\) of order prime to \(p\) give integral Fourier idempotents after adjoining their roots of unity. This assertion can be checked directly in the inverse system: on a finite quotient \(C\) through which a character \(\chi\) factors, use
\[
e_\chi=|C|^{-1}\sum_{g\in C}\chi(g)^{-1}g.
\tag{18.5}
\]
All denominators are units in \(\mathbb Z_p\). Under a refinement \(C'\twoheadrightarrow C\), the idempotent for the inflated character projects to (18.5), because each fiber has \(|\ker(C'\to C)|\) elements. Sums over Frobenius orbits descend to \(\mathbb Z_p\). They therefore define actual idempotents in \(\mathbb Z_p[[A^{(p')}]]\), and hence in \(R_p\). The component of an orbit of degree two is a power-series ring over the unramified quadratic extension \(\mathcal O_p\) of \(\mathbb Z_p\), with the two variables coming from \(\mathbb Z_p^{,2}\).

Use triples of exponents \((a,b,-a-b)\in(C_{12})^3\) to label the characters \((X,Y)\mapsto(\zeta^a,\zeta^b)\). Let \(\Omega\) be the three permutations of
\((1,1,10)\). Frobenius multiplies exponents by five; inversion multiplies them by minus one. The four sets
\[
\Omega,\quad 5\Omega,\quad -\Omega,\quad -5\Omega
\tag{18.6}
\]
are disjoint, each of size three. For example, their multisets of entries are, respectively,
\[
\{1,1,10\},\quad\{5,5,2\},\quad
\{11,11,2\},\quad\{7,7,10\}.
\]
None contains an exponent zero. In particular, \(X-1,Y-1,Z-1\) are units throughout these components, including after adjoining the two pro-\(p\) power-series variables.

For \(a\in k_p^\times=\mathbb F_{p^2}^\times\), let \([a]\in\mathcal O_p^\times\) denote its multiplicative Teichmüller lift. Define a unit \(U_{p,a}\in R_p\) to have the constant values
\[
[a],\quad[a]^p,\quad[a]^{-1},\quad[a]^{-p}
\tag{18.7}
\]
on the four sets of components in (18.6), in the stated order, and value 1 on every other component. Frobenius exchanges the first two sets, and exchanges the last two, so (18.7) descends to \(R_p\). Each set is invariant under permutation of the triple. Hence \(U_{p,a}\) is symmetric in \(X,Y,Z\). Its support satisfies precisely the unit condition needed for (18.2). It also obeys
\[
U_{p,a}(X^{-1},Y^{-1})=U_{p,a}(X,Y)^{-1},
\tag{18.8}
\]
so this construction respects the expected pairing identity as well.

Now define
\[
\mathcal T=\prod_{p\equiv5\,(12)}\mathbb F_{p^2}^\times.
\]
For a tuple \(a=(a_p)_p\), take \(U\in R^\times\) with \(p\)-component \(U_{p,a_p}\) at the specified primes and component 1 elsewhere. Equations (18.2)–(18.4) define a continuous injective homomorphism
\[
\jmath:\mathcal T\hookrightarrow\mathcal H_1^{\mathrm{met}}.
\tag{18.9}
\]
Injectivity follows by evaluating at \((X,Y)=(\zeta,\zeta)\) in each prime component, which recovers \(a_p\). Continuity follows from (18.5) and from the finite dependence of every finite coefficient quotient. Compactness makes (18.9) a closed embedding.

The joint quadratic map on this actual metabelian subgroup is
\[
\mathcal T\longrightarrow\prod_{p\equiv5\,(12)}\mathbb F_2,
\qquad (a_p)_p\longmapsto(\ell_{k_p}(a_p))_p,
\tag{18.10}
\]
and is surjective: at each coordinate choose a square or nonsquare with the specified value. This proves simultaneous realization in \(\mathcal H_1^{\mathrm{met}}\), at the infinite profinite metabelian level.

### 18.3 What the general free-profinite lifting theorem actually supplies

The following primary source was opened and read:

F. M. Bleher, T. Chinburg, A. Lubotzky, *On representations of Gal(\(\overline{\mathbb Q}/\mathbb Q\)), \(\widehat{GT}\) and Aut(\(\widehat F_2\))*, *J. Algebra* 607 (2022), 134–159; arXiv:2004.08860v3, §2, Lemma 2.3 and Corollary 2.4, PDF page 5:

<https://arxiv.org/pdf/2004.08860>.

The corollary states that every automorphism of \(\widehat F_d/N\), for a closed normal subgroup \(N\), lifts to an automorphism of \(\widehat F_d\) preserving \(N\). Its proof uses the profinite Gaschütz generating-tuple lemma. Apply that lemma to \(\widehat F_d\twoheadrightarrow\widehat F_d/N\) and to the generating tuple obtained by applying the given quotient automorphism to the standard generators. A generating lift gives a surjective endomorphism of \(\widehat F_d\), and Hopficity makes it an automorphism. This explains exactly the scope of the theorem.

In the present situation, \(F''\) is characteristic, so there is an actual continuous epimorphism
\[
\operatorname{Aut}(F)\twoheadrightarrow\operatorname{Aut}(M).
\tag{18.11}
\]
The preimage \(\mathcal A_{\mathcal T}\) of \(\jmath(\mathcal T)\) is consequently a closed subgroup of \(\operatorname{Aut}(F)\), and
\[
\mathcal A_{\mathcal T}\twoheadrightarrow\mathcal T
\twoheadrightarrow\prod_{p\equiv5\,(12)}\mathbb F_2
\tag{18.12}
\]
is a continuous epimorphism. Every element of \(\mathcal A_{\mathcal T}\) acts trivially on \(F^{ab}\); its reduction to \(M\) has the required tangential form and satisfies both cycle relations.

The lift in (18.11) need not fix \(x\), need not take \(y\) to a conjugate of \(y\), and need not take \(z\) to a conjugate of \(z\). These are explicit conditions on a lift \(\alpha\):
\[
\alpha(x)=x,\qquad \alpha(y)=f^{-1}yf,\qquad
\alpha(z)=f(z,x)z f(z,x)^{-1},
\tag{18.13}
\]
together with the full two- and three-cycle equations for \(f\). Reduction of (18.13) to \(M\) is provided by the construction. Equality in \(F\) is not supplied by (18.11). This is a precise lifting problem for the homomorphism (18.1), not a consequence of ordinary quotient-automorphism lifting.

For clarity, even a lift that has already been put into the first two forms in (18.13) still has two remaining explicitly defined defect elements
\[
\delta_2(f)=f(y,x)f(x,y),\qquad
\delta_3(f)=f(z,x)f(y,z)f(x,y).
\tag{18.14}
\]
Our metabelian construction makes their images in \(M\) equal to 1, which means \(\delta_2(f),\delta_3(f)\in F''\). It does not make those elements equal to 1 in \(F\). No correction in \(F''\) solving both equations, while preserving the prescribed multiplier values, has been constructed here.

Thus (18.9) and (18.12) are proved surjections and embeddings of fully specified groups. The surjectivity required in the assigned theorem remains the restriction to the genuinely defined subgroup \(H_1\), and is still unresolved in this reconstruction.

## 19. The uncorrected conductor-twelve character already vanishes on Galois

The geometric involution of Section 15 gives a direct proof that the correction \(\eta_p\) in (14.12) is zero. We give its field of definition and the basepoint comparison explicitly.

Work with the smooth compactification of
\[
C:\quad u^{12}=t(t-1),\qquad w=2t-1,\qquad w^2=1+4u^{12}.
\]
Choose \(q=\sqrt[3]{2}\). The involution is
\[
r(u,w)=\left(\frac{1}{qu},\frac{w}{2u^6}\right).
\tag{19.1}
\]
This formula is defined over \(\mathbb Q(q)\). It is obtained from (15.2) using \(\alpha^{12}=4\), \(\alpha^2=q\), and \(\alpha^6=2\). Direct substitution verifies both preservation of the equation and \(r^2=1\):
\[
\left(\frac{w}{2u^6}\right)^2=1+\frac{1}{4u^{12}}
=1+4\left(\frac{1}{qu}\right)^{12}.
\]
As in Section 15, \(r\) extends across the two points over zero and the two points over infinity, exchanging those pairs.

Let \(D(u,w)=(\zeta_{12}u,w)\). If \(\sigma(q)=\zeta_3^j q\), then the exact conjugate morphism is
\[
{}^\sigma r=D^{-4j}r.                       \tag{19.2}
\]
Only the coefficient of \(u^{-1}\) changes; the coefficient \(1/2\) in the second coordinate is rational. On the primitive homology summand, write \(R=r_*\). We retain the already proved identities
\[
RDR^{-1}=D^5,\qquad R^2=1.
\tag{19.3}
\]

Here is the comparison with the representation of the standard embedded Galois group. The cover \(C\setminus\{\text{four points}\}\to\mathbb P^1\setminus\{0,1,\infty\}\) is defined over \(\mathbb Q\) and geometrically connected. Restricting the arithmetic fundamental-group sequence of the base to the subgroup belonging to this cover gives the arithmetic sequence of the covering curve. A lift of \(\sigma\) in the latter and the standard tangential lift of \(\sigma\) in the former differ by an element of the geometric base fundamental group \(F\). On the subgroup \(K_{12}\), conjugation by that element induces a deck transformation \(D^m\) on compact abelianization; conjugation by its \(K_{12}\)-part induces the identity. This is the precise possible discrepancy between the geometric Galois action on the homology of \(C\) and the action obtained by restricting the standard Belyi automorphism of \(F\).

Functoriality for the morphism (19.1) gives (19.2) for the geometric action. The deck discrepancy preserves the same set of three conjugate involutions, since (19.3) gives
\[
D^m R D^{-m}=D^{-4m}R.
\tag{19.4}
\]
Consequently the actual matrix \(M_\sigma=\rho_{12,p}(\iota(\sigma))\) satisfies
\[
M_\sigma R M_\sigma^{-1}\in\{R,D^4R,D^8R\}.
\tag{19.5}
\]

By (15.5), conjugation by a matrix \(T(b,1)\), which commutes with \(D\), puts \(R\) into the form \(F\) of (14.7). This conjugation does not change \(\Psi_p\), because \(\Psi_p\) is a group character. In those coordinates, write
\(M_\sigma=T(a,\mu)F^eS^f\). Both \(F\) and \(S\) commute with \(F\), and
\[
T(a,\mu)F T(a,\mu)^{-1}=T(a/a^p,1)F.
\]
Thus (19.5) gives \(a/a^p=\zeta^{4j}\) for some \(j\). It follows that
\[
a^{(p^2-1)/2}
=\bigl(a^{p-1}\bigr)^{(p+1)/2}
=\zeta^{-2j(p+1)}=1,
\]
because \(6\mid p+1\). Therefore
\[
\boxed{\ \psi_p(\iota(\sigma))=0
\text{ for every }\sigma\in G_{\mathbb Q}.\ }
\tag{19.6}
\]
The unique correction character \(\eta_p\) of Section 14 is consequently zero. Combining (19.6), (17.16), and \(P=P_1G\) proves
\[
\boxed{\ \theta_p=\psi_p=\Psi_p\circ\rho_{12,p}:H\to\mathbb F_2,
\qquad\theta_p(P)=0.\ }
\tag{19.7}
\]
Thus the character is specified entirely by the finite homology representation and the normalizer formula (14.9). No selection of Galois lifts is needed to define it. Joint nontrivial realization on \(H_1\) is still the unproved step.

## 20. A proved relative lifting criterion and its limits

The next approach examines the peripheral condition directly. The relevant primary source is Gareth Wilkes, *Relative extensions and cohomology of profinite groups*, *J. Pure Appl. Algebra* 229 (2025), 107846; arXiv:2209.06492, Theorem 5.5 and Definition 6.1 on PDF page 20, Proposition 6.3 and Example 6.5 on PDF page 21:

<https://arxiv.org/pdf/2209.06492>.

Theorem 5.5 identifies relative second cohomology with relative extensions by finite abelian modules. Proposition 6.3 identifies vanishing of that class with existence of a weak solution to the corresponding relative lifting problem. The calculation below proves the particular criterion needed here without invoking that classification.

### 20.1 The exact obstruction for an abelian kernel

Consider an exact sequence of finite groups
\[
1\longrightarrow V\longrightarrow E\overset{\pi}{\longrightarrow}Q\longrightarrow1,
\tag{20.1}
\]
where \(V\) is abelian and written additively. Suppose \(\bar a,\bar b\) generate \(Q\), and put \(\bar c=(\bar a\bar b)^{-1}\). Choose lifts \(a,b,c\in E\) of these three elements. Let \(A,B,C\) denote their conjugation actions on \(V\). Then \(ABC=1\), because \(abc\in V\) and \(V\) is abelian. Put \(d=abc\in V\).

We seek a continuous homomorphism
\[
u:F\longrightarrow E,
\quad \pi u(x)=\bar a,\quad\pi u(y)=\bar b,
\tag{20.2}
\]
such that \(u(x),u(y),u(z)\) are respectively \(V\)-conjugate to \(a,b,c\). For \(v_a,v_b,v_c\in V\), write
\[
a'=v_aav_a^{-1},\quad b'=v_bbv_b^{-1},\quad c'=v_ccv_c^{-1}.
\]
Multiplying in the extension gives
\[
a'b'c'=d+(1-A)v_a+A(1-B)v_b+AB(1-C)v_c.
\tag{20.3}
\]
This formula is an equality in the abelian group \(V\). In particular, no choice of a splitting of (20.1) is involved.

Let
\[
IV=(A-1)V+(B-1)V.
\]
The image of the last three terms of (20.3) is exactly \(IV\). For the inclusion in \(IV\), use
\[
A(B-1)v=(B-1)v+(A-1)(B-1)v,
\quad AB(1-C)=AB-1=(A-1)+A(B-1).
\]
Conversely the first summand supplies \((A-1)V\), while
\((B-1)v=A(B-1)v-(A-1)(B-1)v\) supplies the second. Since \(\bar a,\bar b\) generate \(Q\), this \(IV\) is the subgroup generated by all \((q-1)V\), and \(V/IV=V_Q\) is the usual coinvariant module.

It follows that (20.2) with the specified peripheral conjugacy conditions exists exactly when
\[
\boxed{\ [d]=0\ \text{in }V_Q.\ }
\tag{20.4}
\]
To prove sufficiency, choose the three corrections in (20.3) to make the product equal to 1. The universal property of the free profinite group gives \(u(x)=a'\), \(u(y)=b'\), and then \(u(z)=(a'b')^{-1}=c'\). Necessity follows by writing the prescribed conjugators in (20.3). If, in addition, \(V\) is contained in the Frattini subgroup of \(E\), every such solution is surjective: its image maps onto \(Q\), and a proper subgroup of the finite group \(E\) is contained in a maximal subgroup, which contains \(V\). This would contradict surjectivity onto \(E/V\).

### 20.2 Why free-group projectivity does not remove this obstruction

There is a small exact example. Take
\[
E=C_2\times C_2^2,\quad Q=C_2^2,\quad V=C_2\times\{0\},
\]
with the projection onto the second factor. Let \(e_1,e_2\) be the standard basis of \(Q\), and prescribe
\[
a=(0,e_1),\quad b=(0,e_2),\quad c=(1,e_1+e_2).
\tag{20.5}
\]
All conjugations are trivial and \(abc=(1,0)\ne1\). Thus no map (20.2) respects all three prescribed peripheral lifts. The underlying unrestricted lifting problem has solutions, for example the map taking \(x\) to \(a\) and \(y\) to \(b\). Formula (20.3) proves exactly the extra obstruction imposed by the third peripheral subgroup.

The same calculation is reflected by relative cohomology of the group pair
\[
\mathcal S=(\langle x\rangle,\langle y\rangle,\langle z\rangle).
\]
For a finite trivial \(F\)-module \(A\), the degree-one restriction map is
\[
H^1(F,A)=A^2\longrightarrow\bigoplus_{S\in\mathcal S}H^1(S,A)=A^3,
\quad(a,b)\longmapsto(a,b,-a-b).
\tag{20.6}
\]
The procyclic groups here are isomorphic to \(\widehat{\mathbb Z}\): for example the retraction \(F\to\widehat{\mathbb Z}\) taking \(x\mapsto1,y\mapsto0\) proves the assertion for \(\langle x\rangle\), and the others follow by the corresponding primitive generator changes. Free profinite groups have vanishing second cohomology with finite modules. The relative long exact sequence therefore identifies
\[
H^2(F,\mathcal S;A)\cong
A^3/\{(a,b,-a-b):a,b\in A\}\cong A,
\tag{20.7}
\]
where the last map is the sum of the three coordinates. This gives the nonzero obstruction group explicitly.

### 20.3 Application to the present reconstruction

For an actual extension step in a characteristic quotient tower, (20.4) permits the prescribed peripheral conjugacy classes to lift through a finite abelian kernel precisely when the displayed coinvariant class is zero. The calculations of Sections 17–19 give no evaluation of that class for every extension above the metabelian torus of Section 18. Even a successful peripheral lift would additionally need the two- and three-cycle defects (18.14) to vanish, or an explicitly proved equivalent equivariance condition.

The ordinary automorphism lifting theorem (18.11) has no peripheral prescriptions and therefore does not assert (20.4). Conversely, (20.5) does not refute liftability of the particular elements in (18.9); it proves only that the unrestricted theorem cannot supply the missing peripheral assertion without further work. No failure of the actual target theorem follows from this example.

Wilkes's Example 6.5 is also relevant to the scope of a possible induction: in the full profinite category, solving all finite abelian relative lifting problems does not by itself establish relative projectivity for arbitrary finite kernels. Thus an induction dealing only with abelian kernels would still need an explicit argument for nonabelian kernels, or an exact reduction of the required tower to the class it treats. Neither reduction has been proved here.

### 20.4 A published finite-quotient example of lost classes

Pierre Guillot, *The Grothendieck–Teichmüller group of a finite group and G-dessins d'enfants*, arXiv:1407.3112v3, §2.3 (PDF page 6), §3 immediately before §4 (PDF page 9), defines the finite transition maps and gives a concrete loss of classes under them:

<https://arxiv.org/pdf/1407.3112>.

For his dihedral family, the natural map from the inverse-limit group into \(GT_1(D_n)\) factors through \(GT_1(D_{4n})=1\). This is an explicit transition-map argument showing that the corresponding finite classes have zero actual image. The finite groups in his definition use their stated characteristic quotients, so no unstated identification with an arbitrary quotient of \(F\) is being made here. The example provides further reason to compute genuine images or prove compatible lifts for the conductor-twelve construction, as already formalized in Section 11.

## 21. An explicit orbifold reformulation of the realization problem

This is a second approach to the full realization gate. It replaces the simultaneous two- and three-cycle equations by an exact stabilizer problem, with the additional central factor explicitly identified.

### 21.1 The free product and its index-six subgroup

Let
\[
\Gamma=C_2\amalg C_3=\langle a,b\mid a^2=b^3=1\rangle_{\mathrm{prof}},
\quad q=ab,
\]
where \(\amalg\) denotes the free profinite product. Map \(\Gamma\) onto \(S_3\) by sending \(a\) to a transposition and \(b\) to a 3-cycle. Put \(K=\ker(\Gamma\to S_3)\).

The Reidemeister–Schreier computation for this finite-index kernel gives the free profinite basis
\[
r=(ab)^2,\qquad s=(ba)^2.
\tag{21.1}
\]
Here one can perform the computation in the discrete free product first and then complete: a finite-index subgroup has exactly its full profinite topology induced from the ambient group, since the core of any finite-index subgroup in the ambient group has finite index. To see the generators directly, the subgroup generated by \(r,s\) is normal, using
\[
ara^{-1}=s,\quad asa^{-1}=r,\quad
brb^{-1}=s,\quad bsb^{-1}=r^{-1}s^{-1}.
\tag{21.2}
\]
The quotient obtained by killing \(r,s\) is the triangle group with presentation \(a^2=b^3=(ab)^2=1\), namely \(S_3\). Schreier rewriting has these two generators and no remaining relator. Thus (21.1) gives the asserted basis.

Identify the original \(F\) with \(K\) by the explicit isomorphism
\[
\iota:F\overset{\sim}{\longrightarrow}K,
\qquad x\longmapsto r^{-1},\quad y\longmapsto s^{-1}.
\tag{21.3}
\]
We henceforth omit \(\iota\) in words inside \(\Gamma\). Equations (21.2) become
\[
axa^{-1}=y,\quad aya^{-1}=x,\qquad
bxb^{-1}=y,\quad byb^{-1}=z,
\tag{21.4}
\]
where \(z=(xy)^{-1}\). Thus conjugation by \(a\) is the substitution \(\sigma(x)=y,\sigma(y)=x\), while conjugation by \(b\) is \(\tau(x)=y,\tau(y)=z\). In particular,
\[
q^2=x^{-1}.
\tag{21.5}
\]

### 21.2 The exact automorphism group

Define the closed subgroup
\[
\mathcal A=\{\alpha\in\operatorname{Aut}(\Gamma):
\alpha(K)=K,\ \bar\alpha=1\text{ on }\Gamma/K=S_3,
\ \alpha(q)=q\}.
\tag{21.6}
\]
There is an explicit topological group isomorphism
\[
\boxed{\quad \mathcal A\cong\widehat{\mathbb Z}\times H_1.\quad}
\tag{21.7}
\]
Here is its construction and proof.

Take \(h=(1,f)\in H_1\). Define
\[
\alpha_h(a)=f^{-1}a,\qquad\alpha_h(b)=f^{-1}b.
\tag{21.8}
\]
The two defining relations of \(\Gamma\) are preserved. Indeed,
\[
(f^{-1}a)^2=f^{-1}\sigma(f^{-1})=1,
\]
and
\[
(f^{-1}b)^3=f^{-1}\tau(f^{-1})\tau^2(f^{-1})=1,
\]
using the inverse of the three-cycle relation in the second equality. The two-cycle also gives
\[
\alpha_h(q)=f^{-1}\sigma(f^{-1})ab=q.
\]
The resulting continuous endomorphism of \(\Gamma\) induces the identity on \(S_3\). On \(K\), (21.5) gives \(x\mapsto x\), and \(y=axa^{-1}\) gives
\[
\alpha_h(y)=f^{-1}yf.
\]
Its restriction is therefore exactly \(\phi_h\). That restriction is an automorphism by the definition of \(H\). An endomorphism of an extension which is an automorphism on its kernel and quotient is an automorphism on the whole group, by the direct injectivity and surjectivity argument. Hence (21.8) belongs to \(\mathcal A\). Composition on \(K\), or direct substitution in (21.8), verifies that \(h\mapsto\alpha_h\) is a continuous injective homomorphism.

Conversely, let \(\alpha\in\mathcal A\), and write uniquely
\[
\alpha(a)=k a,\qquad\alpha(b)=l b,
\quad k,l\in K.
\]
The relation \(\alpha(q)=q\) gives \(k\sigma(l)=1\); the relation \(\alpha(a)^2=1\) gives \(k\sigma(k)=1\). These imply \(l=k\). Set \(f=k^{-1}\). The order-two and order-three equations give exactly
\[
\sigma(f)f=1,\qquad \tau^2(f)\tau(f)f=1.
\tag{21.9}
\]
The restriction of \(\alpha\) to \(K\cong F\) is an automorphism with
\[
x\mapsto x,\qquad y\mapsto f^{-1}yf.
\tag{21.10}
\]
At this stage \(f\) need not belong to \(F'\). Its image in \(F^{ab}=\widehat{\mathbb Z}^2\) is, by the first equation in (21.9), uniquely of the form
\[
\overline f=(u,-u).
\]
Write \(\nu(\alpha)=u\). Every restriction (21.10) acts trivially on \(F^{ab}\); the composition law for its conjugator is
\[
f_{\alpha\beta}=f_\alpha\,\alpha(f_\beta).
\]
Consequently \(\nu:\mathcal A\to\widehat{\mathbb Z}\) is a continuous homomorphism. Its kernel is exactly the image of (21.8), since \(u=0\) is precisely \(f\in F'\).

For \(t\in\widehat{\mathbb Z}\), let
\[
I_t=\operatorname{Inn}(q^{2t})=\operatorname{Inn}(x^{-t}).
\tag{21.11}
\]
This belongs to \(\mathcal A\); its conjugator in (21.8) is \(f_t=y^{-t}x^t\), so \(\nu(I_t)=t\). Since every element of \(\mathcal A\) fixes \(q\), the subgroup \(\{I_t\}\) is central in \(\mathcal A\). Every \(\alpha\) has the unique decomposition
\[
\alpha=I_{\nu(\alpha)}\,\alpha_h,
\quad \alpha_h=I_{-\nu(\alpha)}\alpha\in\ker\nu.
\tag{21.12}
\]
These are the inverse continuous morphisms in (21.7). In particular, the extra \(\widehat{\mathbb Z}\)-factor has been accounted for explicitly rather than discarded.

### 21.3 What this reformulation does to the quadratic character

Restrict \(\alpha\in\mathcal A\) to \(K\cong F\), then use the same conductor-twelve cover as in Section 14. Its form (21.10) and the two- and three-cycle equations give the same compact-homology representation. On the central subgroup (21.11), the action is the deck transformation \(D^{-t}\). Its scalar on the chosen primitive eigenline is \(\zeta^{-t}\).

For \(p\equiv5\pmod{12}\), every element of \(\mu_{12}\subset\mathbb F_{p^2}^{\times}\) is a square: the cyclic group has order divisible by 24, so an element of order 12 is an even power of a generator. Thus \(\Psi_p(D^{-t})=0\). The character obtained on \(\mathcal A\) is precisely
\[
\mathcal A\overset{(21.12)}{\longrightarrow}H_1
\overset{\theta_p}{\longrightarrow}\mathbb F_2.
\tag{21.13}
\]
The desired joint realization can therefore be studied as a concrete question about the automorphism stabilizer (21.6) of the single element \(q\) in \(C_2\amalg C_3\). This reformulation is exact. It has not yet produced an automorphism in (21.6) with a nonsquare conductor-twelve multiplier. An unrestricted lifting theorem for automorphisms of a quotient of \(\Gamma\) would still need to preserve \(q\), as required explicitly in (21.6).

## 22. Full nonlinear realization in a specified relative pro-p quotient

The orbifold reformulation gives a substantial strengthening of Section 18: all desired multipliers can be realized by actual automorphisms satisfying the cycle equations in a specified infinite relative pro-p quotient. This section proves that assertion and defines the quotient map from the full profinite group. It does not assert that those quotient automorphisms lift to the stabilizer in (21.6).

### 22.1 The cover and the quotient being used

Inside the subgroup \(F=K\) of Section 21, put
\[
L=\ker(F\longrightarrow A),\qquad A=C_{12}^2,
\quad x\mapsto(1,0),\quad y\mapsto(0,1).
\tag{22.1}
\]
The substitutions in (21.4) preserve \(L\), so it is normal in \(\Gamma\). Let
\[
G=\Gamma/L.
\]
This is a finite group of order \(6\cdot144=864\), with an exact sequence \(1\to A\to G\to S_3\to1\). The image of \(q\) has order 24: its square is \(x^{-1}\), of order 12, and its image in \(S_3\) has order two.

The associated 144-sheet cover of the sphere with three holes has 12 boundary components over each of the three original boundaries. Its Euler characteristic is \(-144\). Consequently it is a surface of genus 55 with 36 boundary components. Its free fundamental group has rank \(2\cdot55+36-1=145\). The boundary elements will be denoted \(c_1,\ldots,c_{36}\), choosing \(c_1=q^{24}=x^{-12}\) with the compatible orientation. Reversing every occurrence of this one selected generator, if necessary, does not change its conjugacy stabilizer or the arguments below. The action of \(\Gamma\) on \(L\) permutes the oriented boundary conjugacy classes.

For a prime \(p\equiv5\pmod{12}\), let \(N_p\) be the kernel of the maximal pro-p quotient of \(L\). Define
\[
P_p=L/N_p,\qquad \Gamma_p=\Gamma/N_p,
\qquad F_p^{\mathrm{rel}}=F/N_p.
\tag{22.2}
\]
These definitions give actual quotient morphisms, with
\[
1\longrightarrow P_p\longrightarrow\Gamma_p\longrightarrow G\longrightarrow1.
\tag{22.3}
\]
The group \(P_p\) is free pro-p of rank 145. No assertion identifying \(F_p^{\mathrm{rel}}\) with the maximal pro-p quotient of \(F\) is made: its finite quotient \(A\) is retained by definition. In particular (22.2) specifies exactly the relative completion used in this argument.

### 22.2 Two elementary lifting lemmas

We use the following coprime complement fact, including its profinite form. An extension of a finite group \(D\) of order prime to \(p\) by a pro-p group \(U\) has a complement, and any two complements are conjugate by an element of \(U\). For completeness, the finite version follows by induction on the order of \(U\). Choose a nonzero characteristic elementary abelian subgroup of the center of \(U\); reduce by it, apply induction, and lift the resulting complement across this elementary abelian kernel. At that step both the extension and conjugacy obstructions vanish by averaging over \(D\). Explicitly, for a two-cocycle \(c\) with values in a finite p-primary \(D\)-module, set
\[
b(g)=|D|^{-1}\sum_{t\in D}c(g,t).
\]
The cocycle equation summed over \(t\) gives \(c(g,h)=g b(h)-b(gh)+b(g)\). Similarly a one-cocycle satisfies \(d(g)=v-gv\), with \(v=|D|^{-1}\sum_t d(t)\). These prove existence and conjugacy at the elementary abelian step. Passing through all finite quotients and using compactness proves both statements for a pro-p kernel: the equations for a section, or for a conjugating element, form a finite-intersection family of closed conditions.

Here is the consequence we need. Suppose a compact group \(B\) has a continuous epimorphism \(\rho:B\to J\) with pro-p kernel, and a finite p-prime group \(D\) acts compatibly on \(B\) and \(J\). Then
\[
\rho:B^D\longrightarrow J^D
\quad\text{is surjective}.
\tag{22.4}
\]
Indeed, for \(j\in J^D\), choose a lift \(b\in B\). In \(B\rtimes D\), the subgroups \(D\) and \(bDb^{-1}\) lie over the same subgroup \(D\) of \(J\rtimes D\). They are complements to \(\ker\rho\) in its preimage. Conjugating one complement to the other by \(k\in\ker\rho\) shows that \(kb\) centralizes \(D\). Equality is pointwise because both complements project isomorphically to the same \(D\). This proves (22.4).

We will also use the following centralizer fact in its particular elementary form:
\[
C_{P_p}(c_i)=\langle c_i\rangle\cong\mathbb Z_p.
\tag{22.5}
\]
Every boundary generator of a surface with at least two boundary components is primitive in its free group: select a free surface basis retaining that boundary among the 35 independent boundary generators. In a free pro-p group with primitive generator \(c\), apply the Magnus map \(c\mapsto1+X_1\) into the units of the noncommutative power-series algebra over \(\mathbb F_p\). This map is injective. One direct verification is to evaluate it in every finite p-group algebra: the augmentation ideal of a finite p-group algebra is nilpotent, and group elements remain distinct basis vectors. Nilpotence follows by induction through a central subgroup of order p, since the central element \(z-1\) has p-th power zero and the quotient is the group algebra of the smaller p-group. Thus finite p-quotients separate elements in the Magnus map. A series commuting with \(X_1\) involves only \(X_1\): comparison of coefficients in each homogeneous degree removes every word containing another variable. The retraction killing the other free generators then fixes the series, and injectivity implies that the original element lies in \(\langle c\rangle\). This proves (22.5).

### 22.3 Boundary-preserving automorphisms and compact homology

Let \(B_p\) be the group of automorphisms of \(P_p\) taking every \(c_i\) to a conjugate of itself in \(P_p\). It is compact: automorphisms of a finitely generated free pro-p group form a profinite group, and each of the 36 conjugacy conditions is closed. Let \(W_p\) be the subspace of \(H_1(P_p,\mathbb F_p)\) spanned by the boundary classes, and put
\[
V_p^{\mathrm{ab}}=H_1(P_p,\mathbb F_p)/W_p.
\]
Its dimension is 110 and it carries the nondegenerate alternating form of the compact genus-55 surface. The boundary product relation and the class-two calculation used in Section 14 show that every element of \(B_p\) preserves that form. Thus there is a continuous homomorphism
\[
\rho_p:B_p\longrightarrow\operatorname{Sp}(V_p^{\mathrm{ab}}).
\tag{22.6}
\]
This homomorphism is surjective. Indeed, Dehn twists supported away from the boundary give automorphisms of the discrete surface fundamental group, hence of its pro-p completion, and belong to \(B_p\). On compact homology a twist along a nonseparating curve of class \(v\) is the transvection \(w\mapsto w+\langle w,v\rangle v\). The standard handle curves and their band sums supply the elementary symplectic transvections; symplectic row reduction shows that these generate \(\operatorname{Sp}_{110}(\mathbb F_p)\). This gives surjectivity onto the group appearing in (22.6), with no density argument needed.

The kernel of (22.6) is pro-p. The group \(B_p\) fixes \(W_p\) pointwise. An element in the kernel acts on \(H_1(P_p,\mathbb F_p)\) as the identity on the subspace and quotient; its matrix is therefore in the elementary abelian p-group \(\operatorname{Hom}(V_p^{\mathrm{ab}},W_p)\). The kernel of \(\operatorname{Aut}(P_p)\to\operatorname{GL}(H_1(P_p,\mathbb F_p))\) is pro-p: on every finite characteristic p-group quotient it is contained in the automorphisms acting trivially on the Frattini quotient, a p-group, and those quotients separate automorphisms. Hence the kernel of (22.6), being an extension of a pro-p group by a p-group, is pro-p.

Apply the complement fact to (22.3), since \(p\nmid864\), and choose a complement \(D_p\cong G\) in \(\Gamma_p\). Its action on \(P_p\) permutes the oriented boundary conjugacy classes and therefore normalizes \(B_p\). It also acts on compact homology. Formula (22.4) now gives the proved surjection
\[
B_p^{D_p}\twoheadrightarrow
C_{\operatorname{Sp}(V_p^{\mathrm{ab}})}(D_p).
\tag{22.7}
\]
The action of the complement on homology is the usual deck action: choosing another lift of a deck transformation changes the action on \(P_p\) by an inner automorphism, which is trivial on homology.

### 22.4 The prescribed scalar is in this symplectic centralizer

Over \(\overline{\mathbb F}_p\), the compact homology of the abelian cover decomposes into the 110 one-dimensional characters
\[
(X,Y)\mapsto(\zeta^a,\zeta^b),
\qquad a\ne0,\ b\ne0,\ a+b\ne0\quad\text{in }C_{12}.
\tag{22.8}
\]
This can also be verified by the cellular complex of the two-loop spine: at a nontrivial character the differential from two edges to one vertex has one-dimensional kernel. The boundary cycles remove exactly the components on which one of \(X,Y,(XY)^{-1}\) acts trivially. The count is \(11^2-11=110\). The intersection pairing pairs a character only with its inverse, nondegenerately.

Choose any \(a_p\in\mathbb F_{p^2}^{\times}\). On the four sets of triples \(\Omega,5\Omega,-\Omega,-5\Omega\) in (18.6), act by the respective scalars
\[
a_p,\quad a_p^p,\quad a_p^{-1},\quad a_p^{-p},
\tag{22.9}
\]
and act by 1 on every other component in (22.8). Frobenius compatibility makes this an \(\mathbb F_p\)-linear map \(m_{a_p}\). The inverse-character pairing makes it symplectic. It commutes with the abelian deck group \(A\) because it is scalar on each character component. Conjugation by \(a,b\in\Gamma\) permutes the exponent triples by (21.4); the assigned values are constant on those permutation orbits. Thus it also commutes with their actions and hence with the full group \(G\). In particular
\[
m_{a_p}\in C_{\operatorname{Sp}(V_p^{\mathrm{ab}})}(D_p).
\]
Choose a lift \(u_p\in B_p^{D_p}\) by (22.7). Extending it as the identity on the chosen complement gives an actual automorphism
\[
\beta_p:P_p\rtimes D_p\longrightarrow P_p\rtimes D_p=\Gamma_p
\tag{22.10}
\]
inducing the identity on \(G\) and acting by (22.9) on compact homology.

### 22.5 Fixing the cusp element exactly

The automorphism \(u_p\) sends the selected boundary element \(q^{24}\) to \(kq^{24}k^{-1}\) for some \(k\in P_p\). Replace \(\beta_p\) by \(\beta'_p=\operatorname{Inn}(k^{-1})\beta_p\). This does not change its action on homology or its induced automorphism of \(G\), and it gives \(\beta'_p(q^{24})=q^{24}\).

Both \(\beta'_p(q)\) and \(q\) centralize \(q^{24}\), and they have the same image in \(G\). Their quotient is consequently an element of \(C_{P_p}(q^{24})=\langle q^{24}\rangle\), by (22.5). Write
\[
\beta'_p(q)=q\,(q^{24})^t\quad(t\in\mathbb Z_p).
\]
Taking the 24-th power gives \((q^{24})^{24t}=1\). Since \(q^{24}\) has infinite pro-p order and \(24\) is a p-adic unit, \(t=0\). Therefore
\[
\beta'_p(q)=q.
\tag{22.11}
\]
This is an exact equality in \(\Gamma_p\).

The argument of Section 21 now applies to this quotient. Writing \(\beta'_p(a)=f_p^{-1}a\) gives the same expression for \(\beta'_p(b)\), and the two relations \(a^2=b^3=1\) give the exact two- and three-cycle equations for \(f_p\) in \(F_p^{\mathrm{rel}}\). The restriction sends \(x\) to \(x\) and \(y\) to \(f_p^{-1}yf_p\). Since the induced automorphism of \(G\) is the identity, \(f_p\in P_p\).

One can also impose the commutator normalization exactly. The abelianization of \(F_p^{\mathrm{rel}}\) is
\[
(F_p^{\mathrm{rel}})^{ab}\cong C_{12}^2\times\mathbb Z_p^2.
\tag{22.12}
\]
To verify this, its pro-p factor is the free abelian pro-p quotient on \(x,y\). Its prime-to-p quotient factors through \(A\), because the kernel \(P_p\) is pro-p. Conversely the maps to \(A\) and \(\mathbb Z_p^2\) are both induced by the original maps from \(F\), and their product is onto by coprimality. The two-cycle forces the image of \(f_p\) to have coordinates \((v,-v)\) in the p-primary factor; its finite \(C_{12}^2\)-component is zero because \(f_p\in P_p\). Compose with the inner automorphism \(I_{-v}\) of (21.11), taking the exponent to be zero modulo 12 and equal to \(-v\) in \(\mathbb Z_p\). The same formula \(f\mapsto y^{v}fx^{-v}\) then puts the conjugator in \((F_p^{\mathrm{rel}})'\). This inner automorphism preserves (22.11), induces the identity on \(G\), and acts trivially on the homology of \(P_p\), since its conjugating element lies in \(P_p\).

We have therefore constructed an actual normalized automorphism of \(F_p^{\mathrm{rel}}\), with \(\lambda=1\), satisfying both cycle equations and having any prescribed multiplier \(a_p\) on the character \((1,1)\). The quotient of the 144-sheet cover by the kernel of \(A\to C_{12},(r,s)\mapsto r+s\) is the conductor-twelve cover of Section 14. Transfer and pushforward on mod-p compact homology identify its homology with the corresponding invariant summand: their composition is multiplication by 12, which is invertible in \(\mathbb F_p\). Thus the multiplier just constructed is exactly the conductor-twelve multiplier used by \(\theta_p\), under this explicit cover morphism.

### 22.6 Simultaneous realization in one infinite quotient

Let \(\mathcal P=\{p:p\equiv5\pmod{12}\}\) and put
\[
N_{\mathcal P}=\bigcap_{p\in\mathcal P}N_p,
\qquad \Gamma_{\mathcal P}=\Gamma/N_{\mathcal P}.
\tag{22.13}
\]
The natural map \(L\to\prod_{p\in\mathcal P}P_p\) is onto. Its projection onto any finite product of finite p-group quotients is onto because those factors have pairwise coprime orders; applying this successively is the elementary subdirect-product argument. Compactness then gives surjectivity onto the full product. Consequently
\[
\Gamma_{\mathcal P}\cong
\{(g_p)_p\in\prod_p\Gamma_p:\text{all }g_p\text{ have the same image in }G\}.
\tag{22.14}
\]
This is an isomorphism of profinite groups, induced by the quotient maps: it is injective by (22.13), and surjectivity follows from the just-proved product description of its kernel and surjectivity onto \(G\).

The constructed normalized automorphisms all induce the identity on \(G\) and fix \(q\). They can therefore be applied coordinatewise in (22.14). The resulting automorphism of \(\Gamma_{\mathcal P}\) fixes \(q\) and gives an automorphism of the image of \(F\) with a commutator conjugator satisfying the two- and three-cycle equations in that quotient. For the commutator assertion, its image in each p-primary abelian factor is zero by construction, and its finite prime-to-\(\mathcal P\) abelian factor is a quotient of \(A\), on which it is zero. Thus it is zero in the full abelianization of this quotient.

Every tuple \((a_p)_p\) is realized in this single infinite quotient. In particular every tuple of square/nonsquare values is realized there by genuine automorphisms, with all nonlinear pro-p equations solved.

### 22.7 The remaining full profinite step

There is an actual restriction homomorphism from the full stabilizer \(\mathcal A\) of (21.6) to the corresponding stabilizer of \(q\) in \(\Gamma_{\mathcal P}\): the subgroups in (22.1) and the kernels of their maximal pro-p quotients are characteristic under the relevant restrictions. The construction in this section produces elements of the latter stabilizer. Surjectivity of that restriction homomorphism, even just on the displayed quadratic coordinates, has not been established.

The proof of (22.7) used a specifically proved fact: the kernel of the compact-homology representation of boundary-preserving free pro-p automorphisms is pro-p, so its finite deck action has coprime order. No analogous kernel assertion has been proved here for boundary-preserving automorphisms of the full free profinite group. Nor has a compatible extension across finite quotients with mixed or nonabelian kernels been constructed. Therefore (22.13)–(22.14), despite providing a simultaneous infinite-level realization, do not establish the asserted surjection from \(H_1\). This is the precise remaining morphism whose image must still be determined.

## 23. Two exact limits of the relative-completion construction

The following facts identify concrete parts of the full profinite extension which are absent from the construction of Section 22. They do not prove that the desired automorphisms fail to lift.

### 23.1 The full finite deck extension has no complement

The extension
\[
1\longrightarrow L\longrightarrow\Gamma\longrightarrow G\longrightarrow1,
\quad |G|=864,
\tag{23.1}
\]
does not split. Indeed, \(\Gamma\) has the index-six subgroup \(F\) of Section 21, and a free profinite group is torsion-free. One cohomological proof of this last fact is that a free profinite group has p-cohomological dimension at most one for every p; the same bound holds for closed subgroups by the continuous Shapiro lemma. A subgroup of order p would contradict it, because \(H^2(C_p,\mathbb F_p)\ne0\). Thus a finite subgroup \(D\) of \(\Gamma\) has \(D\cap F=1\), and the quotient map embeds \(D\) into \(S_3\). In particular \(|D|\) divides six. A complement in (23.1) would instead have order 864, which is impossible.

By comparison, (22.3) has a complement of order 864, by the proved coprime complement argument. The quotient morphism \(\Gamma\to\Gamma_p\) therefore sends the non-split extension (23.1) to a split extension. This gives an exact reason why the chosen finite deck subgroup used in (22.7) is not available as a subgroup of the full \(\Gamma\). It does not prevent another method from lifting the resulting automorphisms.

### 23.2 An explicit element killed by every relative quotient used here

Let \(e_2\in\widehat{\mathbb Z}=\prod_\ell\mathbb Z_\ell\) have 2-adic coordinate 1 and every other coordinate 0. Put
\[
v=(q^{24})^{e_2}\in L.
\tag{23.2}
\]
The boundary generator \(q^{24}\) is primitive in the free profinite group \(L\), so its procyclic closure is \(\widehat{\mathbb Z}\). It follows that \(v\ne1\). Equivalently, choose a free basis of \(L\) retaining \(q^{24}\), and let \(\epsilon:L\to C_2\) send that generator to the nonzero element and the other generators to zero. Then \(\epsilon(v)=1\).

In every pro-p group \(P_p\) with \(p\equiv5\pmod{12}\), the exponent \(e_2\) acts as zero on a procyclic subgroup. Hence
\[
v\in\bigcap_{p\equiv5\,(12)}N_p=N_{\mathcal P}.
\tag{23.3}
\]
To turn the detector into a finite quotient of \(\Gamma\), take
\[
J=\bigcap_{g\in\Gamma}g\ker(\epsilon)g^{-1}.
\tag{23.4}
\]
This is an open normal subgroup: \(\ker\epsilon\) has finite index in \(\Gamma\), so there are only finitely many conjugates. The map \(\Gamma\to\Gamma/J\) detects \(v\), because \(J\subseteq\ker\epsilon\). It cannot factor through \(\Gamma_{\mathcal P}\), since (23.3) is killed by that quotient map. Thus the family of quotients addressed in Section 22 is explicitly not cofinal among all finite quotients of \(\Gamma\).

### 23.3 The precise finite-pattern assertion still needed

For a finite set \(S\) of primes congruent to five modulo twelve and a vector \(e\in\mathbb F_2^S\), the target assertion requires the actual clopen fiber
\[
\mathcal U_{S,e}=\{h\in H_1:\theta_p(h)=e_p\ \text{for every }p\in S\}
\tag{23.5}
\]
to be nonempty. The simultaneous quotient construction supplies analogous fibers in the explicitly defined quotient automorphism group; it does not supply points of (23.5).

For clarity, requiring every torus element of (18.9), or every automorphism produced in Section 22, to lift would be stronger than necessary. What remains needed is only nonemptiness of all the actual fibers (23.5). Equivalently, no nonzero finitely supported linear combination of the restrictions \(\theta_p|_{H_1}\) may be the zero character. This equivalence follows from finite-dimensional linear algebra applied to each finite coordinate image. Compactness of \(H_1\) then turns surjectivity onto every finite coordinate product into surjectivity onto the whole product: the corresponding finite-coordinate inverse images have the finite-intersection property, and their intersection realizes any prescribed infinite tuple.

Neither the nonemptiness of even one fiber \(\mathcal U_{\{p\},1}\), nor the vanishing of all such fibers, has been proved here. The full theorem is consequently neither proved nor refuted. The established character formula, its pentagon vanishing, the infinite quotient realizations, and the two obstructions above are unconditional proved statements about their displayed morphisms.

## 24. An alternative cover: the conductor-four quadratic route vanishes on H₁

To test whether a smaller cover can bypass the realization problem, take
\[
K_4=\ker(F\to C_4),\qquad x,y\mapsto1.
\]
There is one boundary component over x, one over y, and two over z. The covering surface has Euler characteristic −4 and therefore compact genus one. Killing its boundary classes in abelianization gives a rank-two module \(T_4\), with the action
\[
\rho_{4,p}:H\longrightarrow\operatorname{GL}(T_4\otimes\mathbb F_p).
\tag{24.1}
\]
The boundary calculation of Section 14 proves that its determinant is \(\lambda\bmod p\). Conjugation by x gives a deck transformation \(D_4\), and the same restriction calculation gives \(M D_4 M^{-1}=D_4^{\lambda\bmod4}\) for \(M=\rho_{4,p}(h)\).

The compact homology characters of this cyclic cover are the two primitive characters of order four. Thus \(D_4\) has characteristic polynomial \(X^2+1\). Fix \(p\equiv5\pmod{12}\), so \(p\equiv1\pmod4\), and choose a basis of its two eigenlines over \(\mathbb F_p\). The normalizer matrices in (24.1) are diagonal when \(\lambda\equiv1\pmod4\), and off-diagonal when \(\lambda\equiv-1\pmod4\). In particular
\[
\rho_{4,p}(H_1)\subseteq
C=\{\operatorname{diag}(t,t^{-1}):t\in\mathbb F_p^\times\}.
\tag{24.2}
\]

Let \(J=\rho_{4,p}(H)\). Every group homomorphism \(\chi:J\to\mathbb F_2\) is zero on the subgroup in (24.2). To prove this, use cyclotomic surjectivity of the standard Galois subgroup to choose \(g\in G\subset H\) with \(\lambda(g)\equiv1\pmod4\) and \(\lambda(g)\bmod p\) a generator \(\mu\) of \(\mathbb F_p^\times\). The corresponding matrix is \(\operatorname{diag}(a,b)\), with \(ab=\mu\). Complex conjugation supplies an off-diagonal matrix \(s\in J\). Therefore
\[
[s,\operatorname{diag}(a,b)]
=\operatorname{diag}(b/a,a/b)
=\operatorname{diag}(\mu/a^2,a^2/\mu).
\tag{24.3}
\]
The scalar \(\mu/a^2\) is a nonsquare. In the cyclic group \(\mathbb F_p^\times\), a nonsquare generates the entire 2-primary part: its exponent with respect to a generator is odd. The quotient of \(J\cap C\) by the subgroup generated by (24.3) consequently has odd order. Every character to \(\mathbb F_2\) is zero on the commutator (24.3), hence on \(J\cap C\), and in particular on \(\rho_{4,p}(H_1)\).

Thus no quadratic character factoring through this conductor-four homology representation has a nonzero restriction to \(H_1\). This is a proved statement about the exact morphism (24.1), and rules out this alternative character construction. The conductor-twelve realization question remains the nonemptiness assertion (23.5).

## 25. A full profinite centralizer model and the exact nonabelian obstruction

This section sharpens the full lifting problem beyond the splitting issue of Section 23. The full extension need not split in order to lift an outer automorphism of its centerless kernel. The correct full model uses the outer deck action.

### 25.1 A direct centralizer proof for a primitive generator

Let \(R\) be a finite-rank free profinite group, and let \(c\) be a member of a free basis. Then
\[
C_R(c)=\overline{\langle c\rangle}\cong\widehat{\mathbb Z}.
\tag{25.1}
\]
Here is a proof by finite covering graphs. Let \(R\to Q\) be any finite quotient and \(U\) its kernel. If \(m\) is the order of the image \(\bar c\), the class of \(c^m\) in \(H_1(U,\mathbb F_\ell)\), for any prime \(\ell\), is the cycle consisting of the c-edges along the orbit \(\langle\bar c\rangle\) in the regular Q-cover of the free group's rose. There are m distinct edges in that cycle, all with coefficient one. Since the graph has no two-cells, its first homology injects into the space of edge chains. Distinct left cosets of \(\langle\bar c\rangle\) give disjoint supports for the translates of this cycle. Its stabilizer under the deck group Q is therefore exactly \(\langle\bar c\rangle\).

If \(g\in R\) commutes with c, it fixes the class of \(c^m\). Its action on \(U^{ab}\) is the deck action of its image \(\bar g\), because conjugation by U is trivial there. Thus \(\bar g\in\langle\bar c\rangle\) in every finite quotient Q. The intersection of these inverse images is \(\overline{\langle c\rangle}\): an element outside that compact closed subgroup is separated from it in a finite quotient. This proves (25.1). In particular, a free profinite group of rank at least two has trivial center, since two distinct basis generators have procyclic closures whose intersection is trivial by abelianization.

Apply this to the group L of (22.1), of rank 145, and to its primitive boundary generator \(c_1=q^{24}\). Thus L is centerless and
\[
C_L(q^{24})=\overline{\langle q^{24}\rangle}.
\tag{25.2}
\]

### 25.2 The outer deck action and the full stabilizer

Let \(\eta:G\to\operatorname{Out}(L)\) be the outer action associated to the actual extension (23.1): choose any lift \(\gamma\in\Gamma\) of g, and take the outer class of conjugation by \(\gamma\) on L. Changing the lift multiplies this by an inner automorphism of L, so \(\eta\) is a well-defined homomorphism.

Let
\[
B=\{b\in\operatorname{Out}(L):b([c_i])=[c_i]\text{ for every boundary conjugacy class }[c_i]\}.
\tag{25.3}
\]
This is a profinite group. The finite outer deck action normalizes B by permuting the boundary classes; explicitly, g acts by \(b\mapsto\eta(g)b\eta(g)^{-1}\). We write \(B^G\) for its fixed subgroup.

There is an explicit topological group isomorphism
\[
\boxed{\quad H_1\overset{\sim}{\longrightarrow}B^G,\quad
h\longmapsto[\phi_h|_L].\quad}
\tag{25.4}
\]
We prove every part of this statement.

First, an element of \(H_1\) acts trivially on \(F^{ab}\), and its conjugator f belongs to \(F'\subseteq L\). Therefore it fixes each individual boundary conjugacy class in L. For example, if a lift of a boundary over y is \(t y^{12}t^{-1}\), its image is conjugate to it by \(\phi_h(t)f^{-1}t^{-1}\in L\). The same calculation works over x and z, using the boundary formula of Section 2. The extension \(\alpha_h\) in (21.8) induces the identity on G, because f belongs to L. Consequently its restriction to L commutes with the deck action in \(\operatorname{Out}(L)\). This defines the displayed continuous homomorphism into \(B^G\).

For surjectivity, the centerlessness just proved gives the following exact pullback description:
\[
\Xi:\Gamma\overset{\sim}{\longrightarrow}
\operatorname{Aut}(L)\mathop{\times}_{\operatorname{Out}(L)}G,
\qquad
\gamma\longmapsto(\operatorname{conj}_{\gamma}|_L,\gamma L),
\tag{25.5}
\]
where G maps by \(\eta\). Its kernel is \(Z(L)=1\). To prove surjectivity, take \((v,g)\) in the pullback and choose \(\gamma\) lifting g. The equality of the two outer classes means \(v=\operatorname{Inn}(l)\operatorname{conj}_{\gamma}|_L\) for some \(l\in L\); then \(l\gamma\) maps to \((v,g)\). The continuous bijection is a homeomorphism between compact Hausdorff groups.

Given \(b\in B^G\), choose a representative \(U\in\operatorname{Aut}(L)\). On the pullback in (25.5), the formula
\[
(v,g)\longmapsto(UvU^{-1},g)
\tag{25.6}
\]
defines an automorphism: its outer class stays \(\eta(g)\), since b centralizes \(\eta(G)\). Under \(\Xi\), this gives an automorphism of \(\Gamma\) inducing the identity on G and restricting to U on L.

Because \(b\in B\), we have \(U(q^{24})=l q^{24}l^{-1}\) for some \(l\in L\). Compose (25.6) with conjugation by \(l^{-1}\). The resulting automorphism \(\alpha\) fixes \(q^{24}\) and still induces the identity on G. Both \(\alpha(q)\) and q centralize \(q^{24}\), and their quotient lies in L. Equation (25.2) therefore gives
\[
\alpha(q)=q(q^{24})^t\quad(t\in\widehat{\mathbb Z}).
\]
Taking 24-th powers gives \((q^{24})^{24t}=1\). The procyclic group in (25.2) is \(\widehat{\mathbb Z}\), on which multiplication by 24 is injective. Hence t=0 and \(\alpha(q)=q\).

Now \(\alpha\) belongs to \(\mathcal A\) of Section 21 and in fact induces the identity on G. Its conjugator f from (21.9) lies in L, so \(\overline f=(u,-u)\) with \(u\in12\widehat{\mathbb Z}\). Compose with \(I_{-u}\) to put f in \(F'\), as in (21.12). Since the conjugating element \(x^u\) lies in L, this last adjustment is inner on L and does not change its outer class b. Thus the resulting element of \(H_1\) maps to b, proving surjectivity of (25.4).

For injectivity, suppose \(h\in H_1\) restricts to \(\operatorname{Inn}(l)\) on L. The automorphism \(\operatorname{Inn}(l^{-1})\alpha_h\) acts trivially on L and on G. For every \(\gamma\in\Gamma\), its quotient with \(\gamma\) lies in L and centralizes L; centerlessness makes that quotient one. Thus \(\alpha_h=\operatorname{Inn}(l)\). Since it fixes q, l commutes with x=\(q^{-2}\). Applying (25.1) in F gives \(l=x^t\). The identity \(f^{-1}yf=x^t yx^{-t}\) then implies \(fx^t\in C_F(y)=\langle y\rangle\), hence \(f=y^s x^{-t}\). Since \(f\in F'\), abelianization gives s=t=0. Thus h is the identity. This proves injectivity and completes (25.4).

### 25.3 The exact obstruction for a prescribed homology matrix

For a finite set S of the specified primes, let
\[
J_S=\prod_{p\in S}\operatorname{Sp}(V_p^{\mathrm{ab}}),
\qquad \rho_S:B\longrightarrow J_S,
\qquad T_S=\ker\rho_S.
\tag{25.7}
\]
The representation is onto. The surface Dehn twists used in Section 22 are also automorphisms of the full profinite surface group, and the integral symplectic representation supplies every symplectic matrix modulo the product of the distinct primes in S. This last finite reduction can be seen directly from elementary symplectic generators and the Chinese remainder theorem. The map (25.7) is G-equivariant.

For \(m\in J_S^G\), choose \(b\in B\) with \(\rho_S(b)=m\). Define the explicit continuous nonabelian one-cocycle
\[
c_b(g)=b^{-1}\,g(b)\in T_S\qquad(g\in G).
\tag{25.8}
\]
It is in \(T_S\) because m is fixed by G, and
\[
c_b(gh)=c_b(g)\,g(c_b(h)).
\]
Replacing b by \(bt\), \(t\in T_S\), replaces the cocycle by
\[
c_{bt}(g)=t^{-1}c_b(g)g(t).
\tag{25.9}
\]
Thus its pointed nonabelian cohomology class
\[
\delta_S(m)=[c_b]\in H^1(G,T_S)
\tag{25.10}
\]
is independent of the lift. This is a map of pointed sets; no group structure on the target, and no homomorphism property, is asserted.

The formulas prove the exact image statement
\[
\boxed{\quad \rho_S(B^G)=\delta_S^{-1}(1).\quad}
\tag{25.11}
\]
Indeed, a fixed lift has trivial cocycle. Conversely triviality means that a correction in (25.9) makes the cocycle identically one, giving a G-fixed lift. Via (25.4), this is also the exact compact-homology image of the full profinite \(H_1\). The matrices (22.9) lie in \(J_S^G\). The full realization gate is to find matrices with every prescribed quadratic pattern whose class (25.10) is trivial. This states the actual obstruction for the full group, rather than requiring a complement in (23.1).

### 25.4 The kernel in (25.7) really contains other prime directions

The coprime-kernel argument of Section 22 cannot be applied to (25.7) with its actual kernel \(T_S\). This can be proved explicitly. Let \(\mathcal D\in B\) be a Dehn twist about a nonseparating curve. On full compact homology \(H_1(\text{compact cover},\widehat{\mathbb Z})\), its powers act as
\[
\rho(\mathcal D^t)=I+tN,\qquad t\in\widehat{\mathbb Z},
\]
where N is a nonzero rank-one integral transvection matrix with a coefficient equal to one and \(N^2=0\). Consequently the power map \(\widehat{\mathbb Z}\to B\), \(t\mapsto\mathcal D^t\), is injective: equality of two powers on this homology gives equality of the exponents. Its image is a closed procyclic subgroup.

Put \(n=\prod_{p\in S}p\). Then
\[
\{\mathcal D^{nt}:t\in\widehat{\mathbb Z}\}\subseteq T_S.
\tag{25.12}
\]
This subgroup is isomorphic to \(\widehat{\mathbb Z}\), and in particular contains nonzero pro-2 and pro-3 subgroups. For example \(\mathcal D^{n e_2}\ne1\) belongs to \(T_S\), where \(e_2\) is as in Section 23. The deck group G has order divisible by both two and three. Thus the hypothesis permitting division by \(|G|\) in the pro-p lifting proof fails for the actual full kernel; (25.12) is an explicit witness.

Taking only p-primary powers of a prospective lift cannot retain the requested quadratic value. A continuous homomorphism from a pro-p group to \(\mathbb F_2\), with p odd, is zero because its finite image has both p-power order and order dividing two. Hence discarding the 2-primary part also discards the square/nonsquare character. This explains the limit of that possible correction procedure by an exact homomorphism argument.

The calculation of the specific obstruction classes (25.10) remains unfinished. Their mere membership in a potentially nontrivial cohomology set proves neither their vanishing nor their nonvanishing. All conclusions about the full target continue to have the status stated in (23.5).

## 26. Simultaneous realization in every pro-prime image, and the remaining full kernel

The obstruction of Section 25 can be placed in one smaller, explicitly defined kernel. The argument uses the actual images of B throughout; it does not replace those images by larger automorphism groups.

### 26.1 The actual pro-prime images are independent

For every prime \(\ell\), let \(P_\ell=L^{(\ell)}\) be the maximal pro-\(\ell\) quotient, and define
\[
r_\ell:B\longrightarrow\operatorname{Out}(P_\ell),
\qquad C_\ell=r_\ell(B).
\tag{26.1}
\]
The map is defined because the kernel of \(L\to P_\ell\) is characteristic. Each \(C_\ell\) is the actual compact image of B and inherits the outer deck action of G. Compact homology gives an exact sequence
\[
1\longrightarrow U_\ell\longrightarrow C_\ell
\longrightarrow\operatorname{Sp}(110,\mathbb F_\ell)
\longrightarrow1,
\qquad U_\ell\text{ pro-}\ell.
\tag{26.2}
\]
Here is a direct verification of the assertion about the kernel. On \(H_1(P_\ell,\mathbb F_\ell)\), the boundary subspace W has dimension 35 and is fixed pointwise by B. Its quotient is the 110-dimensional compact homology. An element acting trivially on the quotient therefore acts, in a basis adapted to W, by a matrix in the \(\ell\)-group \(\operatorname{Hom}(H_1/W,W)\). The kernel of \(\operatorname{Aut}(P_\ell)\to\operatorname{GL}(H_1(P_\ell,\mathbb F_\ell))\) is pro-\(\ell\), by the free pro-\(\ell\) Frattini filtration used in Section 22. Passing to the quotient by inner automorphisms preserves that assertion. Thus the kernel in (26.2) is an extension of pro-\(\ell\) groups. Surjectivity in (26.2) follows from the integral Dehn twists already used in (25.7).

The finite symplectic facts needed below are recorded with an opened primary locator: D. E. Taylor, *The Geometry of the Classical Groups*, author-corrected edition, Chapter 8, order formula on printed p. 70, Theorem 8.7 on pp. 72–74, and Theorem 8.8 on p. 74; PDF pages 78 and 80–82, counting the cover as page one. Author URL: https://smtp.maths.usyd.edu.au/u/don/papers/gcg.pdf. They give
\[
|\operatorname{Sp}(110,\mathbb F_\ell)|
=\ell^{55^2}\prod_{j=1}^{55}(\ell^{2j}-1),
\]
perfectness of this group, and simplicity of its quotient by its scalar center. None of the listed small-rank exceptions occurs here. The groups \(\operatorname{PSp}(110,\mathbb F_\ell)\) for distinct primes have distinct orders. For two odd primes this is immediate from the formula, with the same central divisor two; the comparison of two with any odd prime follows already from \((3/2)^{55^2}>2\).

Every composition factor of a finite quotient of \(C_\ell\) is therefore among
\[
C_\ell^{\mathrm{cyc}},\quad C_2,\quad
\operatorname{PSp}(110,\mathbb F_\ell),
\tag{26.3}
\]
where \(C_\ell^{\mathrm{cyc}}\) means the cyclic group of order \(\ell\), rather than the group in (26.1). If \(\ell\) is odd, \(C_\ell\) has no nontrivial finite 2-group quotient: the pro-\(\ell\) kernel in (26.2) has trivial image in such a quotient, and the remaining perfect symplectic group also has trivial image in a finite 2-group.

For distinct primes, a common finite quotient of \(C_\ell\) and a product of the other \(C_q\)'s can consequently have only cyclic order-two composition factors. It would be a 2-group. If \(\ell\) is odd, the preceding paragraph excludes it on the \(C_\ell\) side. If \(\ell=2\), it is excluded on the product side, since every odd-prime factor has trivial image in a 2-group. Thus these groups have no common nontrivial finite quotient.

For completeness, the needed profinite Goursat argument is elementary. A closed subgroup \(D\subset A_1\times A_2\) projecting onto both factors determines closed normal subgroups
\[
N_1=\{a:(a,1)\in D\},\qquad
N_2=\{b:(1,b)\in D\},
\]
and the correspondence \((a,b)\in D\) identifies \(A_1/N_1\) with \(A_2/N_2\). A proper D therefore yields a common nontrivial profinite quotient, and then a common nontrivial finite quotient. Apply this to the image of B, inductively over any finite set of primes, using the preceding composition-factor calculation. Every finite projection of the map below is onto. Compactness then proves
\[
\boxed{\quad r=(r_\ell)_\ell:B\twoheadrightarrow
C:=\prod_{\ell\text{ prime}} C_\ell.\quad}
\tag{26.4}
\]
The morphism and the definition of each factor in this statement are exact; no assertion that \(C_\ell\) equals the whole peripheral automorphism group of \(P_\ell\) is needed.

### 26.2 All the desired local fixed lifts can be realized by one actual element of B

For \(p\equiv5\pmod{12}\), G has order 864, prime to p. Apply the coprime fixed-point lifting lemma of Section 22 to (26.2), with the inherited G-action. It gives
\[
C_p^G\twoheadrightarrow
\operatorname{Sp}(110,\mathbb F_p)^G.
\tag{26.5}
\]
For arbitrary choices \(a_p\in\mathbb F_{p^2}^{\times}\), let \(m_{a_p}\) be the explicit centralizing symplectic matrix (22.9), and choose \(u_p\in C_p^G\) mapping to it. For all primes outside this progression set \(u_\ell=1\). Thus
\[
u=(u_\ell)_\ell\in C^G.
\]
Equation (26.4) supplies an actual \(b\in B\) with \(r(b)=u\). In particular, an actual full profinite boundary automorphism realizes the prescribed conductor-twelve multipliers and is G-equivariant on every maximal pro-prime quotient simultaneously.

Define the closed G-stable subgroup
\[
K=\ker r=\bigcap_{\ell\text{ prime}}\ker r_\ell.
\tag{26.6}
\]
For every earlier finite set S, this is a proper subgroup of \(T_S\) in (25.7). Inclusion follows because triviality of each pro-prime outer action implies triviality of each selected compact homology action. For strictness, put \(n=\prod_{p\in S}p\) and use the actual Dehn twist \(\mathcal D^n\) of (25.12). It lies in \(T_S\), while on compact integral pro-\(\ell\) homology it acts by \(I+nN\ne I\), for every prime \(\ell\): a coefficient of N is one, and the integer n has nonzero image in \(\mathbb Z_\ell\). An inner automorphism acts trivially on homology, so \(r_\ell(\mathcal D^n)\ne1\). Hence \(\mathcal D^n\notin K\), proving \(K\subsetneq T_S\) by this explicit witness.

The sole remaining defect of this particular lift is the explicitly defined cocycle
\[
\omega_b(g)=b^{-1}g(b)\in K.
\tag{26.7}
\]
More generally, for every \(u\in C^G\), (26.4) and the same change-of-lift calculation as (25.9) define a pointed map
\[
\omega:C^G\longrightarrow H^1(G,K),\qquad
u\longmapsto[\omega_b].
\tag{26.8}
\]
They prove the exact equality
\[
r(B^G)=\omega^{-1}(1).
\tag{26.9}
\]
Thus simultaneous control of all the pro-prime actions is achieved by actual elements of B. To reach the desired elements of \(H_1\cong B^G\), the remaining requirement is a trivial class in (26.8) for every requested quadratic pattern. Neither the independence argument nor coprime lifting establishes that last assertion.

### 26.3 The remaining kernel is nontrivial even on the actual fixed subgroup

One might try to conclude from simultaneous equivariance on all pro-prime quotients by assuming that the morphism r is injective on \(B^G\). The following argument proves that this proposed injectivity fails, and exhibits a nonabelian simple quotient of its kernel.

For any prime \(\ell\), consider the full homology \(L^{ab}\otimes\mathbb Q_\ell\). Over an algebraic closure, the regular covering graph of the two-generator rose gives its A-character multiplicities, where \(A=C_{12}^2\): the trivial character occurs twice and each of the other 143 characters occurs once. Indeed, the chain complex is
\[
\mathbb Q_\ell[A]^2\xrightarrow{(X-1,\,Y-1)}
\mathbb Q_\ell[A],
\]
and on each nontrivial character the displayed map has rank one, whereas on the trivial character it has rank zero. The quotient graph has no two-cells.

Every \(h\in H_1\) acts trivially on A and hence commutes with its deck action on this homology. On the trivial isotypic component its action is the identity: transfer and the natural map to \(F^{ab}\otimes\mathbb Q_\ell\) identify that two-dimensional component with the homology of F, and h acts trivially on the latter. On each of the other isotypic components its action is a scalar. Consequently the image of \(H_1\) on \(L^{ab}\otimes\mathbb Q_\ell\) is abelian. The integral lattice injects into this rational vector space, so the image on \(L^{ab}\otimes\mathbb Z_\ell\), and then on its reduction modulo \(\ell\), is abelian as well.

The kernel of \(\operatorname{Out}(P_\ell)\to\operatorname{GL}(H_1(P_\ell,\mathbb F_\ell))\) is pro-\(\ell\). It follows that the image of \(H_1\) in \(C_\ell\) is pro-\(\ell\)-by-abelian and therefore prosolvable. The image in the product C is also prosolvable: every finite quotient of a closed subgroup of a product of prosolvable groups is a quotient of a subgroup of a finite product of finite solvable quotients. Such a group is solvable.

There is an elementary S5 quotient of the standard Galois subgroup. The polynomial
\[
T^5-10T-5
\]
is irreducible over \(\mathbb Q\) by Eisenstein at five. If \(a=2^{1/4}\), its derivative vanishes exactly at \(-a,a\), its value at \(-a\) is \(8a-5>0\), and its value at a is \(-8a-5<0\). Its monotonicity on the three intervening intervals shows that it has exactly three real roots and one pair of nonreal conjugate roots. Complex conjugation is therefore a transposition in its transitive degree-five Galois group. A transitive group of prime degree is primitive. The graph whose edges are the supports of all conjugates of this transposition has its connected components permuted as a system of blocks. It has an edge, so primitivity makes it connected. Transpositions along the edges of a connected graph generate the full symmetric group. Thus this splitting field has Galois group S5, as asserted.

Let \(D=\overline{[G_{\mathbb Q},G_{\mathbb Q}]}\). Under the standard embedding, \(D\subset H_1\), since the cyclotomic quotient is abelian. The splitting-field restriction map just constructed induces an epimorphism \(D\twoheadrightarrow A_5\). Put
\[
N=D\cap\ker(H_1\longrightarrow C).
\]
Its image in \(A_5\) is normal. If that image were trivial, the epimorphism to \(A_5\) would factor through the prosolvable group \(D/N\), which is impossible. Simplicity of \(A_5\) therefore gives an epimorphism
\[
\boxed{\quad N\twoheadrightarrow A_5.\quad}
\tag{26.10}
\]
Using (25.4), N is a subgroup of \(K^G\). In particular \(K^G\ne1\), and K contains a subgroup with a nonsolvable finite quotient. This is a proved obstruction to the suggested injectivity shortcut. It does not compute the particular classes (26.8), and it supplies no nonzero value of \(\theta_p\): all the elements used in this paragraph lie in the standard Galois subgroup, where the characters were proved to vanish.

## 27. Exact peripheral identities already force invertibility

A further independent argument removes the automorphism requirement from the remaining equation-solving problem. It concerns actual identities in the full free profinite group, not identities in one quotient.

### 27.1 A direct degree-one proof for the three peripheral classes

Let \(\alpha:F\to F\) be a continuous endomorphism, and suppose that for one \(\lambda\in\widehat{\mathbb Z}^{\times}\) there exist \(g_x,g_y,g_z\in F\) such that
\[
\alpha(x)=g_x x^\lambda g_x^{-1},\qquad
\alpha(y)=g_y y^\lambda g_y^{-1},\qquad
\alpha(z)=g_z z^\lambda g_z^{-1}.
\tag{27.1}
\]
Then \(\alpha\) is an automorphism. Here is a full proof.

Its image I is compact and therefore closed. Suppose an open subgroup U contains I. The subgroup \(U\cap F_2^{\mathrm{disc}}\) of the abstract free group determines a connected finite cover of the oriented three-punctured sphere; U is its full profinite completion, since the topology on a finite-index subgroup is its full profinite topology. Let d be the covering degree, b the number of boundary components after removing small disks about the punctures, and g the genus. If \(c_1,\ldots,c_b\) are the oriented boundary elements of that cover, its surface presentation gives
\[
U^{ab}\cong\widehat{\mathbb Z}^{\,2g}\oplus
\left(\widehat{\mathbb Z}^{\,b}/
\widehat{\mathbb Z}(1,\ldots,1)\right).
\tag{27.2}
\]
The image of \(c_i\) in the second summand is the i-th coordinate class. In particular, the only relation among all the boundary classes is their sum.

Because \(\lambda\) is a unit, \(\langle x^\lambda\rangle=\langle x\rangle\), and the analogous equalities hold for y and z. Equation (27.1) therefore gives one width-one boundary component over each of the three punctures. These are distinct components. Each of the three elements in (27.1) has homology class \(\lambda[c_i]\) for the corresponding component. This statement also accommodates profinite conjugators: choose an abstract free-group representative t for the finite coset \(Ug_x\); write \(g_x=ut\), \(u\in U\), and use \(u(tx^\lambda t^{-1})u^{-1}\). The class is consequently the boundary class associated to the coset of t, with exactly the stated orientation and exponent.

Apply \(\alpha\) to \(xyz=1\) and abelianize in U. It gives
\[
\lambda([c_{i_x}]+[c_{i_y}]+[c_{i_z}])=0.
\]
Multiplication by \(\lambda\) is invertible. In the explicit boundary module in (27.2), the vector having a one in these three positions and zeros elsewhere must therefore lie in \(\widehat{\mathbb Z}(1,\ldots,1)\). Its selected coordinates force the constant to be one. It follows that there are no other coordinates: b=3.

There is thus exactly one boundary component over each original puncture, and each has width one. The sum of the widths over any one puncture equals the covering degree d, so d=1. We have proved that the only open subgroup containing I is F. A proper closed subgroup of a profinite group is contained in a proper open subgroup: separate an element outside it by a finite quotient and take the inverse image of the image of the closed subgroup. Hence I=F. Finally, the Hopficity proof in Section 3 shows that this surjective endomorphism is injective. This completes the proof.

### 27.2 Application to the exact two- and three-cycle equations

Start with a pair \((\lambda,f)\in\widehat{\mathbb Z}^{\times}\times F'\) satisfying just the two displayed cycle equations in the assignment, as identities in F. Freeness defines a continuous endomorphism by
\[
x\longmapsto x^\lambda,\qquad
 y\longmapsto f^{-1}y^\lambda f.
\]
The calculation in Section 2 used only word substitution, the two-cycle, and the three-cycle; it did not use injectivity or surjectivity. Thus it supplies the third identity in (27.1), with the explicit conjugator
\[
g_z=x^d f(z,x),\qquad d=(\lambda-1)/2.
\]
Section 27.1 now proves that this endomorphism is an automorphism. Consequently the identity map on pairs is an exact equality of the following two closed sets:
\[
H=
\{(\lambda,f)\in\widehat{\mathbb Z}^{\times}\times F':
 f(y,x)f(x,y)=1,\ 
 f(z,x)z^d f(y,z)y^d f(x,y)x^d=1\}.
\tag{27.3}
\]
In particular, for \(\lambda=1\), realization of the quadratic patterns only requires solving the two exact cycle equations in \(F'\). There is no additional invertibility gate once such a solution has been obtained.

### 27.3 The equivalent degree argument in the orbifold model

The same point has a useful form in \(\Gamma=C_2\amalg C_3\). Let \(a^2=b^3=1\), \(q=ab\). Any continuous endomorphism \(\beta\) of \(\Gamma\) with \(\beta(q)\) conjugate to \(q^\lambda\), \(\lambda\in\widehat{\mathbb Z}^{\times}\), is an automorphism. After an inner change, suppose \(\beta(q)=q^\lambda\). For any open subgroup U containing its compact image, q belongs to U. In \(U^{ab}\), the relation \(q^\lambda=\beta(a)\beta(b)\) gives
\[
6\lambda[q]=0,
\]
since the two factors have orders dividing two and three. Thus \(6[q]=0\).

The finite orbifold cover corresponding to U has a width-one cusp represented by q. If it had at least two cusps, its orbifold surface presentation would define a homomorphism \(U\to\widehat{\mathbb Z}\) taking q to one, a second oriented cusp to minus one, every cone generator to zero, and every handle generator to zero. This contradicts \(6[q]=0\). Hence there is exactly one cusp. Its width is one and the cusp-width sum equals the index, so U has index one. Compactness and Hopficity finish the proof as before.

For \(f\in F'\) satisfying the cycles at \(\lambda=1\), the formulas
\[
a\longmapsto f^{-1}a,\qquad b\longmapsto f^{-1}b
\]
define an endomorphism of \(\Gamma\), by the two order relations verified in Section 21, and fix q exactly. The orbifold argument therefore supplies invertibility directly. This agrees, under the explicit identification of Section 21, with the proof for F in Section 27.1.

These deductions do not construct a cycle solution with a prescribed nonzero quadratic value. The remaining full problem is precisely the nonemptiness of the cycle fibres in (23.5), equivalently the vanishing of suitable obstruction classes in (26.8). Removing a logically separate requirement does not settle that equation-solving problem.

## 28. A complete first abelian lifting step across all primes

The next argument goes beyond controlling separate pro-prime quotients. It supplies exact peripheral factorizations in every finite extension of a suitable relative quotient by an abelian kernel. The argument and its present limit are given separately.

### 28.1 A finite factorization-lifting lemma

Let \(p\ge5\), let \(Q=P\rtimes D\) be a finite group with P a p-group and \(p\nmid|D|\), and let a,b generate Q with \(a^2=b^3=1\). Put q=ab. Suppose \(m\in\operatorname{Aut}(Q)\) fixes D pointwise and fixes q. Let
\[
1\longrightarrow V\longrightarrow E\overset{\pi}{\longrightarrow}Q\longrightarrow1
\tag{28.1}
\]
be a finite extension with V abelian of order prime to p. Suppose \(a_0,b_0\in E\) lift a,b and satisfy \(a_0^2=b_0^3=1\); set \(q_0=a_0b_0\). Then there exist an E-conjugate A of \(a_0\) and an E-conjugate B of \(b_0\) such that
\[
\pi(A)=m(a),\qquad\pi(B)=m(b),\qquad AB=q_0.
\tag{28.2}
\]
In particular A and B retain the exact prescribed finite orders. Generation of E by A and B is not part of this assertion.

To prove the lemma, put \(W=[E,V]\), and pass first to \(\bar E=E/W\). Its kernel \(\bar V=V/W\) over Q is central. The inverse image of P is a central extension of a p-group by the abelian group \(\bar V\) of order prime to p. Averaging by \(|P|\) shows that this central extension splits; the same averaging, or \(\operatorname{Hom}(P,\bar V)=0\), shows that its complement to \(\bar V\) is unique. Denote this unique p-subgroup by \(P_0\). It is normal in \(\bar E\), and maps isomorphically to P.

Let \(E_D\) be the inverse image of D in \(\bar E\). Then
\[
\bar E=P_0\rtimes E_D.
\tag{28.3}
\]
The kernel \(\bar V\subset E_D\) centralizes \(P_0\), so the action of \(E_D\) on \(P_0\) factors through D. The automorphism m is D-equivariant on P. Therefore the formula
\[
\bar m|_{P_0}=m|_P,\qquad \bar m|_{E_D}=1
\tag{28.4}
\]
defines an automorphism of \(\bar E\). Here the first formula uses the displayed isomorphism \(P_0\cong P\).

Write \(\bar q_0=uv\) using (28.3). Since m fixes q and D pointwise, it fixes the P-component of q. Thus (28.4) fixes \(\bar q_0\) exactly. If \(\bar a_0=sv_a s^{-1}\) with \(s\in P_0\), \(v_a\in E_D\), then \(\bar m(\bar a_0)=m(s)v_a m(s)^{-1}\), an \(P_0\)-conjugate of \(\bar a_0\). Such a decomposition of \(\bar a_0\) exists by conjugacy of complements for its order-two subgroup and the normal p-group \(P_0\); this is the coprime complement lemma proved in Section 22. The same argument applies to \(\bar b_0\), whose order divides three.

Choose lifts in E of the resulting conjugators. They give conjugates A,B of \(a_0,b_0\), with the required images under \(\pi\), for which
\[
d=ABq_0^{-1}\in W.
\]
Write V additively, and let \(a'=m(a)\), \(b'=m(b)\) act on V by conjugation. Replacing A and B by \(vAv^{-1}\), \(wBw^{-1}\), respectively, changes d by
\[
(1-a')v+a'(1-b')w.
\tag{28.5}
\]
The image of (28.5) is exactly \(I_QV=[E,V]=W\). Indeed,
\[
(1-a')V+a'(1-b')V=(1-a')V+(1-b')V,
\]
and this subgroup is invariant under both generators a',b'; modulo it both generators act trivially. It is therefore precisely the augmentation submodule. Choose v,w so that (28.5) is \(-d\). This proves (28.2).

The proof includes kernels with factors two or three. Their orders need only be prime to the specified p. Thus it is not an application of coprime lifting with the deck group of order 864; it uses the normal p-subgroup of the particular quotient and then an exact correction in its coinvariants.

### 28.2 Finite-order local lifts with an invariant complement

The relative realization of Section 22 can be chosen so that the lemma applies. Fix one of the primes p and one prescribed \(a_p\in\mathbb F_{p^2}^{\times}\). Let \(m_{a_p}\) be the symplectic matrix (22.9), and let n be its order. Then \(n\mid p^2-1\), so n is prime to p.

The preimage of \(\langle m_{a_p}\rangle\) under the epimorphism
\[
B_p^{D_p}\twoheadrightarrow\operatorname{Sp}(V_p^{\mathrm{ab}})^{D_p}
\]
of Section 22 has pro-p kernel. The coprime complement lemma supplies an element u of order n mapping to \(m_{a_p}\). Extend u to \(\beta\in\operatorname{Aut}(\Gamma_p)\) by fixing the chosen complement \(D_p\). Thus \(\beta^n=1\), and \(\beta\) induces the identity on G.

The boundary correction in Section 22 gives an inner modification \(\alpha_0=\operatorname{Inn}(k)\beta\), \(k\in P_p\), fixing q. Because \(\beta^n=1\), we have \(\alpha_0^n=\operatorname{Inn}(t)\) for some \(t\in P_p\). This power fixes q, so t centralizes q and hence \(q^{24}\). The primitive centralizer computation gives \(t=(q^{24})^s\), \(s\in\mathbb Z_p\). Since \(\alpha_0\) fixes q, it commutes with all these inner powers. Therefore
\[
\alpha_p=\operatorname{Inn}\bigl((q^{24})^{-s/n}\bigr)\alpha_0
\tag{28.6}
\]
fixes q and satisfies \(\alpha_p^n=1\). Its compact homology action still has order n, so its order is exactly n. The division in (28.6) takes place only in \(\mathbb Z_p\), where n is a unit. Its abelian normalization parameter \(\nu\) from Section 21 is a homomorphism to \(\mathbb Z_p\); consequently \(n\nu(\alpha_p)=0\) forces \(\nu(\alpha_p)=0\). Thus its relative conjugator already lies in the commutator subgroup, with no further normalization needed.

There is also a complement \(D'_p\cong G\) fixed pointwise by \(\alpha_p\). To see this, form
\[
\Gamma_p\rtimes\langle\alpha_p\rangle
\longrightarrow G\times C_n.
\]
Its kernel is \(P_p\), and the finite quotient has order prime to p. Take a complement, then conjugate its subgroup over \(1\times C_n\) to the existing subgroup \(\langle\alpha_p\rangle\) using the same coprime conjugacy theorem. The intersection of the adjusted complement with \(\Gamma_p\) is \(D'_p\). The complement maps isomorphically onto \(G\times C_n\); its two direct factors commute. This proves the assertion.

Choose an open characteristic subgroup of \(P_p\), invariant under the deck action and \(\alpha_p\), small enough to retain the prescribed mod-p homology action. The resulting finite quotient is
\[
Q=P\rtimes D'_p,
\]
and the induced automorphism m fixes \(D'_p\) pointwise and q. Its images of a and b have orders dividing two and three and generate Q. This is a concrete finite quotient to which Section 28.1 applies, retaining the specified quadratic value.

### 28.3 Every single finite abelian extension has an exact weak lift

Let Q be the quotient just obtained. Suppose \(\pi_E:\Gamma\twoheadrightarrow E\) is any finite quotient mapping compatibly onto Q, and the kernel V of \(E\to Q\) is abelian. Put \(a_0=\pi_E(a)\), \(b_0=\pi_E(b)\), \(q_0=\pi_E(q)\). Write \(V=V_p\times V_{p'}\) for its p-primary and prime-to-p parts.

Let \(E_p=E/V_{p'}\). Its composite map to G has p-group kernel. By the definition of \(\Gamma_p\), the original map from \(\Gamma\) to \(E_p\) factors through \(\Gamma_p\). Composing with the actual automorphism \(\alpha_p\) gives a homomorphism to \(E_p\) lifting m, fixing the image of \(q_0\), and taking the images of a and b to conjugates of themselves. Moreover the conjugators can be chosen in \(P_p\): \(\alpha_p\) fixes the complement \(D'_p\), and each of the order-two and order-three elements is \(P_p\)-conjugate into that complement. Their images in Q are therefore P-conjugators.

Lift these two conjugators from \(E_p\) to E, and use them to form conjugates A,B of \(a_0,b_0\). Their images under \(E\to Q\) are \(m(a),m(b)\), and
\[
d=ABq_0^{-1}\in V_{p'}.
\tag{28.7}
\]
It remains to show that \(d\in I_QV_{p'}\). Pass to
\[
\bar E_{p'}=(E/V_p)/[E/V_p,V_{p'}].
\]
This has central prime-to-p kernel, so (28.3)–(28.4) define an automorphism \(\bar m\) fixing the image of \(q_0\). Its normal p-subgroup \(P_0\) maps isomorphically to P. The image of either chosen conjugator from E lies over P, and therefore differs from the unique lift in \(P_0\) of its Q-image by a central element. Its conjugation action is exactly that of this unique \(P_0\)-lift.

There is no ambiguity arising from choosing a different P-conjugator in Q. Indeed, the quotient of two P-conjugators carrying a to \(m(a)\) belongs to \(C_P(a)\). Its unique lift in \(P_0\) centralizes the image of \(a_0\): their commutator lies in the normal subgroup \(P_0\), but maps trivially to Q, so it lies also in the central prime-to-p kernel and must be one. The identical argument applies to b. Consequently the images of our specific A,B in \(\bar E_{p'}\) agree with \(\bar m(\bar a_0),\bar m(\bar b_0)\). Their product is \(\bar q_0\), proving the required assertion about (28.7).

Now correct A and B by conjugating with elements of \(V_{p'}\), using (28.5). This kills d exactly, and does not change their images in \(E_p\). Thus the resulting pair defines an actual homomorphism
\[
\widetilde m:\Gamma\longrightarrow E
\tag{28.8}
\]
which lifts \(m\circ(\Gamma\to Q)\), fixes \(q_0\), and sends a and b to conjugates of \(a_0,b_0\), respectively. This proves the assertion for every finite abelian kernel, including kernels with more than one primary component.

The new proven scope is therefore the survival of the prescribed local quadratic action through every one-step finite abelian extension of the specified Q. The map in (28.8) is a weak lift; generation of E is not asserted. Iteration through successive layers, and compatibility across a cofinal full system, remain unproved. A first lifted factorization need not retain a quotient of the form \(P\rtimes D\) with the automorphism fixing D. Consequently the lemma cannot simply be iterated by repeating its hypotheses. These precise issues remain within the full obstruction (26.8).

## 29. Simultaneous abelian lifts and normalized cycle solutions

The previous construction can be made simultaneously for any finite set of the specified primes. It also gives a full profinite quotient, with an abelian kernel involving every prime, on which the exact cycle equations have the required values.

### 29.1 Finite-order simultaneous local data

Fix a finite set \(S\subset\{p:p\equiv5\pmod{12}\}\) and bits \(\varepsilon_p\). Choose \(a_p=1\) for bit zero, and choose a generator of the Sylow 2-subgroup of \(\mathbb F_{p^2}^{\times}\) for bit one. The latter is a nonsquare: in a cyclic group its exponent relative to a generator is the odd part of the group order. Thus every \(m_{a_p}\) has order a power of two.

Use Section 28.2 to obtain \(\alpha_p\) on \(\Gamma_p\), fixing q and inducing the identity on G, with these prescribed compact homology matrices and finite 2-power orders. Their product on the fibre product \(\Gamma_S\) of Section 22 is an automorphism \(\alpha\) of finite 2-power order n. Its kernel over G is \(\prod_{p\in S}P_p\), a product of pro-p groups with primes different from two and three.

The coprime complement argument of Section 28.2 applies to this product kernel as well. One can prove the needed version by the same finite induction as in Section 22: choose an invariant elementary abelian subgroup in the center of a finite nilpotent kernel, use averaging for that prime, and continue in the quotient; compactness gives the profinite statement. In the extension by \(G\times C_n\), every prime of the kernel is prime to the order of this quotient. Therefore \(\Gamma_S\) has a complement \(D\cong G\) fixed pointwise by \(\alpha\).

Choose sufficiently small characteristic finite quotients of the groups \(P_p\). This gives a finite quotient
\[
Q=P\rtimes D,\qquad P=\prod_{p\in S}P(p),
\tag{29.1}
\]
where each \(P(p)\) is a p-group, and an induced automorphism m fixing D pointwise and q. The quotient retains every prescribed compact homology matrix. There are actual conjugators \(k_a,k_b\in\prod_{p\in S}P_p\) satisfying
\[
\alpha(a)=k_a a k_a^{-1},\qquad
\alpha(b)=k_b b k_b^{-1}.
\tag{29.2}
\]
Indeed, a and b are conjugate by that product kernel into the fixed complement D, by coprime conjugacy of complements. Write \(s_a,s_b\in P\) for the images of these fixed conjugators in Q. Their p-components come from the corresponding actual \(\alpha_p\)-conjugators.

### 29.2 A single finite abelian extension over the product quotient

Let \(E\twoheadrightarrow Q\) be any finite quotient extension of \(\Gamma\to Q\), with finite abelian kernel V. Choose lifts in E of \(s_a,s_b\) and use them to form conjugates A,B of the original \(a_0,b_0\). Then \(ABq_0^{-1}\in V\). We prove
\[
ABq_0^{-1}\in I_QV.
\tag{29.3}
\]
This reduces the problem to the explicit correction (28.5).

Pass to \(E/[E,V]\), whose kernel is central, and then consider each primary component of that central kernel. Let its prime be \(\ell\). If \(\ell\notin S\), the proof of (28.3)–(28.4) applies with the whole nilpotent P: the central extension over P splits with a unique subgroup mapping isomorphically to P, since \(|P|\) is invertible on the central kernel. The automorphism m lifts by fixing the inverse image of D. It fixes q. Any two P-conjugators with the same effect on a, or on b, act identically on its specified lift, because the difference lifts into the normal copy of P and has commutator in its trivial intersection with the central kernel. Thus the specific conjugators \(s_a,s_b\) also give product \(q_0\).

If \(\ell\in S\), put
\[
P_{\ne\ell}=\prod_{p\in S,\,p\ne\ell}P(p).
\]
The central extension over \(P_{\ne\ell}\) has a unique subgroup mapping isomorphically to \(P_{\ne\ell}\), again by coprime averaging. This subgroup is normal in the whole central extension. Quotient by it. The resulting finite group is an extension of \(P(\ell)\rtimes D\) by the central \(\ell\)-group, so its kernel over G is an \(\ell\)-group. The original map from \(\Gamma\) therefore factors through \(\Gamma_\ell\).

Compose that map with the actual automorphism \(\alpha_\ell\). It fixes q exactly. Its conjugators have Q-images equal to the \(\ell\)-components of \(s_a,s_b\), by (29.2). Since the remaining kernel is central, any other lifts of these same Q-images give exactly the same conjugation action. Our chosen A,B therefore have product \(q_0\) in this quotient. The central \(\ell\)-kernel injects into the quotient, because its intersection with the removed subgroup \(P_{\ne\ell}\) is trivial. Thus its component of the product defect was already zero.

All primary components of the central defect have now been shown to vanish. This proves (29.3). Conjugate A,B by suitable elements of V using (28.5), and obtain
\[
A^2=B^3=1,\qquad AB=q_0,
\tag{29.4}
\]
with their prescribed Q-images. Thus every such single finite abelian extension has an exact weak factorization lift for the simultaneous finite quadratic pattern.

### 29.3 Explicit normalization into the commutator subgroup

The weak factorization (29.4) defines a homomorphism \(\Gamma\to E\) and a common conjugator
\[
f_E=a_0A,
\qquad A=f_E^{-1}a_0,
\qquad B=f_E^{-1}b_0.
\tag{29.5}
\]
The identity \(B=f_E^{-1}b_0\) follows from \(AB=a_0b_0\) and \(A^2=1\). The element \(f_E\) lies in the image \(F_E\) of F, since its image in \(S_3\) is trivial. The two order relations in (29.4) are exactly the two-cycle and three-cycle equations for \(f_E\), under the fixed conjugation actions of a and b from Section 21.

There is an explicit way to put \(f_E\) in \(F_E'\). Let \(\bar x,\bar y\) generate \(M=F_E^{ab}\), a quotient of \(\widehat{\mathbb Z}^2\), and write the class of \(f_E\) as \(u\bar x+v\bar y\). The two-cycle implies
\[
(u+v)(\bar x+\bar y)=0.
\]
Apply the cyclic deck action \(\bar x\mapsto\bar y\mapsto-\bar x-\bar y\). It gives \((u+v)\bar x=0\), and hence also \((u+v)\bar y=0\). Thus the class of \(f_E\) is \(u(\bar x-\bar y)\).

Conjugate the whole homomorphism by \(q_0^{2t}=x_0^{-t}\). It still fixes \(q_0\), and its new common conjugator is, by direct multiplication,
\[
f_{E,t}=y_0^{-t}f_E x_0^t.
\tag{29.6}
\]
Its abelian class is \((u+t)(\bar x-\bar y)\). Taking \(t=-u\) therefore puts it in \(F_E'\). Since \(F\twoheadrightarrow F_E\), this derived subgroup is exactly the image of \(F'\).

The normalization does not change any of the prescribed quadratic values. On the conductor-twelve homology component it multiplies the chosen multiplier by the deck scalar \(\zeta_p^{-t}\). Every twelfth root in \(\mathbb F_{p^2}\), for the primes under consideration, is a square: \(24\mid p^2-1\). Equations (14.7)–(14.11) therefore give zero quadratic character to this inner adjustment. The finite quotient action may be changed by this explicitly described inner automorphism, but every requested bit is preserved.

### 29.4 An all-prime relative abelian quotient

Let N be the kernel of \(\Gamma\to Q\) in (29.1), and put
\[
\Gamma^{\mathrm{ab}/Q}=\Gamma/\overline{[N,N]}.
\tag{29.7}
\]
Its kernel over Q is the full profinite abelianization of the finite-index free profinite group N. In particular it includes every prime direction, not just the primes in S.

The finite quotients of (29.7) over Q form a directed system of the finite abelian extensions considered in Section 29.2. By Section 29.3, for each such quotient E the set of elements of \(F'\) whose images satisfy both cycles in E and have the prescribed finite quadratic pattern is a nonempty clopen subset of \(F'\). For finitely many E's, take a common quotient refinement of (29.7); its kernel over Q is still abelian, and its nonempty set is contained in all the others. Compactness therefore supplies an actual \(f\in F'\) such that
\[
f(y,x)f(x,y),\qquad f(z,x)f(y,z)f(x,y)
\quad\text{both belong to }\overline{[N,N]},
\tag{29.8}
\]
and whose prescribed conductor-twelve quadratic pattern is \((\varepsilon_p)_{p\in S}\).

Equivalently the formulas of Section 21 define an actual continuous endomorphism of (29.7), fixing q and inducing an inner modification of m on Q. To check the factorization through (29.7), the map from \(\Gamma\) sends N into the abelian kernel over Q, because its induced map on Q is an automorphism. It therefore kills \([N,N]\). No automorphism assertion about this quotient endomorphism is needed here.

This gives exact simultaneous cycles on a full profinite quotient whose kernel over Q is abelian at every prime. The remaining defects in (29.8) lie in the specified closed normal subgroup \(\overline{[N,N]}\subseteq L'\subseteq F'\). Their equality to one in F has not been proved. The family of quotients (29.7), with this N fixed, is a single abelian layer over Q and is not a cofinal full tower. Consequently this construction still does not supply an element of a nonzero full sign fibre (23.5).

The containment \(\overline{[N,N]}\subseteq F''\), included in an earlier version of the final paragraph, was incorrect; the root reader identified this specific error. Here is its exact class-two detector. Since N has finite index, choose a positive integer d with \(x^d,y^d\in N\). Then \([x^d,y^d]\in\overline{[N,N]}\), and its image in \(\gamma_2(F)/\gamma_3(F)\cong\widehat{\mathbb Z}\) is \(d^2\) times the positive commutator generator. This is nonzero, whereas \(F''\) maps to zero. Equivalently, choose a prime \(\ell\nmid d\) and use the explicit morphism
\[
F\longrightarrow\operatorname{UT}_3(\mathbb F_\ell),\qquad
x\longmapsto I+E_{12},\quad y\longmapsto I+E_{23}.
\]
It kills \(F''\), since the target has central commutator subgroup, but sends \([x^d,y^d]\) to \(I+d^2E_{13}\ne I\). Thus the corrected inclusions above are the ones used in this record; the exact cycle statement (29.8) is unaffected.

## 30. The modular elliptic-point character is exactly cyclotomic

This is an alternative full profinite construction, tested independently of the conductor-twelve homology construction. It gives an actual character of H, but the explicit central lift below computes that character and proves its restriction to H₁ is zero.

### 30.1 Extending every element of H to the modular free product

Retain \(\Gamma=\langle a,b\mid a^2=b^3=1\rangle_{\mathrm{prof}}\), \(q=ab\), \(x=q^{-2}\), and \(y=(ba)^{-2}\) from Section 21. For \(h=(\lambda,f)\in H\), put \(d=(\lambda-1)/2\). There is an automorphism
\[
\alpha_h(a)=f^{-1}a,
\qquad
\alpha_h(b)=f^{-1}y^{-d}b,
\qquad
\alpha_h(q)=q^\lambda.
\tag{30.1}
\]
Here are the checks for general λ. Conjugation by a interchanges x and y, and conjugation by b sends \(x\mapsto y\mapsto z\mapsto x\). The two-cycle gives \((f^{-1}a)^2=1\). The cube of the second image is
\[
f^{-1}y^{-d}f(y,z)^{-1}z^{-d}f(z,x)^{-1}x^{-d}=1,
\]
which is the inverse three-cycle after a cyclic rearrangement. Also \(af^{-1}=fa\), and \(ay^{-d}=x^{-d}a\), so the product of the first two images is \(x^{-d}q=q^\lambda\). The restriction to F sends x to \(x^\lambda\). Since \(ba=aqa\), it sends ba to \(f^{-1}(ba)^\lambda f\), and therefore sends y to \(f^{-1}y^\lambda f\). It is the given automorphism of F. Its action on \(\Gamma/F=S_3\) is the identity, so (30.1) is an automorphism of Γ.

The extension is unique among automorphisms with this restriction and trivial action on \(S_3\). Indeed, the difference of two such extensions fixes F pointwise; for every \(\gamma\in\Gamma\), the element \(\beta(\gamma)\gamma^{-1}\) belongs to F and centralizes F, so is one by its trivial center. Consequently \(h\mapsto\alpha_h\) is a continuous homomorphism.

The two-cycle also gives a unique \(g_h\in F\) with
\[
f=\sigma(g_h)^{-1}g_h,
\qquad
\alpha_h(a)=g_h^{-1}ag_h.
\tag{30.2}
\]
Existence is the triviality of \(H^1(C_2,F)\) for the swap action, and uniqueness follows from \(C_\Gamma(a)=\langle a\rangle\), whose intersection with F is trivial. These facts follow from the finite-subgroup conjugacy and malnormality statements for free profinite products; a primary opened locator is Lochak–Schneps, *A cohomological interpretation of the Grothendieck–Teichmüller group*, Invent. Math. 127 (1997), Proposition 3(i), printed p.574, and Proposition 5(b),(c), printed p.576, with its application to the swap extension in Section 2. URL: https://webusers.imj-prg.fr/~pierre.lochak/textes/inventiones.pdf. No pentagon enters (30.2).

The function \(h\mapsto g_h\) is continuous: its graph is the closed solution graph of (30.2), and a continuous bijection from a compact space to a Hausdorff space is a homeomorphism. Uniqueness gives the exact cocycle convention
\[
g_{hk}=g_h\,\alpha_h(g_k).
\tag{30.3}
\]

### 30.2 The PSL₂ quotient and its unique projective conjugator

Let \(p\equiv5\pmod{12}\), and define
\[
A_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\quad
B_0=\begin{pmatrix}0&-1\\1&1\end{pmatrix},
\quad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
Their projective classes give a surjection
\[
\pi_p:\Gamma\twoheadrightarrow\operatorname{PSL}_2(\mathbb F_p),
\qquad a\mapsto[A_0],\quad b\mapsto[B_0],\quad q\mapsto[T].
\tag{30.4}
\]
Surjectivity follows because T and its conjugate by \(A_0\) give the two elementary unipotent subgroups. Put \(\mu=\lambda\bmod p\). There is a unique \(M_h\in\operatorname{PGL}_2(\mathbb F_p)\) with
\[
\pi_p\alpha_h=\operatorname{Ad}(M_h)\pi_p.
\tag{30.5}
\]
This assertion includes stability of the kernel of (30.4), and can be checked without assuming that stability. Choose determinant-one lifts A₁,B₁ of \(\pi_p\alpha_h(a),\pi_p\alpha_h(b)\), respectively, with \(\operatorname{tr}B_1=1\) and \(A_1B_1=-T^\mu\). The first lift has trace zero. Write
\[
A_1=\begin{pmatrix}r&v\\w&-r\end{pmatrix}.
\]
Then \(B_1=A_1T^\mu\), so \(1=\operatorname{tr}B_1=\mu w\). The determinant gives \(v=-\mu(1+r^2)\). Direct multiplication now gives (30.5), with
\[
M_h=T^{\mu r}\begin{pmatrix}\mu&0\\0&1\end{pmatrix}.
\tag{30.6}
\]
Both generator equations hold. Their common projective centralizer is trivial, proving uniqueness. Thus \(h\mapsto M_h\) is a continuous homomorphism.

Put
\[
N_h=\pi_p(g_h)M_h\in\operatorname{PGL}_2(\mathbb F_p).
\tag{30.7}
\]
Equations (30.2) and (30.5) show that Nₕ centralizes \([A_0]\). Equations (30.3) and (30.5) give \(N_{hk}=N_hN_k\). Since \(-1\) is a square in \(\mathbb F_p\), A₀ has two distinct eigenlines over \(\mathbb F_p\). Its projective centralizer permutes these two lines. Therefore that permutation gives an actual continuous character
\[
\chi_p:H\longrightarrow\mathbb F_2.
\tag{30.8}
\]
For geometric context, the inverse image of a point stabilizer under (30.4) is the profinite modular subgroup of index p+1. Its two order-two elliptic classes correspond to the two roots of \(t^2=-1\); the permutation in (30.8) is their permutation. The algebraic construction (30.7) is already sufficient to define the character.

### 30.3 A central lift computes the character on all of H

Use the explicit central amalgam
\[
\widetilde\Gamma=
\langle A,B,\epsilon\mid
\epsilon^2=1,\ \epsilon\text{ central},\ A^2=B^3=\epsilon\rangle_{\mathrm{prof}}
\longrightarrow\Gamma,
\tag{30.9}
\]
with \(A\mapsto a\), \(B\mapsto b\), and \(\epsilon\mapsto1\). Write
\[
Q=AB,\qquad X=Q^{-2},\qquad Y=(BA)^{-2},\qquad Z=(XY)^{-1}.
\]
The map from F with generators x,y to \(\widetilde\Gamma\) sends x,y to X,Y. Its composite with (30.9) is the identity embedding of F, so it is injective. Denote the image of f by \(\widetilde f=f(X,Y)\). Direct multiplication in (30.9) gives
\[
AXA^{-1}=Y,\quad AYA^{-1}=X,
\qquad BXB^{-1}=Y,\quad BYB^{-1}=\epsilon Z,
\quad BZB^{-1}=\epsilon X.
\tag{30.10}
\]
Since \(f\in F'\), multiplying either argument of f by a central element has no effect. Thus the conjugates of \(\widetilde f\) under B and \(B^2\) are exactly \(f(Y,Z)\) and \(f(Z,X)\).

Define
\[
\widetilde\alpha_h(A)=\epsilon^d\widetilde f^{-1}A,
\qquad
\widetilde\alpha_h(B)=\epsilon^d\widetilde f^{-1}Y^{-d}B,
\qquad
\widetilde\alpha_h(\epsilon)=\epsilon.
\tag{30.11}
\]
The square of the first image is ε. For the cube of the second, (30.10) supplies one additional factor \(\epsilon^{-d}\), because the successive images of Y are \(Y,\epsilon Z,X\). The total central factor is \(\epsilon^{3d-d+1}=\epsilon\), and the remaining factor is the inverse three-cycle from Section 30.1. Hence its cube is ε. The two images have product \(Q^\lambda\), because the two factors \(\epsilon^d\) cancel and the same two-cycle calculation gives \(X^{-d}Q\). Therefore (30.11) is an actual continuous endomorphism lifting (30.1), and
\[
\widetilde\alpha_h(Q)=Q^\lambda.
\tag{30.12}
\]
No automorphism assertion about (30.11) is needed.

There is a representation \(\widetilde\pi_p:\widetilde\Gamma\to\operatorname{SL}_2(\mathbb F_p)\) sending A,B,ε to \(A_0,B_0,-I\). Under it, \(Q\mapsto-T\). The two homomorphisms
\[
\widetilde\pi_p\widetilde\alpha_h,
\qquad
\operatorname{Ad}(M_h)\widetilde\pi_p
\]
have the same projectivization. Their values on B have cube \(-I\), so they agree on B: changing the sign of a lift changes its cube. Their values on Q agree as well, by (30.12) and (30.6), since λ is odd. Consequently they agree on A.

The lifted version of (30.2) gives
\[
\widetilde\alpha_h(A)
=\epsilon^d\widetilde g_h^{-1}A\widetilde g_h.
\]
Using the agreement just proved, and setting \(\widetilde N_h=\widetilde\pi_p(\widetilde g_h)M_h\) in \(\operatorname{GL}_2(\mathbb F_p)\), yields
\[
\widetilde N_h A_0\widetilde N_h^{-1}=(-1)^dA_0.
\tag{30.13}
\]
When d is even this preserves each eigenline; when d is odd it interchanges them. Thus the exact character formula is
\[
\boxed{\displaystyle\chi_p(h)=\frac{\lambda(h)-1}{2}\pmod2.}
\tag{30.14}
\]
It holds on the whole of H, for every p under consideration. In particular \(\chi_p|_{H_1}=0\), and subtracting its standard cyclotomic character gives the zero character on H. This excludes this explicitly constructed elliptic-point route as a source of the required nonzero H₁ values. It does not impose any additional relation on the different conductor-twelve characters \(\theta_p\).

## 31. Every finite Frattini extension of the selected quotient admits a proper lift

The local construction also passes every finite Frattini extension of Q in (29.1). This result includes nonabelian nilpotent kernels. Its proof does not rely on an iteration of the abelian lemma.

### 31.1 An elementary finite-group fact

Let \(\pi:E\twoheadrightarrow Q\) be a finite epimorphism with kernel \(V\subseteq\Phi(E)\), and let \(P\lhd Q\) be nilpotent. Put \(R=\pi^{-1}(P)\). Then R is nilpotent, and each of its Sylow subgroups is normal in E.

Indeed, fix a prime ℓ and a Sylow subgroup \(R_\ell\) of R. Its image in \(R/V=P\) is the unique Sylow ℓ-subgroup of P. For \(e\in E\), the subgroups \(R_\ell^e\) and \(R_\ell\) therefore lie in the same group \(R_\ell V\) and are Sylow subgroups of that group. Sylow conjugacy gives an element of \(R_\ell V\) conjugating one to the other; after removing its \(R_\ell\)-component this is an element of V. Hence
\[
E=N_E(R_\ell)V.
\]
Since \(V\subseteq\Phi(E)\), a subgroup whose product with V is E is E itself: a proper one would lie in a maximal subgroup containing V. Thus \(N_E(R_\ell)=E\). This holds for every prime, so R is the direct product of its normal Sylow subgroups.

### 31.2 Applying the prime components to Γ

Let \(Q=P\rtimes D\), with \(D\cong G\), and let m be the simultaneous finite quotient automorphism from Section 29.1. Thus \(P=\prod_{p\in S}P(p)\), m fixes D and q, and its p-component is induced by the actual automorphism \(\alpha_p\) of \(\Gamma_p\).

Take any finite quotient \(\pi_E:\Gamma\twoheadrightarrow E\) mapping compatibly onto Q, with \(V=\ker(E\to Q)\subseteq\Phi(E)\). By Section 31.1, the kernel R of the composite \(E\to Q\to G\) is nilpotent. For every prime ℓ dividing \(|R|\), define
\[
E_\ell=E/\prod_{r\ne\ell}R_r.
\tag{31.1}
\]
Its kernel over G is an ℓ-group. There is a canonical isomorphism
\[
E\ \xrightarrow{\ \sim\ }\ \prod_G E_\ell.
\tag{31.2}
\]
Injectivity follows from the trivial intersection of the removed Sylow products. For surjectivity, lift the common G-image of a tuple to e in E; the remaining tuple is in \(\prod_\ell R_\ell=R\), and has a unique preimage there. This also proves (31.2) directly in the presence of nonsplit extensions.

For \(p\in S\), the map \(\Gamma\to E_p\) factors through \(\Gamma_p\), because its kernel over G is a p-group. Compose this factor map with \(\alpha_p\). For primes \(\ell\notin S\), keep the original map \(\Gamma\to E_\ell\). All these maps have the original G-component, and therefore (31.2) combines them into a homomorphism
\[
\beta_E:\Gamma\longrightarrow E.
\tag{31.3}
\]
It fixes \(q_0=\pi_E(q)\), since each component does. It lifts \(m\circ(\Gamma\to Q)\), because the selected prime components induce precisely the specified maps on \(P(p)\rtimes D\), and all other components induce the identity on G. Moreover it is surjective: its image surjects onto Q, and V is contained in the Frattini subgroup of E.

The images \(A=\beta_E(a)\), \(B=\beta_E(b)\) consequently satisfy
\[
A^2=B^3=1,\qquad AB=q_0,
\]
and generate E. The common element \(f_E=a_0A\) satisfies both finite cycle equations, and the explicit normalization (29.6) puts it in the image of \(F'\) while preserving all selected quadratic values. Thus every finite Frattini extension of the specified Q has a proper normalized cycle lift with the requested finite pattern.

### 31.3 Exact scope

The hypothesis \(\ker(E\to Q)\subseteq\Phi(E)\) is used precisely in the normalizer argument of Section 31.1 and the generation argument of Section 31.2. This result addresses every such finite extension, and does not require its kernel to be abelian. It does not cover arbitrary finite extensions of Q.

For comparison, a minimal subgroup \(U\le E\) surjecting onto Q has \(U\cap\ker(E\to Q)\subseteq\Phi(U)\): otherwise a proper subgroup of U would still surject. However this statement does not place the prescribed element \(q_0\) in U. Choosing a minimal supplement and applying (31.3) there therefore does not, by itself, supply the required map with q-image exactly \(q_0\). The q-image requirement cannot be dropped in the compactness step (29.8).

The remaining finite systems include extensions through nonabelian simple chief factors and extensions whose normal kernel is not nilpotent. No cofinality assertion for the Frattini extensions is made. The actual full sign fibres (23.5) remain unproved.

## 32. A single homology refinement forces generation in the preceding finite quotient

There is a separate useful strengthening of the full automatic-surjectivity argument in Section 27. It explains why finite weak lifts are sufficient for the inverse-limit existence goal and identifies one finite refinement that detects a failure of generation.

Let \(\pi_E:\Gamma\twoheadrightarrow E\) be any finite quotient, with kernel N, and fix a prime \(\ell>3\). Set
\[
E^+=\Gamma/\overline{[N,N]N^\ell}.
\tag{32.1}
\]
The group N is finitely generated and virtually free profinite; hence its mod-ℓ abelianization is finite, and (32.1) is a finite quotient mapping onto E. Any homomorphism
\[
\beta:\Gamma\longrightarrow E^+,
\qquad \beta(q)=\pi_{E^+}(q),
\tag{32.2}
\]
has image surjecting onto E.

To prove this, let H be its image in E and put \(U=\pi_E^{-1}(H)\). Then \(q\in U\), and the map (32.2) has image in \(U/\overline{[N,N]N^\ell}\). In the mod-ℓ abelianization of this group the images of a and b are zero, since their orders divide two and three. Their product is the image of q, so that image is zero as well.

On the other hand,
\[
\overline{[N,N]N^\ell}\subseteq\overline{[U,U]U^\ell},
\]
so q is zero in \(U^{ab}\otimes\mathbb F_\ell\). The finite orbifold cover associated to U has a width-one cusp corresponding to q. If U were proper, it would have another cusp: the sum of all cusp widths is \([\Gamma:U]\), and one width-one cusp alone gives index one. In the standard abelianization presentation of this orbifold group, the cone generators have orders dividing two or three, and the only relation on the cusp classes is their sum. After reduction modulo \(\ell>3\), the cone classes vanish. With at least two cusps, the width-one cusp class is therefore nonzero. Equivalently, send that cusp to 1, a second cusp to −1, every other cusp to zero, and every handle and cone generator to zero; the presentation defines a homomorphism to \(\mathbb F_\ell\) detecting q. This contradicts its vanishing above. Hence H=E.

In particular a coherent family of finite weak maps satisfying the exact q condition already has surjective images in every preceding finite quotient. This result supplies no missing finite solution: (32.2) still has to exist. Applied to the actual full cycle solution, it recovers the generation part of Section 27 by a finite refinement argument.

## 33. Proper lifting through a noncentral abelian minimal normal subgroup

Here the quotient need not have the special form of Q in Section 29. This is a finite lifting result which can be used at an individual chief step.

Let E be a finite quotient of Γ, with its generating pair \(a_0,b_0\), and put \(q_0=a_0b_0\). Let \(V\lhd E\) be a minimal normal subgroup which is abelian and not central, and write \(R=E/V\). Thus V is an irreducible nontrivial \(\mathbb F_\ell[R]\)-module for some prime ℓ, and
\[
I_RV=V.
\tag{33.1}
\]
Let \(a_1,b_1\in R\) generate R, be conjugate in R to the images of \(a_0,b_0\), respectively, and satisfy \(a_1b_1=\bar q_0\). There are lifts A,B in E, conjugate in E to \(a_0,b_0\), respectively, with
\[
AB=q_0,\qquad \langle A,B\rangle=E.
\tag{33.2}
\]

First count all lifts with the stated conjugacy and product conditions, without requiring generation. The intersection of the E-class of \(a_0\) with the coset over \(a_1\) is a disjoint union of \(t_a\) V-conjugacy classes. Each has size \(|V|/|C_V(a_0)|\). The integer \(t_a\) is independent of the choice of \(a_1\) within its R-class: conjugating by a lift of an R-conjugator gives a bijection of these intersections and of their V-orbits. Define \(t_b\) in the same way.

For a fixed pair of such V-orbits, choose representatives A′,B′. Their product differs from \(q_0\) by an element of V. Conjugating them by \(u,v\in V\) changes that difference by
\[
(1-a_1)u+a_1(1-b_1)v.
\tag{33.3}
\]
The image of this linear map is \(I_RV=V\), since \(a_1,b_1\) generate R. Each target consequently has \(|V|\) parameter pairs. Two parameter pairs give the same pair of conjugates exactly when their differences lie in the two centralizers, of orders \(|C_V(a_0)|\), \(|C_V(b_0)|\). Thus the total number of pairs with all the required properties except generation is
\[
L=t_at_b\frac{|V|}{|C_V(a_0)|\,|C_V(b_0)|}.
\tag{33.4}
\]
In particular it is independent of the chosen generating pair \(a_1,b_1\) in these classes with product \(\bar q_0\).

For any such pair A,B, let \(J=\langle A,B\rangle\). It surjects onto R, so \(JV=E\). The subgroup \(J\cap V\) is normalized by J and, because V is abelian, by V. It is therefore normal in E. Minimal normality gives \(J\cap V=1\) or V. The second case gives J=E. In the first case J is a complement to V.

A complement J contributes a nongenerating pair precisely when it contains \(q_0\), and the unique lifts in J of \(a_1,b_1\) lie in the E-classes of \(a_0,b_0\). The latter two conditions depend only on the R-classes of \(a_1,b_1\): conjugation by a lift inside J of an R-conjugator identifies the unique corresponding lifts. Thus the number C of complements contributing a nongenerating pair is independent of the selected generating pair in R. Each such complement contributes exactly one pair.

The number of generating lifts is therefore \(L-C\), the same for every admissible quotient pair. For the original quotient pair \((\bar a_0,\bar b_0)\), the original pair \((a_0,b_0)\) is one generating lift. Hence \(L-C\ge1\), proving (33.2).

For completeness, a central minimal normal subgroup also has an immediate lifting argument when its extension splits. Such a subgroup is \(V=C_\ell\), and a splitting identifies \(E=V\times R\). Write the original map as \((\psi,\pi_R):\Gamma\to V\times R\), and let \(\beta_R:\Gamma\twoheadrightarrow R\) be the map defined by \(a_1,b_1\). Then
\[
\gamma\longmapsto(\psi(\gamma),\beta_R(\gamma))
\tag{33.5}
\]
is a lift with the required product and classes. It is proper. Otherwise its image would be a complement, the graph of a character \(\eta:R\to V\), and \(\psi=\eta\beta_R\). The maps \(\pi_R\) and \(\beta_R\) induce the same map from \(\Gamma^{ab}\) to \(R^{ab}\), because their generator images are conjugate. Consequently \(\eta\beta_R=\eta\pi_R\), contradicting generation by the original map to E.

Finally, a central subgroup of prime order which is not contained in \(\Phi(E)\) has a complement: choose a maximal subgroup missing it, whose product with it is E and whose intersection with it is trivial. Thus the central abelian steps left outside these two arguments are exactly the central Frattini steps. Section 31 handles all Frattini extensions over the special initial Q, but has not shown that arbitrary preceding choices of quotient lifts pass every later central Frattini step. No iteration through a cofinal full tower is claimed here.

## 34. A class of nonsolvable kernel extensions also lifts by an explicit automorphism

Let \(Q=P\rtimes D\) and m be as in Section 29.1. Consider a finite extension \(E\twoheadrightarrow Q\) with centerless kernel N. The extension gives an outer action \(Q\to\operatorname{Out}(N)\). When its restriction to P is trivial, m lifts to an explicit automorphism of E fixing the prescribed q-image and preserving the two elliptic conjugacy classes.

To construct it, put \(E_P=\pi^{-1}(P)\) and
\[
P_0=C_{E_P}(N).
\tag{34.1}
\]
The map \(P_0\to P\) is an isomorphism. Its kernel is \(Z(N)=1\). For surjectivity, choose a lift e of any element of P. Its action on N is inner by the stated outer-action hypothesis, so multiplying e by the inverse of the corresponding element of N puts it in the centralizer. Also P₀ is normal in E, since both N and \(E_P\) are normal. In fact \(E_P=N\times P_0\).

Let \(E_D=\pi^{-1}(D)\). Unique multiplication gives
\[
E=P_0\rtimes E_D.
\tag{34.2}
\]
The intersection is trivial by its image in \(P\cap D\), and the product is all of E because it maps onto Q and contains N. Conjugation by \(E_D\) on P₀ factors through D. The given map \(m|_P\) is D-equivariant, since m fixes D pointwise. Transport it to P₀ through (34.1), and define
\[
\widetilde m(ue)=m_P(u)e,
\qquad u\in P_0,\ e\in E_D.
\tag{34.3}
\]
This is an automorphism, with inverse obtained by replacing \(m_P\) by its inverse. If \(q_0=ue\), its Q-image has unique components \(\bar u\in P\), \(\bar e\in D\). Since m fixes that image, \(m_P(\bar u)=\bar u\), and the isomorphism (34.1) gives \(m_P(u)=u\). Thus \(\widetilde m(q_0)=q_0\).

The images of \(a_0,b_0\) remain conjugate to themselves. For example an element of order two in (34.2) is P₀-conjugate into \(E_D\), by the coprime complement-conjugacy argument of Section 22, since \(|P_0|\) is prime to two. The map (34.3) fixes \(E_D\) and therefore preserves that conjugacy class. The same argument uses the fact that three is prime to \(|P_0|\) for \(b_0\). Composing (34.3) with the original map \(\Gamma\twoheadrightarrow E\) consequently gives a proper q-fixed cycle lift of m.

A concrete nonsolvable family covered here is
\[
N=A_5^r,
\qquad 1\le r<\min(S).
\tag{34.4}
\]
Indeed \(\operatorname{Out}(A_5)=C_2\), and therefore
\[
\operatorname{Out}(A_5^r)=C_2^r\rtimes S_r.
\tag{34.5}
\]
For an elementary verification of the first equality, A₅ has five Sylow-two subgroups, all Klein four groups. Its automorphism group permutes these five groups. This permutation representation is faithful: it is faithful on the inner A₅, and any automorphism in its kernel then fixes each inner automorphism by the conjugation identity, hence is the identity. Conjugation by S₅ already supplies all of S₅ in this action, so \(\operatorname{Aut}(A_5)=S_5\) and the outer quotient is C₂. For (34.5), an automorphism permutes the minimal normal simple direct factors and then acts by an automorphism on each factor; quotienting by inner automorphisms gives the displayed wreath product.

The order of (34.5) is \(2^r r!\), prime to \(|P|\) under (34.4). The image of P in that group is therefore trivial. Thus every finite quotient extension over the selected Q with kernel (34.4) has the required proper lift, even though its kernel is nonabelian and nonsolvable.

This construction proves the stated lifting result for the displayed outer-action kernel. It does not assert that the P-action on every centerless finite kernel is outer-trivial. In particular permutation actions on large products of simple factors remain outside the argument, as do the central Frattini layers left in Section 33. These are still parts of the arbitrary finite-extension problem required for an actual full sign fibre.

## 35. Weak lifting through split permutation kernels

A further finite extension class can be treated without a commutator-width estimate. Let K be any finite group, let Ω be a transitive finite Q-set, and form
\[
E=K^\Omega\rtimes Q,
\qquad (r\cdot v)_\omega=v_{r^{-1}\omega}.
\tag{35.1}
\]
Suppose the original quotient \(\pi_E:\Gamma\twoheadrightarrow E\) is given, and let \(\pi:\Gamma\twoheadrightarrow Q\) be its projection. Let m be any automorphism of Q such that
\[
m(\bar a)\sim_Q\bar a,
\qquad m(\bar b)\sim_Q\bar b,
\qquad m(\bar q)=\bar q.
\tag{35.2}
\]
Then there is a homomorphism \(\beta:\Gamma\to E\) projecting to \(m\pi\), taking a,b to E-conjugates of \(\pi_E(a),\pi_E(b)\), and satisfying
\[
\beta(q)=\pi_E(q).
\tag{35.3}
\]
Generation of E is not asserted in this result.

Here is an explicit construction. Fix \(\omega_0\in\Omega\), and let U and U′ be its stabilizers in Γ for the actions through \(\pi\) and \(m\pi\), respectively. The corresponding oriented orbifold covers have the same signature. Their degree is \(|\Omega|\); the order-two and order-three elliptic counts are the fixed-point counts of the respective permutations of a and b; their cusp counts and widths are the cycles of q. Condition (35.2) makes these data identical, including the identity correspondence on q-cycles, and the Euler characteristic determines the same genus.

Choose \(s_a,s_b\in Q\) with \(m(\bar a)=s_a\bar a s_a^{-1}\), \(m(\bar b)=s_b\bar b s_b^{-1}\). Match the fixed points of the new a-action with the old ones through \(s_a^{-1}\), and similarly use \(s_b^{-1}\) for b. Match q-cycles identically. There is a continuous isomorphism
\[
\varphi:U'\xrightarrow{\sim}U
\tag{35.4}
\]
which sends each oriented elliptic and cusp conjugacy class to the matched class. To specify the morphism, use presentations of both covering orbifold groups with the same ordered generators
\[
h_i,k_i\ (1\le i\le g),\quad
c_{2,j},\quad c_{3,j},\quad d_\nu,
\]
the relations \(c_{2,j}^2=c_{3,j}^3=1\), and the single relation
\[
\prod_{i=1}^g[h_i,k_i]\prod_jc_{2,j}\prod_jc_{3,j}\prod_\nu d_\nu=1.
\]
Order the cone and cusp generators by the just-described matchings. Sending each generator in the first presentation to its corresponding generator in the second gives (35.4), with its inverse defined by the reverse assignment. The usual polygon construction of the oriented covering surface gives these presentations with exactly the specified positive peripheral classes. Passing from the finite-index discrete subgroups to their profinite completions gives the displayed continuous morphisms.

Write the original map as
\[
\pi_E(\gamma)=(c(\gamma),\pi(\gamma)),
\]
where c is a nonabelian cocycle for the permutation action. Its coordinate at \(\omega_0\) restricts to a homomorphism
\[
\psi:U\longrightarrow K,
\qquad \psi(u)=c(u)_{\omega_0}.
\tag{35.5}
\]
Set \(\psi'=\psi\varphi\). Choose, for every \(\omega\in\Omega\), an element \(t'_\omega\in\Gamma\) carrying \(\omega_0\) to ω under the new action, with \(t'_{\omega_0}=1\). Define
\[
c'(\gamma)_\omega=
\psi'\bigl((t'_\omega)^{-1}\gamma t'_{\gamma^{-1}\omega}\bigr).
\tag{35.6}
\]
The argument of \(\psi'\) is in U′. The formula is continuous, because the selected transversal is finite and the coordinate of \(\gamma^{-1}\omega\) is locally constant. Multiplication gives the exact cocycle identity
\[
c'(\gamma\delta)_\omega
=c'(\gamma)_\omega c'(\delta)_{\gamma^{-1}\omega}.
\]
Consequently
\[
\beta_0(\gamma)=(c'(\gamma),m\pi(\gamma))
\tag{35.7}
\]
is a homomorphism to E.

It remains to verify the prescribed conjugacy data; this is also explicit. For a permutation r of Ω, two elements \((v,r),(w,r)\) in a permutation wreath product are conjugate by \(K^\Omega\) exactly when their ordered products around each r-cycle are conjugate in K. Indeed the coordinate conjugacy equations determine the conjugating entries recursively around each cycle, with the last equation being precisely that product-conjugacy condition. An arbitrary choice of a conjugator for the product starts the recursion.

For (35.6), the ordered product around a γ-cycle of length e is
\[
\psi'\bigl((t'_\omega)^{-1}\gamma^e t'_\omega\bigr).
\tag{35.8}
\]
The corresponding formula for the original cocycle agrees with \(\psi\) on the old stabilizer, up to conjugation in K. This follows directly by inserting a transversal in the cocycle identity; equivalently, changing a transversal changes (35.6) by a \(K^\Omega\)-conjugation. For q, (35.4) matches every such positive peripheral class to the old class on the same cycle. Thus (35.8) gives conjugate K-products on every q-cycle, and \(\beta_0(q)\) is conjugate to \(\pi_E(q)\) by an element of \(K^\Omega\).

For a, first compare after the Q-conjugation by \(s_a\). The products on its two-cycles are one, because both images square to one. The remaining products are those on fixed points, and (35.4) matches their order-two elliptic classes exactly. The same argument for b uses its three-cycles and its order-three elliptic classes. Therefore \(\beta_0(a)\) and \(\beta_0(b)\) lie in the required E-conjugacy classes. Conjugate the whole map (35.7) by the \(K^\Omega\)-element supplied by the q-cycle equations. This gives (35.3) and does not change the Q-projection or the elliptic conjugacy classes.

This proves weak lifting for all extensions (35.1), with arbitrary finite K and arbitrary transitive finite permutation action. A nontransitive Ω is handled one orbit at a time and then by the fibre product over Q. Applying the normalization of Section 29.3 yields the same selected quadratic pattern for the special Q,m.

The proof uses a split extension with a pure permutation action on its kernel. For a general centerless extension with kernel a product of simple groups, the coordinate action may also have a nontrivial outer automorphism component. Formula (35.6) then has to be replaced by a homomorphism of the stabilizer groups that respects that specified finite outer action. The presentation isomorphism (35.4) has only been constructed to respect the labelled peripheral classes, so it does not establish that additional compatibility. The central Frattini steps from Section 33 also remain outside this argument. Thus (35.3) is a further proved finite lift, not yet an element of the full sign fibre.

## 36. Higher conductors with arbitrarily large endomorphism fields

This section constructs additional actual quadratic characters and a higher-conductor local realization. Its purpose is to increase the genus of the stabilizer covers used in the finite lifting problem. It does not yet prove that any of these actual characters is nonzero on H₁.

Fix \(p=5\), take an odd positive integer t, and put
\[
n=2(p^t+1),\qquad f=2t,\qquad k=\mathbb F_{p^f},\qquad r=p^t=n/2-1.
\tag{36.1}
\]
Then \(12\mid n\), \(p\nmid n\), and the order of p modulo n is exactly 2t. Indeed \(n\mid p^{2t}-1\). A proper divisor of 2t is at most t, whereas \(p^d-1<n\) for \(d\le t\). Also \(-1\notin\langle p\rangle\subseteq(\mathbb Z/n)^\times\): this cyclic group has unique involution \(p^t=n/2-1\), which differs from −1.

### 36.1 The quadratic character on the cyclic cover

Let \(K_n=\ker(F\to C_n)\), with x,y both mapping to 1. Compactify its covering surface and write \(T_n\) for its integral homology. There are four boundary components before compactification, since n is even, so the compact rank is \(n-2\). The restriction maps and the boundary calculation of Section 14 give a continuous H-action on \(T_n\otimes\mathbb F_p\), with symplectic multiplier \(\mu=\lambda\bmod p\). Its deck transformation D satisfies \(MDM^{-1}=D^{\lambda\bmod n}\).

Let W be the primitive order-n summand. Choose representatives j of
\[
(\mathbb Z/n)^\times/\langle p,-1\rangle.
\]
Each representative supplies a block \(k\oplus k\), with D acting by \((u,v)\mapsto(\zeta^j u,\zeta^{-j}v)\), and pairing \(\operatorname{Tr}_{k/\mathbb F_p}(uv'-vu')\). Such bases exist by pairing each one-dimensional eigenspace with its inverse eigenspace. A normalizer matrix permutes these blocks and, on each block after that permutation, has the form
\[
T(a,\mu)F^eS^\epsilon,
\quad T(a,\mu)(u,v)=(au,\mu a^{-1}v),
\quad F(u,v)=(u^p,v^p),\quad S(u,v)=(v,-u).
\tag{36.2}
\]
The exponent and swap record the equality of the corresponding deck characters. Define
\[
\Theta_t(h)=\sum_j\operatorname{quad}_k(a_j)\in\mathbb F_2,
\tag{36.3}
\]
where \(\operatorname{quad}_k\) is zero on squares and one on nonsquares.

This is a continuous homomorphism. In multiplying (36.2), the possible changes of a multiplier are multiplication, a Frobenius power, inversion followed by multiplication by μ, and the factor −1 from \(S^2=T(-1,1)\). Frobenius and inversion preserve its quadratic value. Every element of \(\mathbb F_p^\times\), including μ and −1, is a square in k because f is even. A block permutation merely permutes the summands in (36.3). These facts prove the additive multiplication law directly, including all the swaps and semilinear factors.

### 36.2 Pentagon vanishing

For an element of \(P_1\), the full profinite beta-cocycle statement already used in Section 17 applies on \(C_n\). With the notation there, put
\[
b(a,b)=U(\zeta^a,\zeta^b).
\]
It is a normalized multiplicative two-cocycle with
\[
b(a,-a)=1,
\qquad b(pa,pb)=b(a,b)^p.
\tag{36.4}
\]
The inversion equality is the full-cycle calculation from Section 17. Over \(\overline{\mathbb F}_p^\times\) write \(b(a,b)=g(a)g(b)/g(a+b)\), with \(g(0)=1\). One explicit construction chooses an n-th root for \(g(1)\) of the product of the successive cocycle values, and then recursively sets \(g(a+1)=g(a)g(1)/b(a,1)\); the cocycle identity proves the asserted formula and its periodicity. Equation (36.4) gives
\[
g(-a)=g(a)^{-1},\qquad
\frac{g(pa)}{g(a)^p}=\omega^a,
\qquad \omega^n=1,\qquad\omega^{n/2}=1.
\tag{36.5}
\]
For the last equality use \(g(n/2)^2=1\), p odd, and \(p(n/2)=n/2\) in \(C_n\).

Iterating (36.5) t times gives
\[
g(p^ta)=\omega^{t p^{t-1}a}g(a)^{p^t}.
\]
For a unit j, the equality \(2jr=-2j\) modulo n therefore yields
\[
g(2j)^{r+1}=\omega^{-2jt p^{t-1}},
\qquad
g(j)^{p^{2t}-1}=\omega^{-2jt p^{2t-1}}.
\]
Consequently
\[
b(j,j)^{(p^{2t}-1)/2}
=\omega^{-jt p^{t-1}(r+1)}=1,
\tag{36.6}
\]
since \(r+1=n/2\). Every multiplier appearing in (36.3) is thus a square for \(P_1\), proving \(\Theta_t(P_1)=0\).

For the full Galois subgroup there is a direct geometric verification, parallel to the explicit conductor-twelve calculation but with the constants specified here. The compact cyclic cover has equation
\[
C_n:\quad w^2=1+4u^n.
\]
Put \(c=2^{-4/n}\), with its positive real choice. The automorphism
\[
R:(u,w)\longmapsto
\left(c/u,\ w/(2u^{n/2})\right)
\tag{36.7}
\]
has square one because \(c^{n/2}=1/4\). If \(D(u,w)=(\zeta u,w)\) and \(\iota(u,w)=(u,-w)\), direct substitution gives \(RDR^{-1}=\iota D^{-1}\). On primitive homology \(\iota=-1=D^{n/2}\), so \(RDR^{-1}=D^r\). Every Galois conjugate of c differs from it by an \((n/4)\)-th root of unity. Thus the conjugates of R are of the form \(D^{4j}R\). Changing the comparison lift by a deck power contributes \(D^{m(1-r)}\); this is still a fourth power of D because \(r\equiv1\pmod4\).

On each block, R is semilinear for \(u\mapsto u^r\), and its square-one condition is the norm-one condition on its multiplier. The elementary cyclic Hilbert-90 calculation puts it in the form \(F^t\) by a change of the paired basis. In these bases a Galois matrix M satisfies
\[
MRM^{-1}=D^{4j}R,
\]
and its block multipliers therefore satisfy \(a/a^r=(\zeta^{j_0})^{4j}\), with the appropriate primitive character \(j_0\). Hence
\[
a^{(p^{2t}-1)/2}
=(a^{r-1})^{(r+1)/2}
=(\zeta^{j_0})^{-2j(r+1)}=1.
\tag{36.8}
\]
Thus \(\Theta_t(G_{\mathbb Q})=0\). Cyclotomic surjectivity gives \(P=P_1G_{\mathbb Q}\), as before, and (36.6)–(36.8) prove \(\Theta_t(P)=0\).

### 36.3 The affine quotient and its local nonzero value

Now use the larger abelian cover
\[
L_n=\ker(F\to C_n^2),
\qquad G_n=\Gamma/L_n,
\qquad |G_n|=6n^2.
\tag{36.9}
\]
Its compact curve X has genus \((n-1)(n-2)/2\); there are 3n boundary components before compactification, and the free rank is \(n^2+1\). Its compact mod-p homology has a one-dimensional eigenspace for each character triple \((a,b,-a-b)\) whose three entries are nonzero.

Let Ω be the three permutations of \((1,1,-2)\). The sets \(p^i\Omega\), \(0\le i<2t\), are disjoint, and their union is disjoint from its negative. The only scalar carrying \((1,1,-2)\) to a permutation with the repeated coordinates in the first two positions is 1; the negative assertion similarly reduces to \(-1\notin\langle p\rangle\). Let V be the summand supported on this union. Over the algebraic closure its character lines are permuted transitively by the deck action and Frobenius. Therefore V is an irreducible \(\mathbb F_p[G_n]\)-module, its dimension is 6t, and
\[
\operatorname{End}_{\mathbb F_p[G_n]}(V)=k.
\tag{36.10}
\]
Indeed an endomorphism is scalar on each A-character line, constant on each Ω-orbit, and the Frobenius descent condition gives precisely k. Its dual is the distinct summand on the negative union.

The quotient of \(L_n\) onto V gives a finite quotient
\[
Q=V\rtimes D,\qquad D\cong G_n.
\tag{36.11}
\]
The splitting is coprime because \(p\nmid6n^2\). All compact boundary classes vanish in V, so the orders of a,b,q in Q are respectively two, three, and 2n.

Choose a primitive eighth root a in \(\mathbb F_{25}\subseteq k\). It is a nonsquare in k: \(v_2(5^{2t}-1)=3\) for odd t. On compact homology prescribe multiplication by a on V, by its inverse on \(V^*\), and the identity on every other summand. This is Frobenius compatible, symplectic, and commutes with \(G_n\). The actual relative pro-p construction of Sections 22 and 28 applies with the displayed replacements of L,G and the primitive boundary \(q^{2n}\): its kernel is pro-p, \(p\nmid|G_n|\), the compact symplectic representation lifts by the same coprime fixed-point argument, and the primitive-boundary centralizer corrects q exactly. Its finite-order version has order a power of two and a fixed complement. Thus (36.11) has an induced automorphism m fixing D and q and acting by a on V.

The transfer from \(L_n\) to \(K_n\) has degree n, which is prime to p. It identifies the \((1,1)\) character line with the cyclic primitive character line. The prescribed action therefore has value one under (36.3). For finitely many different odd t, take the least common multiple of their conductors; it is still prime to p. Their character orbits have distinct exact conductors, so the same construction assigns their values independently on the corresponding relative pro-p quotient. These are actual quotient automorphisms. A nonzero value on full H₁ is still not established.

## 37. A genus bound for every subgroup missing the affine summand

For the quotient \(Q=V\rtimes G_n\) of Section 36, every subgroup \(J\le Q\) which does not contain V has a compact covering curve of genus at least \(2t-1\). This bound is uniform in J. Here is the full calculation.

Let X be the compact curve of \(L_n\), and let Z be the compact curve of the kernel of \(\Gamma\to Q\). The map \(Z\to X\) is an unramified V-cover: the quotient \(L_n\to V\) kills all compact boundary classes, so every inertia group in \(Z\to\mathbb P^1\) has the same order as its image in \(X\to\mathbb P^1\). These orders are two, three, and 2n, all prime to p.

Put \(V_0=J\cap V\), and let \(D_0\) be its image in \(G_n\). By conjugating J by an element of V, we may write
\[
J=V_0\rtimes D_0.
\tag{37.1}
\]
For an explicit justification, V₀ is D₀-stable, and \(J/V_0\) is the graph of a one-cocycle from D₀ to \(V/V_0\). Since \(|D_0|\) is prime to p, averaging makes this cocycle a coboundary. Lifting that coboundary to V gives the asserted conjugation. Let
\[
W=V/V_0\ne0,
\qquad Y=Z/J,
\qquad Y_0=X/D_0,
\qquad g_0=g(Y_0).
\]
For each D₀-orbit O on W choose \(v\in O\), and set \(D_v=\operatorname{Stab}_{D_0}(v)\), \(g_v=g(X/D_v)\). Then
\[
g(Y)-1=\sum_{O\in D_0\backslash W}(g_v-1).
\tag{37.2}
\]
This identity follows directly from Riemann–Hurwitz. If \(d_i\in D_0\) generate the stabilizers over the branch points of \(X\to Y_0\), the monodromy of \(Y\to Y_0\) on W has the same cycle counts as the linear transformations \(d_i\). Indeed its affine lift has order prime to p and is conjugate by a translation to its linear part, by the cyclic instance of the same averaging argument. Thus
\[
2g(Y)-2
=|W|(2g_0-2)+\sum_i\bigl(|W|-c_i(W)\bigr),
\]
where \(c_i(W)\) counts \(\langle d_i\rangle\)-orbits. Split W into its D₀-orbits and add this formula orbit by orbit. For O, the resulting summand is the Riemann–Hurwitz formula for \(X/D_v\to Y_0\). This proves (37.2), including the origin orbit, which contributes \(g_0-1\).

For a nonzero v, the surjection \(V\to W\) gives a surjection on Dᵥ-invariants, by averaging over Dᵥ. Consequently \(V^{D_v}\ne0\). Its dimension over \(\mathbb F_p\) is at least f=2t, because it is a vector space over the commuting endomorphism field k from (36.10). The same assertion holds for the dual invariants, with the same dimension. The distinct direct summands V and \(V^*\) both occur in \(H_1(X,\mathbb F_p)\). Therefore
\[
\dim H_1(X,\mathbb F_p)^{D_v}\ge2f.
\tag{37.3}
\]
Since p is prime to \(|D_v|\), these invariants identify with \(H_1(X/D_v,\mathbb F_p)\). This can be seen by choosing an invariant triangulation, passing to invariant chains by averaging, and observing that every cell stabilizer has order invertible in \(\mathbb F_p\); the quotient chain complex computes the compact quotient surface. Hence \(g_v\ge f\).

Equation (37.2) now gives
\[
g(Y)=g_0+\sum_{O\ne\{0\}}(g_v-1)
\ge (f-1)\,|D_0\backslash(W\setminus\{0\})|
\ge f-1=2t-1.
\tag{37.4}
\]
Every arrow in this argument is a quotient or invariant map of the specified compact covers. In particular the estimate does not assert a genus bound for subgroups J containing V; those have W=0 and are exactly the excluded case.

## 38. Simple-factor lifting on stabilizers of sufficiently large genus

This section combines (37.4) with a published finite-simple-group theorem. It addresses arbitrary coordinate outer actions when the stabilizer subgroup misses V.

The external input is Nikolov–Segal, *On finitely generated profinite groups, II: products in quasisimple groups*, Ann. of Math. 165 (2007), 239–273, Theorem 1.1. Opened URL: https://arxiv.org/pdf/math/0604400, PDF p.1; journal locator: https://annals.math.princeton.edu/2007/165-1/p06. It supplies an absolute integer D such that, for a finite quasisimple group S and any automorphisms \(\alpha_i,\beta_i\), the product of D sets
\[
T_{\alpha_i,\beta_i}(S,S),
\qquad T_{\alpha,\beta}(x,y)=x^{-1}y^{-1}\alpha(x)\beta(y),
\]
is S. No numerical value of D is needed below.

### 38.1 Correcting a surface relation while keeping every peripheral lift fixed

Let U be the profinite completion of an oriented orbifold group of genus \(g\ge D\), with finitely many cones and cusps. Let \(E_0\twoheadrightarrow H\) have kernel a finite nonabelian simple group S. Suppose a homomorphism \(\rho:U\to H\) is fixed, together with lifts in \(E_0\) of its cone and cusp generators, the cone lifts satisfying the required orders. Then \(\rho\) has a lift to \(E_0\) with precisely those chosen peripheral generator values.

Choose arbitrary lifts \(A_i,B_i\) of the handle generator images. Write \(C_i=[A_i,B_i]\), and let \(\alpha_i,\beta_i,\gamma_i\) be conjugation on S by \(A_i,B_i,C_i\), respectively. With the positive commutator convention, direct multiplication gives
\[
[sA_i,tB_i]
=T_{\gamma_i\beta_i,\,\gamma_i\alpha_i^{-1}}
\bigl(s^{-1},\alpha_i(t)^{-1}\bigr)\,C_i.
\tag{38.1}
\]
In the product of the handle commutators, move each fixed Cᵢ to the right. This conjugates later twisted-commutator factors by fixed products of the Cᵢ, and therefore only replaces their two automorphisms by other automorphisms of S. The Nikolov–Segal theorem shows that the variable product ranges over the whole S. For g>D set the extra variable pairs equal to one.

The complete original relation, including the chosen peripheral lifts, has defect in S because its H-image is one. Choose the variables in (38.1) to cancel that defect. Every cone order and every chosen peripheral value remains unchanged. The resulting generator assignments satisfy the orbifold presentation and hence define the asserted continuous lift. This is a weak lift; generation of \(E_0\) is not part of this assertion.

### 38.2 Inducing the coordinate lift back to Γ

Let \(E\twoheadrightarrow Q\) be any finite quotient extension of the original map from Γ, with kernel
\[
N=\prod_{\omega\in\Omega}S_\omega,
\]
where the factors are isomorphic nonabelian simple groups and E acts transitively on them. The induced Q-action on Ω has stabilizer H at a chosen \(\omega_0\). Put
\[
E_H=\pi^{-1}(H),\qquad
N_{\ne0}=\prod_{\omega\ne\omega_0}S_\omega,
\qquad E_0=E_H/N_{\ne0}.
\tag{38.2}
\]
Then \(E_0\to H\) has kernel \(S_{\omega_0}\). No splitting or triviality of its outer action is assumed.

Choose \(r_\omega\in Q\) carrying \(\omega_0\) to ω and lifts \(R_\omega\in E\), with the identity at \(\omega_0\). There is an explicit embedding
\[
\Xi:E\longrightarrow E_0^\Omega\rtimes\operatorname{Sym}(\Omega),
\quad
\Xi(e)_\omega=
R_\omega^{-1}eR_{e^{-1}\omega}\pmod{N_{\ne0}},
\tag{38.3}
\]
with permutation coordinate the action of e. The argument on the right belongs to \(E_H\). The cocycle multiplication calculation from (35.6) proves that this is a homomorphism. Its map on N is an isomorphism onto \(S^\Omega\), using the identifications supplied by the \(R_\omega\). If \(\Xi_Q\) denotes the analogous transversal embedding of Q in \(H^\Omega\rtimes\operatorname{Sym}(\Omega)\), then
\[
\Xi(E)=\operatorname{pr}^{-1}(\Xi_Q(Q)),
\tag{38.4}
\]
where \(\operatorname{pr}\) is the coordinate quotient by S. Indeed the left side injects, maps onto \(\Xi_Q(Q)\), and contains the whole kernel \(S^\Omega\); this proves equality, or equivalently one can compare the finite orders.

Now let m be the automorphism of the higher-conductor Q in Section 36, and let
\[
U'=(m\pi)^{-1}(H)\le\Gamma.
\]
Assume \(V\not\subseteq H\), and choose t so that \(2t-1\ge D\). The subgroup \(m^{-1}(H)\) also misses V, so Section 37 proves that U′ has genus at least D.

The quotient map \(m\pi:U'\to H\) has specified peripheral lifts to \(E_0\). For each q-cycle use the corresponding cycle product of the original \(\pi_E(q)\) under (38.3). Its H-image is the required q-cycle product, since m fixes \(\bar q\). For elliptic fixed points use the original a- or b-lift, after the conjugation in Q supplied by \(m(\bar a)\sim\bar a\), \(m(\bar b)\sim\bar b\), and lift that conjugator to E. The resulting elements have orders dividing two or three. To express them in a standard orbifold presentation of U′, conjugate each by any lift of the corresponding H-image of its presentation path. Different choices only change the specified value by an S-conjugation.

Section 38.1 gives a homomorphism \(\psi':U'\to E_0\) with these peripheral values and quotient \(m\pi\). Choose \(t'_\omega\in\Gamma\) with \(m\pi(t'_\omega)=r_\omega\), and induce it by the explicit formula
\[
\Psi(\gamma)_\omega
=\psi'\bigl((t'_\omega)^{-1}\gamma
 t'_{\gamma^{-1}\omega}\bigr),
\tag{38.5}
\]
with permutation coordinate the new Q-action. Its quotient is exactly \(\Xi_Q(m\pi(\gamma))\). Hence (38.4) gives a unique homomorphism \(\beta_0:\Gamma\to E\) with \(\Xi\beta_0=\Psi\).

The cycle-product criterion applies here with conjugators in the kernel S of each coordinate quotient. The chosen peripheral values show that \(\beta_0(q)\) is N-conjugate to \(\pi_E(q)\), and that the images of a,b are E-conjugate to their original images. Conjugating the whole homomorphism by the supplied N-element makes its q-image exact, while preserving its quotient m and the elliptic conjugacy classes. Thus this arbitrary extension by a transitive product of simple factors has a weak q-fixed lift whenever its factor stabilizer misses V.

### 38.3 The surviving scope limit

The new proven class includes nontrivial coordinate outer actions and does not assume the extension splits. It is restricted by \(V\not\subseteq H\). When V fixes all simple factors, the stabilizer contains V, and the genus bound (37.4) does not apply. Section 34 resolves that case only when the corresponding V-action in the outer automorphism group is trivial. The nontrivial outer-action case, later central Frattini layers, and a cofinal full compatibility argument remain open in this reconstruction. No nonzero actual H₁ value is asserted.

## 39. All single semisimple extensions with 5-free factor outer groups

The combination of Sections 34 and 38 removes a further size restriction on a proved finite lifting family. Fix the higher-conductor quotient Q of Section 36, with odd t satisfying (2t-1\ge D), where D is the absolute constant in Section 38. Let (E\twoheadrightarrow Q) be a finite quotient extension of the original map from Γ. Suppose its kernel is a direct product of nonabelian finite simple groups S for which
\[
5\nmid |\operatorname{Out}(S)|.
\tag{39.1}
\]
There is a weak lift of m to E preserving the two prescribed elliptic conjugacy classes and fixing the prescribed q-image exactly.

Partition the simple factors of the kernel N into their E-orbits, and let (N_i) be the product over the i-th orbit. These subgroups are normal in E. Set
\[
E_i=E/\prod_{j\ne i}N_j.
\]
The natural homomorphism
\[
E\longrightarrow\prod_Q E_i
\tag{39.2}
\]
is an isomorphism. It is injective because its kernel is the intersection of the products omitting one factor orbit, which is trivial. For surjectivity, lift the common Q-image of a tuple to e in E. Its discrepancy in each coordinate lies in (N_i). Multiplying e by the product of these independently chosen kernel coordinates gives the tuple. This explicitly gives the inverse to (39.2).

Work in one orbit. V is normal in Q, so if V fixes one factor it fixes every factor in that orbit: the stabilizers are Q-conjugate and all contain V. When V does not fix a factor, its stabilizer misses V and Section 38 gives the desired weak lift.

In the other case, the image of V in the outer automorphism group of the kernel lies in the coordinate group
\[
\prod_{\omega\in\Omega}\operatorname{Out}(S_\omega).
\]
This group has order prime to five by (39.1), whereas V is a five-group. Its V-image is therefore trivial. Section 34 supplies the explicit automorphism lift, including the exact q condition. Taking the lifts over all factor orbits and then applying the inverse of (39.2) gives the asserted homomorphism and its exact q-value. Here is the conjugator compatibility needed for its elliptic classes. Fix conjugators for the two quotient images in V: such conjugators exist because m fixes D and every cyclic subgroup of order two or three in Q is V-conjugate into D. In the Section 38 construction these fixed quotient conjugators can be used from the outset, and its final coordinate correction lies in the kernel. In the Section 34 construction the conjugator lies in the canonical subgroup \(V_0\cong V\). For an original elliptic lift e, its centralizer in \(V_0\) maps isomorphically to \(C_V(\bar e)\), since the action on \(V_0\) factors through D. Consequently the difference between the preferred quotient conjugator and the fixed one can be lifted inside this centralizer and used to adjust the conjugator. Thus the conjugators in all the E_i have the same Q-image and combine through (39.2). The q-conjugators lie in the respective kernel factors and combine without further adjustment.

In particular this applies to (N=A_5^r) for every nonnegative integer r, since \(\operatorname{Out}(A_5)=C_2\) by Section 34. The previous restriction (r<5) has disappeared. The statement concerns one extension by the displayed semisimple kernel. It has not supplied an iteration through arbitrary later kernels or an element of H₁ with nonzero quadratic value.

## 40. Moving quasisimple factors include their central layers

The moving-factor construction of Section 38 extends verbatim to a kernel which is a transitive direct product of finite quasisimple groups, provided its displayed factors are permuted by E. This includes the centers of those factors, so the statement addresses certain central layers together with their perfect quotient.

More explicitly, let (N=\prod_{\omega\in\Omega}T_\omega\) be the kernel of (E\twoheadrightarrow Q), where the (T_\omega) are isomorphic finite quasisimple groups and conjugation by E permutes them transitively. Let H be a factor stabilizer and assume (V\not\subseteq H). The coordinate quotient (E_H/\prod_{\omega\ne\omega_0}T_\omega\) has kernel (T_{\omega_0}\). The explicit maps (38.3)–(38.5) still apply. Their injectivity uses the direct-product coordinates of N, and their pullback equality uses the whole kernel (T^\Omega\); neither requires (Z(T)=1\). The surface-relation correction in (38.1) uses precisely the quasisimple form of Nikolov–Segal Theorem 1.1 already quoted there. Hence it cancels a defect in all of T, including its center, while holding the chosen peripheral lifts fixed. The same cycle-product equations then give the exact q-value and prescribed elliptic classes in E.

This proves the weak lift through the entire displayed quasisimple product. It does not treat an arbitrary central extension of a product of simple groups: such an extension need not have its kernel expressed as the direct product of the quasisimple factors required here. No such decomposition is being inferred without its morphisms.

## 41. Fixed factors with an abelian outer-action detector

There is a further genus criterion for the fixed-factor case excluded in Section 38. Let the factor stabilizer H contain V. Since (Q=V\rtimes D), write (H=V\rtimes D_0), where (D_0=H\cap D\). Let
\[
\rho:H\longrightarrow\operatorname{Out}(S)
\]
be the outer action on that simple factor, and write (A=\rho(H)\). Suppose the composite
\[
V\xrightarrow{\rho}A\longrightarrow A^{ab}
\tag{41.1}
\]
has nonzero image. Then the corresponding stabilizer cover has genus at least (f=2t\), and Section 38 supplies the desired weak lift through this factor orbit.

Here is the invariant-space proof. The image in (41.1) is a nontrivial elementary abelian five-group, as V has exponent five. A finite abelian group has a character to \(\mathbb F_5\) nonzero on some given nonzero element of its subgroup of elements of order five only when that element survives modulo fifth powers; that extra condition need not hold. To avoid that invalid shortcut, take a character of the finite abelian group A^{ab} into the five-primary subgroup of \(\mathbb Q/\mathbb Z\) which is nonzero on the image of V. Such a character exists by the elementary decomposition of a finite abelian group into cyclic groups. Its restriction to V lands in the order-five subgroup, which is canonically an \(\mathbb F_5\)-line. This gives a nonzero D₀-invariant linear map
\[
\ell:V\longrightarrow\mathbb F_5,
\tag{41.2}
\]
because (41.1) has abelian target. Thus \((V^*)^{D_0}\ne0\). The averaging idempotent for D₀ has the same rank on V and its dual, so \(V^{D_0}\ne0\) as well. Both invariant spaces have dimension at least f: the commuting endomorphism field k acts on the first, and its dual action gives the same bound on the second. These are distinct summands of the compact homology of X. The invariant-chain morphism used in (37.3) therefore gives
\[
2g(X/D_0)=\dim H_1(X,\mathbb F_5)^{D_0}\ge2f.
\tag{41.3}
\]
Since H contains V, its compact curve is exactly (X/D_0\). Also m preserves H, because it fixes D and maps V onto itself. Thus the new stabilizer group has the same genus, at least D after the original choice of t, and the construction (38.2)–(38.5) applies without alteration.

In particular, every single extension by a direct product of simple groups with abelian outer automorphism groups admits a weak q-fixed lift over this Q. For an orbit on which V moves factors, use Section 38. For an orbit with fixed factors, use Section 34 when the outer V-image is zero; otherwise its image survives in A^{ab}=A and (41.1)–(41.3) apply. The fibre-product morphism and conjugator compatibility in Section 39 combine the orbits. The same conclusion holds for any mixture of these factors and the five-free outer groups treated in Section 39.

The fixed-factor outer actions still excluded by these arguments have nontrivial \(\rho(V)\subseteq[A,A]\), together with the failure of the genus lower bound to reach D by other means. The argument proves no statement that all finite simple groups avoid this remaining configuration. It also supplies no iteration through a cofinal full tower.

## 42. A genus-zero fixed-factor lift with an inverted outer five-group

This section treats a remaining configuration in which the outer V-image is contained in a derived group. It gives an explicit lift by transporting a one-dimensional outer representation through mapping classes of the stabilizer cover.

### 42.1 Exact setup and the centerless pullback

Keep Q and m from Section 36. Consider one orbit of simple factors in a finite extension (E\twoheadrightarrow Q\), with factor stabilizer
\[
H=V\rtimes D_0
\]
containing V. Let (U=\pi^{-1}(H)\le\Gamma\), and assume that its compact orbifold has genus zero. The outer action on the chosen simple factor S is
\[
\rho:H\longrightarrow\operatorname{Out}(S).
\]
Assume that (W=\rho(V)\) has order five, and that conjugation by (B=\rho(D_0)\) on W has image exactly \(\{1,-1\}\). Since D₀ has order prime to five, so does B, and
\[
A=\rho(H)=W\rtimes B.
\tag{42.1}
\]
Fix an additive identification (W=\mathbb F_5\). Write \(\sigma:B\to\{1,-1\}\) for its action and \(\ell:V\to W\) for the surjection induced by ρ. The relation \(\ell(dv)=\sigma(d)\ell(v)\) holds for \(d\in D_0\).

Let E₀ be the coordinate extension (38.2). Its kernel S is centerless. Conjugation on S and the quotient to H give an isomorphism
\[
E_0\xrightarrow{\sim}
\operatorname{Aut}(S)\times_{\operatorname{Out}(S)}H.
\tag{42.2}
\]
Injectivity follows because an element of its kernel lies in S and centralizes S, hence is one. For surjectivity, lift an H-element to E₀; the prescribed automorphism differs from the lift's conjugation action by an inner automorphism, and multiplication by its representing S-element gives the required preimage. This proves the exact pullback, including its inverse construction.

Let \(\alpha:U\to\operatorname{Aut}(S)\) be the conjugation component of the original coordinate map. The two outer representations to be compared are
\[
\eta=\rho\pi|_U,qquad \eta'=\rho m\pi|_U.
\tag{42.3}
\]
They have the same quotient (b:U\to B\), because m fixes D₀. Write
\[
\eta(u)=(c(u),b(u)),qquad
\eta'(u)=(c'(u),b(u)).
\]
Then c and c′ are one-cocycles with coefficients in \(\mathbb F_5\) acted on through \(\sigma b\). Both maps in (42.3) are onto A.

### 42.2 The parabolic cocycles and the branched double cover

Every cone and cusp generator u of U has image of order prime to five in Q: these images are conjugates of powers of a, b, or q, whose Q-orders divide 2, 3, and 2n. Thus its A-image has order prime to five. If \(\sigma b(u)=1\), its W-coordinate is zero. If \(\sigma b(u)=-1\), its W-coordinate belongs to \((1-\sigma b(u))\mathbb F_5=\mathbb F_5\). Therefore c and c′ are parabolic cocycles: their restrictions to each peripheral cyclic subgroup are coboundaries.

The character \(\sigma b:U\to C_2\) defines a double cover of the genus-zero compact base, branched precisely at the peripheral points with character −1. Let r be the number of these points. It is even. Write C for the compact double cover. Restriction to \(\ker(\sigma b)\), followed by filling its peripheral loops, identifies parabolic cohomology with the anti-invariant part of \(H^1(C,\mathbb F_5)\). Explicitly, restriction makes a cocycle into an additive character, conjugation by an element of character −1 changes its sign, and parabolicity kills the loops filled on compactification. Conversely, averaging over the order-two deck group reconstructs the cocycle class, since two is invertible modulo five. The invariant part is the homology of the genus-zero quotient and is zero. Hence this is all of \(H^1(C,\mathbb F_5)\), a symplectic space of dimension r−2.

The classes of c and c′ are nonzero. A coboundary cocycle would make the image of its homomorphism to (W\rtimes B\) lie in a conjugate of B, whereas both (42.3) are onto A. In particular r≥4.

### 42.3 Dehn twists fixing the complementary quotient

Choose a disk containing the r active branch points and no inactive peripheral points, and put the basepoint outside this disk. Every simple arc joining two active points has a small regular neighborhood whose boundary is a simple closed curve δ enclosing those two points. The based Dehn twist \(T_\delta\) conjugates the generators on the inside by δ and fixes those on the outside, for a choice of paths compatible with the cut. Its action on the B-representation consequently becomes the identity after the power
\[
M=\exp(B),qquad 5\nmid M.
\tag{42.4}
\]
Indeed (b(\delta)^M=1\). The conjugating paths for every peripheral loop under \(T_\delta^M\) have B-image one. This property is preserved under products and inverses of these powered twists.

The double cover is unramified along δ. Its two lifted curves represent opposite homology classes. Thus the lift of \(T_\delta\) acts on the compact homology of C by the square of the transvection in the lifted arc class. Modulo five, \(T_\delta^M\) is the transvection with coefficient 2M. Since 2M is invertible modulo five, its powers supply the transvection with coefficient one.

For completeness, these transvections generate the entire symplectic group over \(\mathbb F_5\). Arrange the r branch points in order and use the r−1 adjacent arcs. Their lifted classes (v_1,\ldots,v_{2g+1}\), where (2g=r-2\), have intersection one for successive indices, zero for nonadjacent indices, and the sole relation
\[
v_1+v_3+\cdots+v_{2g+1}=0.
\]
The classes
\[
e_j=v_1+v_3+\cdots+v_{2j-1},qquad f_j=v_{2j}
\]
form a symplectic basis. The available transvections are those in every fⱼ, in e₁, and in (e_j-e_{j-1}\) for j≥2. Inductively they supply the transvection in eⱼ. Indeed the already available \(\operatorname{SL}_2\) on \(\langle e_{j-1},f_{j-1}\rangle\) fixes eⱼ and changes (e_j-e_{j-1}\) to (e_j+e_{j-1}\). For orthogonal eⱼ and (e_{j-1}\), direct multiplication of transvection matrices gives
\[
T_{e_j+e_{j-1}}T_{e_j-e_{j-1}}T_{e_{j-1}}^{-2}
=T_{e_j}^{,2}.
\tag{42.5}
\]
Taking the inverse of two in \(\mathbb F_5\) supplies (T_{e_j}\). Thus the group contains each coordinate \(\operatorname{SL}_2\) and the coupling transvections between adjacent coordinate planes. Conjugating a coupling by these coordinate groups gives (T_{u+v}\) for any nonzero vectors u,v in adjacent planes. The products (T_{u+v}T_u^{-1}T_v^{-1}\) give the elementary symplectic operations coupling those planes. They move a nonzero component into the first plane and cancel the other components, one adjacent plane at a time; the coordinate \(\operatorname{SL}_2\) then takes it to e₁. The same operations on its symplectic partner and its orthogonal complement give symplectic Gaussian elimination. They therefore generate the full symplectic group. In particular their action on nonzero vectors, and dually on nonzero covectors, is transitive.

It follows that a product φ of the powered twists in (42.4) satisfies
\[
[b\varphi]=b,qquad [c\varphi]=[c']
\tag{42.6}
\]
in the indicated parabolic cohomology; the first equality is equality of based homomorphisms, not merely conjugacy. The peripheral conjugating words of φ have B-image one. The cocycles in the second equality differ by a coboundary. Since η is onto (W\rtimes B\), its restriction to \(\ker b\) surjects onto W. Choose an element of \(\ker b\) with the required W-value, and compose φ with its inner automorphism. This corrects that coboundary. Consequently we obtain an actual automorphism of U satisfying
\[
\eta\varphi=\eta',qquad b\varphi=b,
\tag{42.7}
\]
and, for every positive peripheral generator u, an equality \(\varphi(u)=w_uuw_u^{-1}\) with (b(w_u)=1\). These automorphisms come from the displayed discrete orbifold mapping classes and inner automorphisms, so passing to profinite completions gives the stated continuous maps.

### 42.4 Prescribing the outer values of peripheral conjugating paths

Kernel conjugacy of cycle products requires more than unlabelled E₀-conjugacy. We now prescribe the outer value of every peripheral conjugating path in (42.7).

Choose, in Q, V-conjugators \(v_a,v_b\) carrying the original a,b images to their m-images. They exist by the coprime conjugacy argument, since m fixes D. V fixes the factor set, so these conjugators fix every factor. For each order-two or order-three peripheral point of U, use the coordinate of \(v_a\) or \(v_b\), respectively, in a transversal from D; its image under ρ is a prescribed element \(\kappa_u\in W\). For every cusp set \(\kappa_u=0\). Indeed its representative H-element is \(r_\omega^{-1}\bar q^{\,e}r_\omega\), with \(r_\omega\in D\), and is fixed by m. The prescribed values satisfy
\[
(1-\sigma b(u))\kappa_u=c'(u)-c(u).
\tag{42.8}
\]
The actual conjugating word \(w_u\) from (42.7) satisfies the same equality. For an active peripheral point the scalar \(1-\sigma b(u)=2\) is invertible, so already \(\eta(w_u)=\kappa_u\). The inactive peripheral points need an additional adjustment.

Fix one inactive point j. Since \([c']\ne0\), a simple curve γ enclosing a suitable pair of active points has \(c'(\gamma)\ne0\). The adjacent-arc classes used in Section 42.3 span the double-cover homology, so at least one of their corresponding pair curves has this property. Join that pair to j by an arc avoiding all other marked points. Take nested curves \(\delta_-\), \(\delta_+\), with the first enclosing the pair and the second enclosing the pair together with j. After filling j the two curves become isotopic to γ. Their character values are one, and
\[
c'(\delta_-)=c'(\delta_+)=c'(\gamma)\ne0
\]
for compatible paths. Consider the product of powered twists
\[
P_j=T_{\delta_+}^{\,M}T_{\delta_-}^{-M}.
\tag{42.9}
\]
Both powered twists fix b. For a generator inside \(\delta_-\), the conjugating word is \(\delta_+^M\delta_-^{-M}\); its B-image is one and its c′-value is zero. For the generator at j, the conjugating word is \(\delta_+^M\), of B-image one and c′-value \(M c'(\gamma)\ne0\). Generators outside \(\delta_+\) are fixed. These formulas show on all peripheral generators, which generate the genus-zero orbifold group, that
\[
bP_j=b,\qquad c'P_j=c'.
\tag{42.10}
\]
For the j-th generator this uses \(\sigma b(u_j)=1\); for every other generator it uses the zero value of its conjugating path. Thus (42.9) preserves the outer representation \(\eta'\) exactly, while changing only the j-th peripheral conjugating-path value by a nonzero element of W. Changes from these cut-adapted generators to any fixed peripheral paths conjugate this nonzero value by \(\sigma b\) and leave the other zero values zero: this follows by substituting (42.10) in the changed-path word. Therefore the same independent adjustment is available for the originally specified paths.

Precompose φ by suitable powers of \(P_j\). Since \(\eta\varphi=\eta'\), (42.10) preserves that equality. In the j-th conjugator the additional outer value is the prescribed multiple of \(M c'(\gamma)\); other peripheral values are unchanged. Doing this separately for each inactive point yields an automorphism, still denoted φ, with
\[
\eta\varphi=\eta',\qquad
\varphi(u)=w_uuw_u^{-1},\qquad
b(w_u)=1,\qquad \eta(w_u)=\kappa_u
\tag{42.11}
\]
for every labelled peripheral generator. This includes the value zero at every cusp. This framing adjustment supplies exactly the additional compatibility needed for the induced kernel conjugacies.

### 42.5 Constructing and inducing the lift

Use (42.2) to define
\[
\psi'(u)=\bigl(\alpha\varphi(u),\,m\pi(u)\bigr)\in E_0.
\tag{42.12}
\]
Equation (42.11) puts its two components in that pullback, and both are homomorphisms. At a cusp, the H-image is unchanged and \(\eta(w_u)=0\). Thus \(\alpha(w_u)\) is inner, and (42.12) is conjugate to the original cusp image by an element of the kernel S.

At an elliptic peripheral point, let \(v_u\in V\) be the coordinate of the fixed quotient conjugator chosen in Section 42.4. By (42.11),
\[
\bigl(\alpha(w_u),v_u\bigr)\in
\operatorname{Aut}(S)\times_{\operatorname{Out}(S)}H.
\]
It is a conjugator from the original peripheral image to (42.12). Compare it with the coordinate of any fixed lift in E of \(v_a\), or respectively \(v_b\). The two conjugators have exactly the same H-image; their quotient is therefore in S by (42.2). Hence the new peripheral value is S-conjugate to the value obtained from that single fixed global E-conjugator. This checks the required common conjugator, rather than choosing unrelated quotient conjugators on different factor coordinates.

Finally, V acts trivially on the factor set Ω, so its Q-action factors through D and is unchanged by m. Choose all factor transversals in D. The original and new stabilizer groups are the same U, and their labelled peripheral cycles are identical. Induce (42.12) by (38.5) and apply (38.4). At q, (42.11) gives kernel conjugacy on every cycle. At a and b, the preceding paragraph gives kernel conjugacy after the single chosen global E-conjugator; on nontrivial elliptic cycles the products are one because the orders are two or three. The wreath-product cycle equations therefore give the prescribed E-conjugacy classes and an N-conjugacy from the new q-value to the original one. Conjugating by that N-element makes q exact without changing the quotient m. This proves the weak q-fixed lift for the entire factor orbit in the configuration (42.1).

This result is restricted to genus zero, outer V-image of order five, and complementary action through \(\{1,-1\}\). The order-four action, other outer images, and the cofinal full realization remain unproved here.

## 43. Every genus-zero fixed factor with cyclic outer V-image of order five

The order-four complementary action can also be treated. The following argument replaces the hyperelliptic transitivity calculation in Section 42 by explicit cocycle matrices and the classification of finite groups generated by transvections. All peripheral framing and pullback maps remain explicit.

The external input is A. E. Zalesskii and V. N. Serezhkin, *Linear groups generated by transvections*, Math. USSR-Izv. 10 (1976), 25–46, the main theorem on p.25. Opened full-text locator:
https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1762&what=fullteng
which returned the PDF at
https://www.mathnet.ru/links/13efd1d1502ac6f695b71e901052feee/im1762_eng.pdf .
The theorem says that an irreducible group of dimension greater than two over a finite field of odd characteristic, generated by transvections, is conjugate to a special linear, symplectic, or unitary group over a subfield. Over the prime field \(\mathbb F_5\), this gives precisely a special linear or a symplectic group. Both act transitively on nonzero vectors. The cited paper's elementary statements 1.8–1.10 on p.28 also agree with the primitivity argument below.

### 43.1 The cocycle representation on a punctured sphere

Let \(s_1,\ldots,s_r\in\mathbb F_5^\times\setminus\{1\}\), with product one, be the values of a nontrivial character on the active peripheral generators of a genus-zero orbifold. Inactive peripheral values can be filled when computing parabolic cohomology. Put
\[
Z=\left\{(c_1,\ldots,c_r):
\sum_{i=1}^r(s_1\cdots s_{i-1})c_i=0\right\},
\quad w=(1-s_1,\ldots,1-s_r),
\quad W=Z/\mathbb F_5w.
\tag{43.1}
\]
These are respectively the cocycle equation from the product relation, the coboundary line, and the parabolic cohomology. Thus \(\dim W=r-2\).

A Dehn twist about the i-th and (i+1)-st peripheral points conjugates their two generators by their product. Its matrix on cocycles satisfies
\[
M_i-1=u_i\,\nu_i,qquad
u_i(c)=(s_{i+1}-1)c_i+(1-s_i)c_{i+1},
\tag{43.2}
\]
where uᵢ has entries \(s_i,-1\) at positions i,i+1 and zero elsewhere. Direct substitution of the cocycle formula
\(c(gh)=c(g)+\sigma(g)c(h)\)
proves (43.2). The vector uᵢ belongs to Z and \(\nu_i(w)=0\), so this also specifies the induced rank-one map on W.

For r≥4 the group generated by these adjacent pair twists acts irreducibly on W. Their common fixed vectors in Z satisfy \(\nu_i(c)=0\) for every i, which says that all ratios \(c_i/(1-s_i)\) are equal. These vectors are precisely the coboundary line. No nonzero uᵢ lies in that line, since it has only two nonzero entries. Thus a nonzero invariant subspace of W contains some image of uᵢ. The value of \(\nu_{i-1}\) or \(\nu_{i+1}\) on uᵢ is nonzero whenever the index exists, because every sⱼ and every \(1-s_j\) is nonzero. The subspace consequently contains all the uᵢ. They span Z, as is seen successively in their two adjacent coordinates, and their images span W. This proves irreducibility.

Let G be the full pure braid image on W. It is generated by the two-point twists, all of which have rank-one difference from the identity by the same calculation after changing the ordered peripheral paths. Hence G is irreducible and generated by rank-one transformations.

### 43.2 A transvection and its normal closure

Assume r≥6. Among any four consecutive sᵢ there is a consecutive nonempty block with product one: the five successive partial products lie in the group \(\mathbb F_5^\times\) of order four. The block has between two and four entries, since no entry is one. Its complement has at least two entries. Let δ bound that block. Its twist has the form
\[
T_\delta(c)=c+u\,C(c),
\tag{43.3}
\]
where u has entries \(1-s_i\) in that block and zero outside, and C is the cocycle value on the ordered product of its generators. The block product one gives \(C(u)=0\). The direction u is nonzero in W, because the complement has nonzero entries of w, and C is nonzero on Z modulo the coboundary line, because its coefficients are supported on the proper block whereas the product-relation functional has nonzero coefficients outside it. Therefore (43.3) is a nontrivial transvection on W.

The group G is primitive. In any system of imprimitivity with blocks of dimension at least two, a rank-one transformation cannot move a block: its rank would be at least that block dimension. All the generators would then fix every block, contradicting irreducibility. A system of one-dimensional blocks makes G monomial. Over characteristic five, a monomial matrix of order five has a permutation cycle of length five and therefore has rank at least four after subtracting the identity; a diagonal matrix cannot have order five. Thus a monomial group contains no transvection, contradicting (43.3).

Let N be the normal subgroup of G generated by all the twists about curves having character one and both sides containing at least two active points. These twists are transvections by (43.3). Their curve description is preserved by every pure braid, so N is normal in G, and it contains the displayed nontrivial transvection. The restriction of W to N is irreducible. To see this directly, the sum of the G-conjugates of a minimal nonzero N-submodule is W; it is a semisimple N-module. Its isotypic summands form a G-invariant system of imprimitivity. Primitivity leaves one isotypic summand, so the restriction consists of m copies of one simple N-module. The rank of every element minus the identity is then divisible by m. The rank-one transvection forces m=1. This proves the assertion without a semisimplicity assumption on the order of N.

The Zalesskii–Serezhkin theorem now applies, since \(\dim W=r-2\ge4\). It follows that N is conjugate over \(\mathbb F_5\) to a special linear or symplectic group. In particular N is transitive on \(W\setminus\{0\}\).

### 43.3 Preserving a prescribed complementary finite quotient

Let b be any fixed homomorphism from the orbifold group to a finite group B of order prime to five, inducing the character sᵢ through a homomorphism \(B\to\mathbb F_5^\times\). Set \(M=\exp(B)\). Every powered twist \(T_\delta^M\) fixes b as a based homomorphism, by the cut formula of Section 42.3. When the character of δ is one, (43.3) has order five. Since M is prime to five, the subgroup generated by these powered twists has on W the same transvection for every such δ. It therefore contains N and is transitive on the nonzero parabolic classes.

The resulting automorphism φ has peripheral conjugating words with B-image one. After correcting the coboundary by an inner automorphism from \(\ker b\), it satisfies \(\eta\varphi=\eta'\) exactly as in (42.7). At an active point, the scalar \(1-s_i\) is nonzero and hence forces the required peripheral conjugator value. At an inactive point, use the nested powered twists (42.9). A suitable curve γ of character one with nonzero value under the current nonzero cocycle exists: otherwise all the transvections generating N would fix that class, contradicting the transitivity just proved. The nested-twist calculation therefore adjusts its peripheral value independently, just as in (42.10)–(42.11). This proves the fully framed compatibility required for (42.12) and the final induction.

### 43.4 Application to the affine quotient

Return to (H=V\rtimes D_0\) with a genus-zero stabilizer cover, and assume only
\[
\rho(V)=C_5.
\tag{43.4}
\]
The complement (B=\rho(D_0)\) has order prime to five. Its action on (43.4) is a character \(\sigma:B\to\mathbb F_5^\times\). The parabolic cocycle is nonzero because the original map is onto \(C_5\rtimes B\). A trivial character would give zero parabolic cohomology on the genus-zero base, so σ is nontrivial.

There are enough active points for Section 43.2. Indeed \(\ell:V\to\mathbb F_5(\sigma)\) is a nonzero D₀-map. Precomposition by the commuting field k embeds its f-dimensional underlying \(\mathbb F_5\)-space into
\[
\operatorname{Hom}_{D_0}(V,\mathbb F_5(\sigma)).
\]
Each such map gives a parabolic cocycle on U through its quotient H. The resulting map into parabolic cohomology is injective: a coboundary vanishes on the subgroup mapping onto V, whereas a nonzero linear map on V does not. Consequently \(r-2\ge f=2t\). Taking odd t≥3 in addition to the earlier genus requirement gives r≥8.

All the hypotheses of Sections 43.1–43.3 hold for the two representations in (42.3). Their exact framed transport, the pullback (42.2), and the induction in Section 42.5 therefore give a weak q-fixed lift for every fixed factor orbit satisfying (43.4) with genus-zero stabilizer. This includes complementary action of order four. No assertion about a full profinite sign fibre or arbitrary iteration is added by this finite result.

## 44. A genus gap for the one-dimensional outer-action stabilizers

The special Fermat covers remove the remaining small-positive-genus case for an outer V-image of order five. In this section take t to be an odd prime with
\[
t\ge7,\qquad t\ge6D,
\tag{44.1}
\]
and retain \(n=2(5^t+1)\), \(f=2t\). Put \(m_0=n/4=(5^t+1)/2\); it is odd and exceeds 120. The order of five modulo \(m_0\) is \(2t\): it divides \(2t\), its proper possible divisors are 1,2,t, the first two are excluded by \(m_0>24\), and \(5^t\equiv-1\not\equiv1\pmod{m_0}\).

For every subgroup \(D_0\le G_n\) admitting a nonzero map
\[
V\longrightarrow\mathbb F_5(\sigma)
\tag{44.2}
\]
for a one-dimensional D₀-character σ, the compact quotient satisfies
\[
g(X/D_0)=0\quad\hbox{or}\quad g(X/D_0)\ge t/6.
\tag{44.3}
\]

### 44.1 Character lines and the sign of a coordinate transposition

Use the Fermat model
\[
X:\quad U^n+V^n+W^n=0.
\]
The three-point abelian cover is given, on \(W\ne0\), by \(t_0=-(U/W)^n\), \(1-t_0=-(V/W)^n\). Its deck group is \(A_n=C_n^2\). Coordinate permutations lift the permutations of its three branch points. The resulting group over the symmetric quotient of the \(t_0\)-line has order \(6n^2\) and identifies with the specified \(G_n=\Gamma/L_n\). Thus its quotient by \(A_n\) is the displayed coordinate permutation group \(S_3\).

Over \(\overline{\mathbb F}_5\), compact homology has a one-dimensional line for every character triple
\[
\beta=(a,b,c)\in(\mathbb Z/n)^3,\qquad
a+b+c=0,\qquad abc\ne0
\tag{44.4}
\]
(the last condition means each entry is nonzero). Coordinate permutations permute these lines. A transposition fixing a character triple acts on that line by −1. Here is a direct check of this sign. In characteristic zero, a holomorphic character differential on the affine Fermat curve is proportional to
\[
u^{a-1}v^{b-n}\,du.
\]
The swap \(u\leftrightarrow v\), together with
\(dv=-u^{n-1}v^{1-n}du\), sends this to the negative of the differential with a and b exchanged. On a fixed line the eigenvalue is therefore −1. The conjugate antiholomorphic line has the same sign. The integral homology representation has order prime to five, so its character idempotents over the ring adjoining the n-th roots of unity are defined with invertible denominators; reducing them modulo five preserves this eigenvalue and the one-dimensional character decomposition. This gives the asserted sign on (44.4).

Set \(A_0=D_0\cap A_n\), and let \(B_0\le S_3\) be the image of D₀. Let
\[
T=\{\beta:\beta|_{A_0}=1\}
\]
be the annihilator of A₀ in the deck character group. It is stable under \(B_0\) and under Frobenius. A line with character in T is acted on through \(D_0/A_0=B_0\). On any B₀-orbit of such lines with trivial stabilizer, the representation is the regular permutation representation with possible changes of basis on the lines; its invariant space has dimension one. To see the scalar compatibility, start with a nonzero vector on one line and transport it by the unique B₀-element to each other line. A₀ acts trivially, so these transports respect multiplication exactly.

Choose a character α of V on which (44.2) is nonzero after extending scalars. It is a unit multiple \(5^i\) of a permutation of \((1,1,-2)\). On A₀ its value is σ, which has fourth power one. Therefore
\[
\beta_0=4\alpha\in T.
\tag{44.5}
\]
This character has exact order \(m_0\) and Frobenius orbit of length \(2t\).

### 44.2 Subgroups moving the repeated-coordinate position

First suppose \(B_0=1\). All \(2t\) Frobenius lines of (44.5) are D₀-invariant, so
\[
2g(X/D_0)\ge2t.
\]

Next suppose some element of B₀ takes α to a distinct permutation α′. Then
\[
\beta=4(\alpha+3\alpha')\in T.
\tag{44.6}
\]
Up to the same unit factor and a coordinate permutation, its entries are \(4(4,-5,1)\). They are nonzero and pairwise distinct modulo n, since \(m_0>120\). The character has exact order \(m_0\), hence a Frobenius orbit of length \(2t\). Every B₀-orbit in its joint B₀–Frobenius orbit has trivial stabilizer, because its three coordinates are distinct. Its total number of lines is at least \(2t\), and each B₀-orbit has at most six elements. Thus
\[
2g(X/D_0)
=\dim H_1(X,\mathbb F_5)^{D_0}
\ge 2t/6.
\tag{44.7}
\]
This gives \(g(X/D_0)\ge t/6\).

### 44.3 The subgroup fixing the repeated-coordinate position

The remaining nontrivial B₀ is generated by the transposition swapping the two equal entries of α. Relabel coordinates so this is the first-two-coordinate swap s. Choose the geometric lift s of order two and write an element of D₀ over it as \(g=d\,s\), with \(d\in A_n\).

The eigenvalue of g on the α-line is \(-\alpha(d)\), by Section 44.1. Since the map (44.2) is nonzero on that line, this eigenvalue lies in \(\mathbb F_5^\times\). Hence
\[
\beta_0(d)=\alpha(d)^4=1.
\tag{44.8}
\]
Also \(g^2\in A_0\).

Suppose first that T contains a character ψ not fixed by s. Consider
\[
\beta_k=\psi+k\beta_0,\qquad 0\le k\le5.
\tag{44.9}
\]
The difference of the first two coordinates remains nonzero, so every βₖ is moved by s. At most three values of k make one of its three coordinates zero: each coordinate of β₀ has order \(m_0\), and \(m_0\) is odd and greater than five. At most one value of k makes the Frobenius orbit length at most two. Indeed if two values k,l had that property, then
\(24(k-l)\beta_0=0\), so \(m_0\mid24(k-l)\), contrary to \(m_0>120\).
Some βₖ consequently has all coordinates nonzero and Frobenius orbit length greater than two. That length divides \(2t\), so it is at least t. Its joint orbit with s has only free s-orbits, giving at least \(t/2\) D₀-invariant dimensions. Thus \(g(X/D_0)\ge t/4\).

It remains to consider \(T\subseteq\operatorname{Fix}(s)\). For every \(\psi\in T\), the equality \(g^2\in A_0\) gives \(\psi(d)^2=1\). If some ψ has \(\psi(d)=-1\), use the same six characters (44.9). Equations (44.8)–(44.9) preserve their value −1 on d. The same exclusions leave an eligible character with Frobenius orbit length at least t. Each of these character lines is fixed by s and has g-eigenvalue
\[
-\beta_k(d)=1.
\]
All its Frobenius lines are therefore D₀-invariant, and \(g(X/D_0)\ge t/2\).

Finally, if every character in T is s-fixed and has value one on d, then every compact homology character line fixed by A₀ has g-eigenvalue −1. There are no D₀-invariants at all. The trivial deck character contributes no compact homology, since the deck quotient is a projective line. Therefore \(g(X/D_0)=0\).

These cases exhaust B₀ and prove (44.3). The invariant-homology morphism to the quotient surface is the same averaging and quotient-chain map as in Section 37.

### 44.4 Consequence for cyclic outer V-images

Consider again a fixed-factor stabilizer \(H=V\rtimes D_0\) with \(\rho(V)=C_5\). Its outer action supplies the nonzero map (44.2). By (44.3) and (44.1), its genus is either zero or at least D. In the zero-genus case Section 43 gives the fully framed outer representation transport and weak q-fixed lift. In the positive-genus case the fixed peripheral lifts and twisted-commutator correction of Section 38 apply directly.

Thus every single simple-factor orbit with outer V-image of order five has the required weak lift, at the sufficiently large prime conductor parameters (44.1), without any restriction on its stabilizer genus. This remains a statement about one extension over Q.

## 45. Weak lifting through every single semisimple kernel

For the sufficiently large prime conductor parameters (44.1), every finite quotient extension \(E\twoheadrightarrow Q\) whose kernel is a direct product of nonabelian finite simple groups has a weak q-fixed lift of m preserving the prescribed elliptic classes. There is no restriction on the simple groups, the number of factors, the permutation action, or the coordinate outer actions.

The additional classification fact needed here is:
\[
\text{for every finite nonabelian simple S, every five-subgroup of
\(\operatorname{Out}(S)'\) is cyclic.}
\tag{45.1}
\]
Here is its deduction from the precise standard outer-group structure. The published primary source opened for that structure is B. Kunyavskiĭ, *The Bogomolov multiplier of finite simple groups*, in *Cohomological and Geometric Approaches to Rationality Problems*, Progress in Mathematics 282 (2010), 209–217, Section 2.3(3), pp.213–214, with the related derived-group description in the proof of Lemma 3.3, p.216. Author-hosted full text:
https://u.math.biu.ac.il/~kunyav/bogomolov-final.pdf .
The same inner-diagonal, field, and graph structure is recalled in Nikolov–Segal, Section 2, PDF pp.3–8.

For alternating and sporadic S the outer group is abelian, so (45.1) is immediate. For Lie type there is a normal diagonal outer subgroup O. Outside the linear and unitary families its order has prime divisors only two and three. The quotient by O is a product of the cyclic field group and the graph group, or the cyclic field–graph group in the exceptional graph cases. Its derived group has order dividing three: the only nonabelian graph group is \(S_3\). Consequently the derived outer group outside the linear and unitary families has order prime to five. In the linear and unitary families O is cyclic and the field–graph quotient is abelian, so the derived outer group is a subgroup of that cyclic group. This proves (45.1). Only these normal-subgroup and quotient properties are used; no splitting of an outer extension is required.

Now partition the simple factors of the kernel of \(E\to Q\) into E-orbits, as in Section 39. In one orbit let H be a factor stabilizer. If \(V\not\subseteq H\), Section 38 applies. Otherwise \(H=V\rtimes D_0\). Write \(\rho:H\to\operatorname{Out}(S)\) for its coordinate outer action and \(A=\rho(H)\). There are three exhaustive possibilities.

* If \(\rho(V)=1\), the explicit centralizer automorphism of Section 34 gives the lift.
* If \(\rho(V)\) has nonzero image in \(A^{ab}\), Section 41 gives genus at least \(2t\), and Section 38 applies.
* Otherwise \(1\ne\rho(V)\subseteq A'\subseteq\operatorname{Out}(S)'\). The image is an elementary abelian five-group and is cyclic by (45.1), so it has order five. Section 44.4 gives the lift in every stabilizer genus.

These cases give a weak lift on each orbit quotient. The exact fibre-product isomorphism (39.2) combines them. For the elliptic conjugators choose the same V-conjugators in Q from the outset; Sections 38 and 42.4–42.5 supply kernel conjugacy after those chosen lifts, and the centralizer adjustment in Section 39 handles the Section 34 cases. The cusp corrections lie in the separate simple-factor kernels and therefore combine as well. This proves the claimed lift to E.

This completes the single semisimple-kernel gate over the displayed initial Q. It does not by itself establish the existence of lifts through a succession of arbitrary kernels: the intermediate quotient need not retain the affine form of Q, and the weak lift need not generate that intermediate quotient. In particular later central Frattini layers and full compatible realization are still unresolved. No nonzero actual H₁ character value is asserted.

## 46. Strengthening the genus gap by counting whole character cosets

The six-character argument in Section 44 can be strengthened by counting all multiples or all translates of \(\beta_0\). It gives the substantially larger bound
\[
g(X/D_0)=0\quad\hbox{or}\quad
g(X/D_0)\ge L_t,\qquad
L_t=\frac{m_0-9}{12}=\frac{5^t-17}{24},
\tag{46.1}
\]
under the same one-dimensional-quotient hypothesis (44.2). No change to the proof or statement of Section 44 is needed; the following is an additional estimate.

If \(B_0=1\), the \(m_0-1\) nonzero multiples of \(\beta_0\) are all eligible compact homology characters, since \(m_0\) is odd. Hence \(2g\ge m_0-1\). If B₀ moves the repeated-coordinate position, use the character β in (44.6). Among its \(m_0\) multiples, all but at most nine have three nonzero, pairwise distinct coordinates. In fact zero coordinates occur only at the zero multiple, since the entries \(4,-5,1\) are all coprime to \(m_0\); coordinate coincidences require \(m_0\mid9k\), \(m_0\mid3k\), or \(m_0\mid6k\), and their union has at most nine elements. Each free B₀-orbit has at most six elements, so \(2g\ge(m_0-9)/6\).

In the final B₀=C₂ case, let ψ be a character not fixed by the transposition, if one exists. Among all \(m_0\) translates \(\psi+k\beta_0\), at most three have a zero coordinate, and every other translate belongs to a free C₂-orbit. This gives \(2g\ge(m_0-3)/2\). If every character is fixed but one has value −1 on d, its \(m_0\) translates retain that value by (44.8); all but at most three are eligible and individually D₀-invariant. Thus \(2g\ge m_0-3\). The last case in Section 44.3 still gives genus zero. These bounds prove (46.1).

There is also a stronger version of (37.4). For every subgroup J of Q missing V, the genus of its cover is at least \(L_t-1\). Indeed in (37.2) every nonzero orbit stabilizer \(D_v\) has \(V^{D_v}\ne0\), so it has a one-dimensional trivial quotient of V by averaging. Section 37 already gave \(g(X/D_v)\ge f>0\). The new bound (46.1) therefore gives \(g(X/D_v)\ge L_t\). Substituting in (37.2), with at least one nonzero orbit, proves
\[
g(Z/J)\ge L_t-1.
\tag{46.2}
\]

Choose the odd prime t larger if necessary so that
\[
L_t-1\ge \lfloor\log_2|Q|\rfloor+D+1,
\qquad |Q|=5^{6t}\,6n^2.
\tag{46.3}
\]
Such prime choices exist: the left side grows exponentially in t, the logarithm on the right grows linearly, and there are arbitrarily large primes. This additional choice will allow generation of each coordinate extension before correcting the surface relation.

## 47. Proper coordinate lifts and the remaining diagonal obstruction

The coordinate lift in Section 38 can be made surjective whenever its genus satisfies
\[
g\ge \lfloor\log_2|H|\rfloor+D+1.
\tag{47.1}
\]
Here \(E_0\to H\) has simple kernel S and the quotient map \(\rho:U\twoheadrightarrow H\) is onto, with the same prescribed peripheral lifts as before.

The external fact that S has two generators follows, for example, from Guralnick–Kantor, *Probabilistic generation of finite simple groups*, J. Algebra 234 (2000), 743–792, the corollary on p.745. The author-hosted PDF was opened at https://pages.uoregon.edu/kantor/PAPERS/gkfinal.pdf . Its stronger corollary implies the two-generator statement used here.

Start with all the prescribed peripheral images in H, and add handle-generator images until they generate H. Each necessary addition at least doubles the generated subgroup, so at most \(\lfloor\log_2|H|\rfloor\) handle generators are selected. These occupy at most that many handle pairs. By (47.1), at least D+1 whole pairs remain unselected. Reserve D of them for the twisted-commutator correction and one further pair for generation.

Choose arbitrary lifts of the selected handles, keeping the peripheral values fixed. For the two handles in the generation pair, their quotient images are words in the selected handles and peripherals. Let \(W_1,W_2\in E_0\) be the corresponding words in their chosen lifts. If \(s_1,s_2\) generate S, assign to this pair the values
\[
s_1W_1,\qquad s_2W_2.
\tag{47.2}
\]
Together with the selected lifts and peripherals these values generate S, since each \(s_i\) is the displayed value times \(W_i^{-1}\), and they project onto H. Thus they already generate E₀. Choose arbitrary lifts for the remaining handles. The D reserved pairs now correct the relation by (38.1), without changing any of this generating set or any peripheral value. This proves a surjective coordinate lift.

For the genus-zero construction in Section 43, surjectivity of the coordinate lift follows differently. The original conjugation representation \(\alpha:U\to\operatorname{Aut}(S)\) contains the inner simple group S in its image, because the original map onto E₀ is surjective. Precomposition by the automorphism φ preserves that image. Let J be the image of (42.12), and set \(K=J\cap S\). The group \(\alpha(K)\) is normal in \(\alpha(J)\), which contains S, so K is either one or S by simplicity. If K were one, J would be isomorphic to its quotient H. But H is solvable, as a subgroup of the solvable group Q, whereas \(\alpha(J)\) contains S. This is impossible. Hence \(K=S\), and J=E₀.

By (46.2)–(46.3), the moving-factor coordinate groups all satisfy (47.1). Fixed-factor groups treated by positive genus in Sections 41 or 44 also satisfy it: the relevant one-dimensional quotient gives (46.1), and their genus is positive. Fixed-factor groups of genus zero are handled by the preceding paragraph, and the zero outer-action case already has the explicit automorphism in Section 34. Thus the weak lift in Section 45 can be chosen so that every coordinate stabilizer map is surjective.

Let \(N=\ker(E\to Q)\) and \(K_Q=\ker(\Gamma\to Q)\). For this chosen lift β, the subgroup
\[
\beta(K_Q)=\beta(\Gamma)\cap N
\tag{47.3}
\]
projects onto every simple direct factor of N. In the chosen coordinate, surjectivity onto E₀ shows that each element of its S-kernel has a preimage whose H-image is one, hence whose Q-image is one. The other coordinates follow by the induced formula and transitivity, and different factor orbits combine as in Section 39. This proves (47.3) is a subdirect product.

For a single simple kernel N=S, (47.3) equals N and β is consequently surjective onto E. For a product of simple factors, subdirectness alone still permits diagonally identified isomorphic factors. The exact possible form follows by the following induction. Project a subdirect subgroup onto all but its last factor. By induction that image is a direct product of diagonal simple blocks. The two-factor Goursat construction, applied to this image and the last simple group, gives a common quotient which is either trivial or that last simple group. In the first case the last factor is a new independent block. In the second case the common quotient of the previous image is exactly one isomorphic simple block: every normal subgroup of a direct product of nonabelian simple groups is a product of factors, as commutators with each individual factor verify. The last coordinate is attached to that block by the Goursat isomorphism. Consequently the original subgroup is the image of the explicit map \((s_B)_B\mapsto(\phi_i(s_{B(i)}))_i\), where B ranges over its blocks and each \(\phi_i\) is the corresponding simple-group isomorphism. Its block partition is invariant under the action induced by \(\beta(\Gamma)\): two coordinates belong to one block precisely when their two-coordinate projection is a graph of an isomorphism, and this condition is preserved by every automorphism normalizing (47.3). The action projects onto Q. No argument above yet excludes such non-singleton blocks. This is the precise remaining generation issue for the single semisimple extension. It is separate in the displayed morphisms from the still-unresolved compatibility through arbitrary successive kernels.

## 48. Proper lifting through every single abelian kernel

The abelian-kernel lift over the initial Q can always be chosen surjective. Let \(E\twoheadrightarrow Q=V\rtimes D\) be a finite quotient extension of the original map from Γ, with abelian kernel A. There is a surjective homomorphism
\[
\beta:\Gamma\twoheadrightarrow E,\qquad
\pi_E\beta=m\pi,
\]
preserving the original two elliptic conjugacy classes and fixing the original q-image exactly.

First suppose A is an \(\ell\)-group with \(\ell\ne5\). Conjugation on A factors through Q. Coprime averaging for the normal five-group V gives
\[
A=C\oplus B,\qquad C=C_A(V),\quad B=[A,V].
\tag{48.1}
\]
For an explicit projector, multiplication by \(|V|\) is invertible on the finite abelian \(\ell\)-group A, and
\[
e_V=|V|^{-1}\sum_{v\in V}v
\]
is an idempotent endomorphism with image C and kernel B. Since V is normal in Q, both summands are Q-stable.

In \(E/B\), its kernel C centralizes V. The preimage of V is a central extension of the five-group V by the \(\ell\)-group C. Its unique Sylow-five subgroup \(V_0\) maps isomorphically to V: a coprime complement exists, and all such complements coincide because the extension is central. This subgroup is normal in \(E/B\). Writing \(E_D\) for the preimage of D gives
\[
E/B=V_0\rtimes E_D.
\]
Transport \(m|_V\) to \(V_0\) and fix \(E_D\) pointwise. This is the explicit automorphism of Section 34's construction, with the same multiplication check. It fixes q because the V-component of q is fixed by m, and it preserves the elliptic classes because their orders two and three are prime to five. Composing with the original quotient map gives a surjective lift to \(E/B\).

Choose an E-chief series inside B. Every chief factor in this series is a noncentral elementary abelian group. Indeed the averaging projector \(e_V\) is zero on B and on each of its subquotients, whereas it is the identity on a trivial V-module. No nonzero chief factor of B can therefore have trivial V-action. Starting from the just-constructed surjective map to \(E/B\), lift through these chief factors one at a time by Section 33. At every step the quotient pair generates, the two classes are the original ones, and the product is the original q-image. Section 33 preserves all three properties. This produces the required surjective map to E.

Next suppose A is a five-group. The kernel of \(E\to Q\to D\) is then a five-group. Consequently the original map \(\Gamma\to E\) factors through the actual relative pro-five group of Sections 22 and 36. Composing its surjection to E with the automorphism \(\alpha_5\) constructed there gives a surjection to E over m. That automorphism fixes q. It preserves the two elliptic classes because each cyclic subgroup of order two or three is conjugate by the pro-five kernel into the fixed complement. Thus this case is also proper.

For arbitrary abelian A, let \(A_\ell\) be its Sylow summands and put
\[
E_\ell=E/\prod_{r\ne\ell}A_r.
\]
The natural map \(E\to\prod_Q E_\ell\) is an isomorphism, by the same componentwise inverse construction as in (39.2). Choose the proper lifts just proved in each coordinate. Their elliptic conjugators can be aligned as follows. For a, choose the Q-image \(w_a\) of an elliptic conjugator in the \(\ell=2\) coordinate, when that coordinate occurs. If it does not occur, choose the Q-image of one in any coordinate. In every coordinate \(\ell\ne2\), the two elements \(\beta_\ell(a)\) and \(\widetilde w_a a\widetilde w_a^{-1}\), for an arbitrary lift \(\widetilde w_a\) of \(w_a\), have order two and the same Q-image. In the preimage of that cyclic subgroup of Q they generate two complements to the normal \(\ell\)-group. Coprime complement conjugacy supplies an \(A_\ell\)-conjugator between them. Thus each coordinate has a conjugator whose Q-image is exactly \(w_a\), including the \(\ell=2\) coordinate by its choice. The analogous argument for b chooses \(w_b\) from the \(\ell=3\) coordinate, if present, and uses coprime complement conjugacy in every other coordinate. These two compatible tuples of conjugators belong to the fibre product and therefore give actual conjugators in E. The coordinate q-values are exact, so they also combine.

This combined map is surjective. Its image on \(K_Q=\ker(\Gamma\to Q)\) projects onto every \(A_\ell\), because the map to \(E_\ell\) is surjective and has the prescribed Q-projection. A subgroup of the product of finite groups of pairwise coprime orders which projects onto every factor is the full product: its Sylow subgroup at ℓ projects onto \(A_\ell\) and has trivial projections elsewhere. Thus the image contains A and maps onto Q, proving the assertion.

### 48.1 An actual automorphism of the universal relative abelian quotient

Let \(K_Q=\ker(\Gamma\to Q)\). For each positive integer e, set
\[
E_e=\Gamma/\overline{[K_Q,K_Q]K_Q^e}.
\tag{48.2}
\]
This is finite, with abelian kernel of exponent dividing e over Q. A proper lift from Section 48 kills \([K_Q,K_Q]K_Q^e\), because it maps \(K_Q\) into that abelian kernel. Hence it factors through a surjective endomorphism of \(E_e\), which is an automorphism because \(E_e\) is finite.

For divisibility \(d\mid e\), such an automorphism preserves the subgroup \(d(K_Q^{ab}/eK_Q^{ab})\) and descends to an automorphism of \(E_d\). The finite sets of these q-fixed, class-preserving automorphisms over m form a nonempty inverse system: for any finite list of indices, an automorphism at their least common multiple projects to a compatible member at every index. Compactness therefore gives a continuous automorphism
\[
\Gamma/\overline{[K_Q,K_Q]}
\longrightarrow
\Gamma/\overline{[K_Q,K_Q]}
\tag{48.3}
\]
inducing m on Q, fixing q, and preserving the two elliptic conjugacy classes. Its inverse is obtained from the compatible finite inverses. The conjugacy assertion in the inverse limit follows by compactness of the finite conjugator fibres.

This strengthens the relative-abelian quotient construction in Section 29 to an automorphism. The passage from (48.3) to the full group Γ remains unproved.

## 49. A central-cover rigidity property of the original affine quotients

The following argument returns to conductor twelve and the original primes. It supplies a property of central extensions that will be used in a direct finite counting argument.

Fix a finite set \(S\subset\{p:p\equiv5\pmod {12}\}\). In the compact mod-p homology of \(L=L_{12}\), let \(V_p\) be the summand on
\[
\Omega\cup p\Omega,\qquad
\Omega=\{(1,1,10),(1,10,1),(10,1,1)\}\subset(\mathbb Z/12)^3 .
\tag{49.1}
\]
The arguments in Sections 22.4 and 36.3, here with the two-element Frobenius orbit \(1,p=5\pmod {12}\), give
\[
\dim_{\mathbb F_p}V_p=6,\quad
\operatorname{End}_{G}(V_p)=\mathbb F_{p^2},\quad
V_p^G=0,\quad V_p\not\cong V_p^*.
\tag{49.2}
\]
For the last assertion, the A-character support of the dual is
\(-\Omega\cup-p\Omega\), disjoint from (49.1). For irreducibility, an invariant subspace over the algebraic closure is a sum of A-eigenlines; deck permutations and Frobenius act transitively on the six displayed lines. The endomorphism assertion follows by assigning a scalar to the first \(\Omega\)-orbit and its Frobenius conjugate to the second.

Let
\[
V=\prod_{p\in S}V_p,\qquad
Q=\Gamma/\ker\bigl(L\longrightarrow V\bigr).
\tag{49.3}
\]
The map from L onto this finite product is surjective: its individual maps are onto, and the factors have pairwise coprime orders. Thus Q has kernel V over \(G=\Gamma/L\). Choose the finite-order relative automorphisms of Section 29.1 for prescribed scalars \(a_p\in\mathbb F_{p^2}^{\times}\) of two-power order. They preserve the kernel in (49.3), since their compact homology action preserves every summand \(V_p\). The fixed complement in Section 29.1 descends to a complement D in Q. Consequently the induced automorphism m satisfies
\[
Q=V\rtimes D,\quad D\cong G,\quad
m|_D=1,\quad m|_{V_p}=a_p,\quad m(q)=q .
\tag{49.4}
\]
The elliptic images are conjugate to themselves by elements of V. Every prime in S is prime to \(|D|=864\).

Here is the exact central-cover property. Let
\[
1\longrightarrow A\longrightarrow C\overset{\pi}{\longrightarrow}Q
\longrightarrow1
\tag{49.5}
\]
be a finite central extension which is a quotient of the original \(\Gamma\to Q\). Denote its original generators by \(a_C,b_C\), so that \(a_C^2=b_C^3=1\), they generate C, and \(q_C=a_Cb_C\). Then m lifts to an automorphism \(m_C\) of C satisfying
\[
m_C|_A=1,\quad m_C(q_C)=q_C,\quad
m_C(a_C)\sim_C a_C,\quad m_C(b_C)\sim_C b_C.
\tag{49.6}
\]

First, A has no primary component at a prime \(p\in S\). To prove this, quotient C by the other primary components of A and keep the notation C for the resulting central extension by \(A_p\). The preimage R of \(V_p\) is a p-group, and \(C/R\cong Q/V_p\) has order prime to p. Choose a complement \(D_p'\) to R by the finite coprime complement argument. Since \(R/A_p=V_p\) and \(A_p\) is central, the commutator map is an alternating bilinear map
\[
V_p\times V_p\longrightarrow A_p[p].
\tag{49.7}
\]
It is \(D_p'\)-invariant. The action of \(D_p'\) on \(V_p\) factors through D, and the action on the target is trivial. A nonzero map (49.7), followed by a nonzero linear functional on its image, would give a nonzero D-map \(V_p\to V_p^*\). This contradicts (49.2). Thus R is abelian.

Averaging the action of the group \(D_p'\), whose order is invertible on R, now gives
\[
R=C_R(D_p')\oplus [R,D_p'].
\]
The first summand is exactly \(A_p\): its image in \(V_p\) lies in \(V_p^{D_p'}=0\), and \(A_p\) is central. The second summand therefore maps isomorphically onto \(V_p\). Hence
\[
C=A_p\times\bigl([R,D_p']\rtimes D_p'\bigr).
\tag{49.8}
\]
The projection of \(a_C\) to \(A_p\) is trivial because its order divides two, and that of \(b_C\) is trivial because its order divides three. Since these two elements generate C and \(p\ge5\), (49.8) forces \(A_p=1\). This proves the assertion for each \(p\in S\).

It follows that \((|A|,|V|)=1\). The preimage of V in C is a central extension of V by A. Its commutator pairing has values of order dividing both \(|V|\) and \(|A|\), so it is zero; the preimage is abelian. Its unique Hall subgroup \(V_0\) of order \(|V|\) maps isomorphically onto V and is normal in C. If \(C_D=\pi^{-1}(D)\), multiplication gives
\[
C=V_0\rtimes C_D .
\tag{49.9}
\]
The action on \(V_0\) factors through D. Transport \(m|_V\) to \(V_0\), and fix \(C_D\) pointwise. D-equivariance in (49.4) proves that this is an automorphism \(m_C\); this is its explicit definition. It fixes A. Decompose \(q_C=uv\) in (49.9). The image of u is the V-component of q, which is fixed by m, so \(m_C(u)=u\); the other factor is fixed by definition. Thus \(m_C(q_C)=q_C\).

Finally an element of order two or three in \(V_0\rtimes C_D\) is conjugate by \(V_0\) into \(C_D\), by coprime complement conjugacy. Since \(m_C\) fixes \(C_D\) and maps \(V_0\) to itself, it preserves the C-conjugacy classes of \(a_C,b_C\). This proves every assertion of (49.6), including pointwise fixation of the entire central kernel.

## 50. An exact character count reducing all finite kernels to central covers

This section proves a finite counting result. It does not invoke a lifting assertion for arbitrary finite groups; the finite count itself establishes the required existence.

Retain the finite quotient Q, its marked elements \(a_Q,b_Q,q_Q=a_Qb_Q\), and the automorphism m of Section 49. Let
\[
\pi:E\twoheadrightarrow Q
\]
be any finite quotient extension of \(\Gamma\to Q\), with arbitrary kernel N. Write \(a,b,q=ab\) for the original images in E. For \(j,k\in Q\) with \(jk=q_Q\), define
\[
{\cal U}_j=\{u\in a^E:\pi(u)=j\},\qquad
{\cal V}_k=\{v\in b^E:\pi(v)=k\},
\]
and
\[
F_E(j,k)=|\{(u,v)\in{\cal U}_j\times{\cal V}_k:uv=q\}|.
\tag{50.1}
\]
We prove the exact equality
\[
F_E(m(a_Q),m(b_Q))=F_E(a_Q,b_Q).
\tag{50.2}
\]
The right side is positive, since it counts the original pair (a,b).

### 50.1 The irreducible constituents that contribute

Put \(U_j=\sum_{u\in{\cal U}_j}u\), \(V_k=\sum_{v\in{\cal V}_k}v\) in \(\mathbb C[E]\). Both elements commute with \(\mathbb C[N]\), since their indexing sets are invariant under N-conjugation. Since \(jk=q_Q\), the element
\[
W_{j,k}=U_jV_kq^{-1}
\]
belongs to \(\mathbb C[N]\). Its coefficient at the identity is \(F_E(j,k)\). The decomposition of the regular representation of N gives
\[
F_E(j,k)=\frac1{|N|}\sum_{\chi\in\operatorname{Irr}(N)}
d_\chi\,\operatorname{Tr}\chi(W_{j,k}),
\quad d_\chi=\chi(1).
\tag{50.3}
\]
Indeed the regular trace of an element of \(\mathbb C[N]\) is \(|N|\) times its identity coefficient, and the irreducible representation of dimension \(d_\chi\) occurs \(d_\chi\) times.

Let \(e_\chi\) be the central idempotent of \(\mathbb C[N]\) corresponding to \(\chi\). An element supported on the coset j carries \(e_\chi\) to the idempotent for the j-conjugate representation. Since \(U_j\) also commutes with \(e_\chi\), orthogonality of distinct central idempotents gives
\[
e_\chi U_j=0\quad\text{unless j fixes }\chi.
\tag{50.4}
\]
The analogous assertion holds for \(V_k\). As \(U_j\) commutes with every \(e_\chi\), (50.4) implies that the \(\chi\)-term of (50.3) vanishes unless both j and k fix \(\chi\). In each of the two pairs in (50.2), j and k generate Q. Thus only the irreducible representations of N invariant under all of Q contribute, and this set of representations is the same for both sides.

### 50.2 The central cover associated to one invariant representation

Fix such an irreducible representation
\[
\chi:N\longrightarrow\operatorname{GL}(W),\qquad \dim W=d .
\]
Choose matrices \(T_a,T_b\) intertwining the conjugation actions of a and b on \(\chi\). Irreducibility implies that \(T_a^2\) and \(T_b^3\) are scalars; multiplying the matrices by suitable complex scalars makes
\[
T_a^2=T_b^3=1.
\tag{50.5}
\]
Let \(\widetilde E_\chi\) be the subgroup of \(E\times\operatorname{GL}(W)\) generated by
\[
(n,\chi(n))\ (n\in N),\qquad (a,T_a),\qquad (b,T_b).
\tag{50.6}
\]
This group is finite. Every matrix in it normalizes the finite group \(\chi(N)\), and its projective class is determined by its conjugation action on \(\chi(N)\), because the centralizer of the irreducible group \(\chi(N)\) consists of scalars. Hence its projective image is finite. The determinants of the displayed generators are roots of unity, by finiteness of \(\chi(N)\) and (50.5); they generate a finite subgroup of \(\mathbb C^\times\). A scalar matrix in the generated group has d-th power in that finite determinant group. Therefore the scalar subgroup is finite, proving the finiteness assertion.

The projection \(\widetilde E_\chi\to E\) is onto. Its subgroup
\[
N_\chi=\{(n,\chi(n)):n\in N\}
\]
is normal: conjugation by \((e,T)\) gives
\((ene^{-1},T\chi(n)T^{-1})=(ene^{-1},\chi(ene^{-1}))\).
Set
\[
C_\chi=\widetilde E_\chi/N_\chi .
\tag{50.7}
\]
This is a finite central extension of Q. Its kernel \(A_\chi\) is identified injectively with the scalar matrices \((1,zI)\) occurring in \(\widetilde E_\chi\). Indeed an element over N becomes such a scalar after multiplication by \(N_\chi\), and a scalar lies in \(N_\chi\) only when it is one. Denote this scalar character by
\[
\tau:A_\chi\hookrightarrow\mathbb C^\times,\qquad \tau((1,zI))=z .
\]
The images \(a_\chi,b_\chi\) of \((a,T_a),(b,T_b)\) generate \(C_\chi\), satisfy \(a_\chi^2=b_\chi^3=1\), and have product \(q_\chi\). Thus \(C_\chi\to Q\) is exactly a central cover of the type in Section 49. In particular it has an automorphism \(\gamma_\chi\) over m such that
\[
\gamma_\chi|_{A_\chi}=1,\quad
\gamma_\chi(q_\chi)=q_\chi,\quad
\gamma_\chi(a_\chi)\sim a_\chi,\quad
\gamma_\chi(b_\chi)\sim b_\chi.
\tag{50.8}
\]

### 50.3 The associated graded algebra and the class sums

Let
\[
{\cal T}_\chi=\mathbb C[C_\chi]\big/
\langle c-\tau(c)^{-1}1:c\in A_\chi\rangle .
\tag{50.9}
\]
This algebra is graded by Q and has a one-dimensional component in every degree: choose one lift of each element of Q, and use (50.9) to replace the other lifts by scalars. In particular its component of degree one is \(\mathbb C\,1\).

For \(e\in E\), choose a lift \((e,T_e)\in\widetilde E_\chi\), with image \(e_\chi^\flat\in C_\chi\). The assignment
\[
\rho_\chi(e)=T_e\otimes[e_\chi^\flat]
\in\operatorname{End}(W)\otimes{\cal T}_\chi
\tag{50.10}
\]
is independent of the lift: replacing it by \((e,zT_e)\) multiplies the matrix by z and the second factor by \(z^{-1}\). It is multiplicative, by multiplication in \(\widetilde E_\chi\). On N it is \(\chi(n)\otimes1\).

Because \(U_j\) commutes with N, Schur's lemma gives
\(\rho_\chi(U_j)=1_W\otimes u_{\chi,j}\).
Taking the partial matrix trace gives the exact formula
\[
u_{\chi,j}=\frac1d
\sum_{e\in{\cal U}_j}\operatorname{Tr}(T_e)[e_\chi^\flat].
\tag{50.11}
\]
For a conjugate \(e=hah^{-1}\), choose the lift by conjugating \((a,T_a)\) with a lift of h. Its matrix is conjugate to \(T_a\). If \(\operatorname{Tr}(T_a)=0\), (50.11) is zero for every j, so this representation contributes zero to both sides of (50.2).

Suppose \(\operatorname{Tr}(T_a)\ne0\). Then conjugation defines a well-defined surjection
\[
a^E\longrightarrow a_\chi^{C_\chi}.
\tag{50.12}
\]
For well-definedness, two conjugators giving the same element of \(a^E\) differ by an element centralizing a. Its intertwiner conjugates \(T_a\) to \(zT_a\) for a scalar z; equality of the traces forces \(z=1\). Thus the two images in \(C_\chi\) coincide. Surjectivity follows by lifting a conjugator from \(C_\chi\) to \(\widetilde E_\chi\). The map is equivariant for the E-action, where E acts on \(C_\chi\) by conjugation through any lift; the scalar ambiguity has no effect. It therefore has a constant fibre size, denoted \(k_{\chi,a}\). It preserves the Q-image. Consequently (50.11) becomes
\[
u_{\chi,j}=
\frac{k_{\chi,a}\operatorname{Tr}(T_a)}d\,
A_{\chi,j},\qquad
A_{\chi,j}=\sum_{\substack{c\in a_\chi^{C_\chi}\\\pi(c)=j}}[c].
\tag{50.13}
\]
The identical argument for b either makes every contribution zero or gives
\[
v_{\chi,k}=
\frac{k_{\chi,b}\operatorname{Tr}(T_b)}d\,
B_{\chi,k}.
\tag{50.14}
\]

Use the lift \(T_q=T_aT_b\) of q; its image is \(q_\chi=a_\chi b_\chi\). Since \(jk=q_Q\), the element
\[
A_{\chi,j}B_{\chi,k}[q_\chi]^{-1}
\]
has degree one in \({\cal T}_\chi\), and thus equals a scalar \(s_\chi(j,k)\) times its identity. Combining (50.10), (50.13), and (50.14) gives
\[
\operatorname{Tr}\chi(W_{j,k})=
\frac{k_{\chi,a}k_{\chi,b}
\operatorname{Tr}(T_a)\operatorname{Tr}(T_b)}{d^2}
\operatorname{Tr}(T_q^{-1})\,s_\chi(j,k).
\tag{50.15}
\]
Every factor preceding \(s_\chi(j,k)\) is independent of j,k.

Finally (50.8) fixes \(A_\chi\) pointwise, so it induces an automorphism of the algebra (50.9). It carries \(A_{\chi,a_Q}\) to \(A_{\chi,m(a_Q)}\), carries \(B_{\chi,b_Q}\) to \(B_{\chi,m(b_Q)}\), and fixes \([q_\chi]\). It fixes scalar multiples of the identity. Therefore
\[
s_\chi(a_Q,b_Q)=s_\chi(m(a_Q),m(b_Q)).
\tag{50.16}
\]
Equation (50.15) proves equality of each nonzero irreducible contribution in (50.3); the zero contributions were already accounted for. Summing proves (50.2).

In particular, for every finite quotient E of Γ over Q, there are E-conjugates \(a',b'\) of a,b satisfying
\[
\pi(a')=m(a_Q),\qquad
\pi(b')=m(b_Q),\qquad
a'b'=q.
\tag{50.17}
\]
The arbitrary kernel N has been handled in this one finite count. No succession of single-kernel lifting steps is used in this argument.

### 50.4 Research exposure recorded

During a generic search about profinite modular-group automorphisms and centralizer lifting, a search engine returned a 2026 Hexagon abstract as an unsolicited result. I did not open that result, its manuscript, or its linked workbench, and I have not used its claims or methods. The character calculation in Sections 49–50 was developed here from the statement and the preceding independent work. The local proof isolation remains unchanged: no source manuscript, other worker's proof, ledger, or proof-aware local record was read.
