# Paper 07: protected independent check of separating curves

## 1. Provenance, exposure log, and result

**Checker:** GPT-6 Astra Pro. The inherited effort setting is not exposed.

**Date:** 2026-12-07 UTC.

**Task:** Independently prove or disprove the proposed separating-curve extension from its statement, before seeing any new author proof or manuscript.

**Result:** All three proposed assertions are true in their stated ranges. In addition, for every \(\lambda\in\mathbf Z_\Sigma\), including \(\lambda=0\), and every \(m\ge2\),
\[
N_{P_m}(X_{c^\lambda})=C_{P_m}(c^\lambda).
\tag{1.1}
\]
At \(\lambda=0\), these two groups are the whole \(P_m\); this does not extend the equality with \(N_{P_m}(X_c)\) to the zero exponent.

The new higher-depth input is an explicit family of finite abelian covers in which every lift of the separating curve is nonseparating. Its proof is given in §6, including the complete dual-graph calculation. The remaining arguments use the earlier frozen Fox-module and derived-intersection lemmas, reproduced below to make the reasoning reviewable.

### Exposure log

| Stage | Permitted material actually used | Excluded material |
|---|---|---|
| Before this assignment | The earlier protected statement-only report, frozen at 2026-12-07 00:17:32 UTC | No paper 07 manuscript or draft proof had been read |
| New task received | Only the coordinator's proposed separating-curve statements, reproduced in §2 | No new author proof |
| This proof attempt | The frozen earlier report, its disclosed Fox-sequence input, and direct algebraic and covering-space reasoning | No current manuscript, new separating proof, other checker's notes, or run records |
| Filesystem access during this attempt | Creation of this record directory; existence checks for this report and its freeze file; hashing the two named earlier frozen artifacts | No manuscript/source file was opened or hashed |
| New public-source access | None required; the earlier primary-source input is identified in §9 | No new source-read claim |
| After the argument and report were written, before the hash was frozen | The coordinator notified me only that a citation worker had located a prior source for a covering idea, to be supplied after freeze | No source identity, contents, mathematical argument, or citation-worker report was read |
| Completion | This report and its dependency hashes are frozen in SEPARATING_INDEPENDENT_FREEZE.json before subsequent exposure | Any later manuscript review must be a separate record |

The dependency report is INDEPENDENT_REPROOF.md in the parent directory, SHA-256:

6173a1b3740523d2792461dc3a5518e70966c5d910e11864f57d554f05818b89

Its existing INDEPENDENT_FREEZE.json has SHA-256:

c2b7670bdf1b6260e5a7f311eefa92e4daa851ccc0be721e45111f8fe509ab1d

Both hashes were checked again during this attempt and matched. The earlier report was not edited.

**Actual check type:** a new statement-only mathematical re-proof using explicitly identified results of the earlier independent proof and its published Fox-calculus input, together with a newly worked out covering lemma. The proposed extension was challenged by analytical controls in §8. No mathematical program, numerical experiment, proof-assistant verification, or manuscript comparison was performed.

## 2. Exact statement tested

Let \(\Sigma\) be any nonempty set of primes, possibly infinite, and put
\[
\mathbf Z_\Sigma=\prod_{p\in\Sigma}\mathbf Z_p.
\]
Let \(P\) be the pro-\(\Sigma\) completion of a discrete closed oriented surface group of genus \(g\ge2\). Let \(c\) be an essential separating simple closed curve whose complementary sides have genera \(h\) and \(k=g-h\), where \(h,k\ge1\).

Use the closed derived series
\[
P^{[0]}=P,\qquad P^{[j+1]}=\overline{[P^{[j]},P^{[j]}]},
\qquad P_m=P/P^{[m]},
\]
and write \(X_z=\overline{\langle z\rangle}\) in the quotient being considered. A coefficient \(\lambda\in\mathbf Z_\Sigma\) is regular if \(\lambda_p\ne0\) for every \(p\in\Sigma\).

The conclusions to be checked, and proved below, are:

1. For every \(m\ge2\), \(X_c\cong\mathbf Z_\Sigma\).
2. For every nonzero \(\lambda\in\mathbf Z_\Sigma\), without requiring regularity,
   \[
   C_{P_2}(c^\lambda)=N_{P_2}(X_{c^\lambda})
      =N_{P_2}(X_c)=P_2',
   \qquad X_c\subsetneq P_2'.
   \tag{2.1}
   \]
3. For every \(m\ge3\) and every regular \(\lambda\),
   \[
   C_{P_m}(c^\lambda)=N_{P_m}(X_{c^\lambda})
      =N_{P_m}(X_c)=X_c.
   \tag{2.2}
   \]
4. The supplementary identity (1.1) holds for all \(\lambda\), including zero.

No assertion about the centralizer at \(m\ge3\) for a nonzero exponent with some zero primary components is part of (2.2). This report does not claim that regularity is necessary for that remaining case.

## 3. Algebraic setup and inherited lemmas

Choose a surface basis adapted to the two sides. With \([a,b]=aba^{-1}b^{-1}\), write
\[
r_H=\prod_{i=1}^{h}[a_i,b_i],\qquad
r_K=\prod_{i=h+1}^{g}[a_i,b_i],\qquad r=r_Hr_K.
\]
Up to based conjugacy and orientation, \(c=r_H\). It suffices to prove the assertions in this form: centralizers and normalizers transform under conjugacy, while replacing \(c\) by \(c^{-1}\) replaces \(\lambda\) by \(-\lambda\) and preserves all the stated ranges.

Let \(E\) be free pro-\(\Sigma\) on the \(2g\) displayed generators. Then
\[
P=E/\overline{\langle\!\langle r\rangle\!\rangle},\qquad
A=P^{\mathrm{ab}}=E^{\mathrm{ab}}\cong\mathbf Z_\Sigma^{2g}.
\]
Write \(A_i,B_i\) for the corresponding coordinate generators of \(A\), and set
\[
R=\mathbf Z_\Sigma[[A]]
  =\prod_{p\in\Sigma}R_p,\qquad R_p=\mathbf Z_p[[A]].
\]
The entire mixed-prime group \(A\) is retained in each \(R_p\).

The earlier frozen report proves the following facts:

* Multiplication by \(T-1\) on \(R_p\) is injective whenever the finite images of \(T\) have unbounded \(p\)-power order. In particular this holds for every coordinate generator \(A_i\) or \(B_i\). It also holds on \(R\).
* Multiplication by a nonzero scalar in \(\mathbf Z_p\) is injective on \(R_p\).
* The group map \(A\longrightarrow R_p^\times\) is faithful for every \(p\). A finite quotient distinguishes two different elements as different basis vectors in its group algebra, including when their difference occurs at a prime other than \(p\).
* If \((U_i)\) is a family of closed subgroups of a profinite group directed under reverse inclusion, then
  \[
  \bigcap_iU_i^{[j]}=\left(\bigcap_iU_i\right)^{[j]}.
  \tag{3.1}
  \]
  The proof reduces to finite quotients, in which the subgroup images stabilize at the image of the intersection.
* In the pro-\(\Sigma\) completion of every closed oriented surface of genus at least two, a simple nonseparating element \(x\) satisfies
  \[
  C_{G_\ell}(x^\lambda)=X_x
  \quad(\ell\ge2,\ \lambda\ \text{regular}).
  \tag{3.2}
  \]

The first three facts are in §§1–2 of the dependency report, (3.1) is its Lemma 6.1, and (3.2) is proved in its §§5–7. They are results already frozen before the separating statement was supplied.

### Fox-module description

The profinite Fox exact sequence and Magnus embedding used in the earlier report identify
\[
E_2\ \hookrightarrow\ A\ltimes R^{2g},
\qquad (a,v)(b,w)=(ab,v+aw),
\tag{3.3}
\]
with
\[
E_2'\cong\ker\delta,\qquad
\delta(v)=\sum_{i=1}^g\left(v_{a_i}(A_i-1)+v_{b_i}(B_i-1)\right).
\]
The Fox vector of \(r\) is
\[
w=(1-B_1,A_1-1,\ldots,1-B_g,A_g-1)=w_H+w_K,
\tag{3.4}
\]
where \(w_H\) is supported on the first \(h\) handles and \(w_K\) on the remaining \(k\) handles.

The closed normal subgroup generated by \(r\) in \(E_2\) is exactly \(Rw\): conjugation gives the \(A\)-translates of \(w\), and their closed additive span is \(Rw\). This module is closed because multiplication \(R\to R^{2g}\), \(f\mapsto fw\), has compact image. Hence
\[
P_2\ \hookrightarrow\ A\ltimes(R^{2g}/Rw),\qquad
P_2'\cong\ker\delta/Rw.
\tag{3.5}
\]
In these coordinates,
\[
c=(1,[w_H]),\qquad
c^\lambda=(1,[\lambda w_H]).
\tag{3.6}
\]
No assertion that the completed group ring is a domain is needed.

## 4. Metabelian centralizers and properness

Let \(y=(a,[v])\in P_2\). By (3.3)–(3.6), \(y\) centralizes \(c^\lambda\) if and only if there exists \(f\in R\) such that
\[
(a-1)\lambda w_H=f(w_H+w_K).
\tag{4.1}
\]
Choose one handle \(j>h\) on the complementary side. The \(a_j\)-coordinate of the left side is zero, so
\[
f(1-B_j)=0.
\]
Injectivity of \(1-B_j\) on \(R\) forces \(f=0\). Therefore (4.1) reduces to
\[
(a-1)\lambda w_H=0.
\tag{4.2}
\]

Assume \(\lambda\ne0\), and choose one \(p\in\Sigma\) with \(\lambda_p\ne0\). In \(R_p\), the \(a_1\)-coordinate of (4.2) gives
\[
(a-1)\lambda_p(1-B_1)=0.
\]
The scalar \(\lambda_p\) and the translation \(1-B_1\) are both injective on \(R_p\), so \(a-1=0\) in \(R_p\). Faithfulness of the full group \(A\) in \(R_p^\times\) gives \(a=1\).

Thus every centralizer element belongs to \(P_2'\). Conversely \(P_2'\) is abelian and contains \(c^\lambda\), so it centralizes that element. We have proved
\[
C_{P_2}(c^\lambda)=P_2'
\qquad(\lambda\ne0).
\tag{4.3}
\]
Only one nonzero primary component is needed. This calculation covers arbitrary mixed or infinite prime sets.

### Properness of \(X_c\) in \(P_2'\)

The elements \(c\) and \(a_1ca_1^{-1}\) both belong to \(P_2'\). Suppose the latter belonged to \(X_c\). Then for some \(\beta\in\mathbf Z_\Sigma\) it would equal \(c^\beta\), so (3.5) would give
\[
(A_1-\beta)w_H=f(w_H+w_K)
\]
for some \(f\in R\). The complementary handle again forces \(f=0\), and the \(a_1\)-coordinate then forces \(A_1=\beta\) in \(R\).

Augmentation gives \(\beta=1\), contradicting the nontriviality of \(A_1\) as a group element in its completed group ring. Thus
\[
a_1ca_1^{-1}\in P_2'\setminus X_c,
\]
and \(X_c\subsetneq P_2'\), as asserted.

## 5. Full order and normalizer rigidity in every quotient

### A two-sided Heisenberg quotient

For each \(p\in\Sigma\), work in the pro-\(p\) group \(UT_3(\mathbf Z_p)\). Put
\[
U=I+E_{12},\qquad V=I+E_{23},\qquad Z=I+E_{13}.
\]
Then \(Z\) is central, \([U,V]=Z\), and \([U,V^{-1}]=Z^{-1}\).

Define a homomorphism from the free pro-\(\Sigma\) group \(E\) by
\[
a_1\longmapsto U,\quad b_1\longmapsto V,\quad
a_{h+1}\longmapsto U,\quad b_{h+1}\longmapsto V^{-1},
\]
and send all other basis elements to \(I\). It sends \(r_H\) to \(Z\), \(r_K\) to \(Z^{-1}\), and \(r=r_Hr_K\) to \(I\). It therefore factors through \(P\).

The Heisenberg group is metabelian, so the resulting map factors through every \(P_m\), \(m\ge2\). In each such quotient, the image of \(c^\beta\) is \(Z^{\beta_p}\), whose central coordinate is \(\beta_p\).

If \(c^\beta=1\) in \(P_m\), then \(\beta_p=0\) for every \(p\). Thus the continuous power map
\[
\mathbf Z_\Sigma\longrightarrow X_c,\qquad \beta\longmapsto c^\beta
\]
is injective as well as surjective. A continuous bijection between compact Hausdorff groups is an isomorphism, so
\[
X_c\cong\mathbf Z_\Sigma
\qquad(m\ge2).
\tag{5.1}
\]
The matrices are integral over \(\mathbf Z_p\); no inversion of \(2\) or \(3\) occurs.

### Every nonzero exponent

Let \(\lambda\ne0\), and let
\[
\Pi=\{p\in\Sigma:\lambda_p\ne0\}.
\]
By (5.1), \(X_{c^\lambda}\) is isomorphic to \(\prod_{p\in\Pi}\mathbf Z_p\). If \(t\in P_m\) normalizes it, then conjugation is a continuous automorphism of this procyclic group, so
\[
t c^\lambda t^{-1}=(c^\lambda)^u
\]
for a unit \(u\in\prod_{p\in\Pi}\mathbf Z_p^\times\).

Apply the \(p\)-adic Heisenberg quotient for each \(p\in\Pi\). The image of \(c^\lambda\) is central, so conjugation leaves its central coordinate unchanged. Therefore
\[
\lambda_p=\lambda_pu_p.
\]
Since \(\lambda_p\ne0\) in the integral domain \(\mathbf Z_p\), we have \(u_p=1\). This holds for every \(p\in\Pi\). Thus \(t\) centralizes \(c^\lambda\), proving
\[
N_{P_m}(X_{c^\lambda})=C_{P_m}(c^\lambda)
\qquad(m\ge2,\ \lambda\ne0).
\tag{5.2}
\]
In particular, at \(\lambda=1\),
\[
N_{P_m}(X_c)=C_{P_m}(c).
\tag{5.3}
\]

### The zero exponent

If \(\lambda=0\), then \(c^\lambda=1\) and \(X_{c^\lambda}=\{1\}\). Consequently
\[
N_{P_m}(X_{c^0})=C_{P_m}(c^0)=P_m.
\tag{5.4}
\]
This proves (1.1) for every exponent, with the zero case interpreted correctly.

Combining (4.3), (5.2), and (5.3) proves all of the metabelian assertion (2.1).

## 6. A separating curve becomes nonseparating in explicit abelian covers

This is the new geometric ingredient.

Let \(\Gamma=\pi_1(S)\) be the discrete oriented surface group, with \(S\) of genus \(g\). Cutting \(S\) along \(c\) gives connected compact surfaces \(S_H,S_K\), of genera \(h,k\), each with one boundary circle.

Let \(n>1\) be an integer all of whose prime factors lie in \(\Sigma\). Consider the regular finite cover
\[
S_n\longrightarrow S
\]
associated to the homomorphism
\[
\Gamma\longrightarrow H_1(S,\mathbf Z/n)
\cong Q_n=(\mathbf Z/n)^{2g}.
\tag{6.1}
\]
Relative to the adapted basis,
\[
Q_n=Q_H\oplus Q_K,\qquad
Q_H\cong(\mathbf Z/n)^{2h},\quad
Q_K\cong(\mathbf Z/n)^{2k}.
\tag{6.2}
\]
The images of \(\pi_1(S_H)\) and \(\pi_1(S_K)\) are exactly \(Q_H\) and \(Q_K\).

### Components and the dual graph

The preimage of \(S_H\) has \([Q_n:Q_H]=|Q_K|\) connected components, indexed by \(Q_K\). Similarly the preimage of \(S_K\) has \(|Q_H|\) components, indexed by \(Q_H\).

The element \(c\) has zero abelianization, hence trivial image in \(Q_n\). Its boundary monodromy is therefore trivial. There are exactly \(|Q_n|\) lifts of \(c\), each mapping to \(c\) with degree one.

The dual graph of the resulting decomposition of \(S_n\) has one vertex for each lifted side component and one edge for each lifted boundary circle. Label an edge by \(q=(a,b)\in Q_H\oplus Q_K\). Its endpoints are the \(S_H\)-component labeled by \(b\) and the \(S_K\)-component labeled by \(a\). Hence there is exactly one edge between every pair of vertices of opposite type:
\[
\mathcal G_n=K_{|Q_K|,\,|Q_H|}
            =K_{n^{2k},\,n^{2h}}.
\tag{6.3}
\]
Since \(h,k\ge1\) and \(n>1\), both parts have at least two vertices. Every edge lies on a four-cycle. Explicitly, for an edge \((a,b)\), choose \(a'\ne a\) and \(b'\ne b\); its endpoints remain joined by the other three edges of the rectangle through \(a',b'\). Thus no edge is a bridge.

### Why the selected lift is nonseparating

Cutting \(S_n\) along one selected lift of \(c\) removes exactly the corresponding edge gluing from this decomposition. Each lifted side component remains a connected surface with boundary. The cut surface is connected exactly when the dual graph with that edge removed is connected.

By (6.3), the edge is not a bridge. The cut surface is therefore connected: every lift of \(c\) is a simple nonseparating curve in \(S_n\). Because each lift has degree one, the based lift of the element \(c\) traverses its selected circle once. It is not a proper power of that circle.

The genus of \(S_n\) is \(1+n^{2g}(g-1)\ge2\), by multiplication of Euler characteristic under a finite cover.

### The corresponding pro-\(\Sigma\) subgroups form the required family

Let
\[
U_n=\ker\bigl(P\longrightarrow A/nA\bigr)
    =\pi^{-1}(nA),\qquad \pi:P\to A.
\tag{6.4}
\]
Then \(U_n\) is open and normal, contains \(P'\), and is the pro-\(\Sigma\) completion of \(\pi_1(S_n)\).

For completeness, the last identification uses the full induced pro-\(\Sigma\) topology. If a normal subgroup of \(\pi_1(S_n)\) has finite \(\Sigma\)-index, intersect its conjugates by representatives of \(\Gamma/\pi_1(S_n)\). The resulting subgroup is normal in \(\Gamma\), and its total index has only primes in \(\Sigma\). Thus every finite pro-\(\Sigma\) quotient topology of the covering group is induced from \(\Gamma\), and completion gives precisely \(U_n\).

The integers \(n>1\) with prime factors in \(\Sigma\) form a directed system under divisibility, with common refinement given by their least common multiple. Moreover
\[
\bigcap_n nA=0:
\]
for each \(p\in\Sigma\), the subfamily \(n=p^r\) forces every \(p\)-adic coordinate in the intersection to vanish. Consequently
\[
\bigcap_nU_n=P'.
\tag{6.5}
\]
Combining (6.5) with the inherited intersection lemma (3.1) gives
\[
\bigcap_n U_n^{[m-1]}=(P')^{[m-1]}=P^{[m]}.
\tag{6.6}
\]

Thus there is an explicit directed family of closed-surface subgroups, with intersection \(P'\), in each of which \(c\) is represented by a simple nonseparating curve.

## 7. Centralizers at every depth \(m\ge3\)

Fix \(m\ge3\), let \(\lambda\) be regular, and suppose \(y\in P_m\) centralizes \(c^\lambda\).

Project to \(P_2\). By (4.3), the image of \(y\) belongs to \(P_2'\). Therefore \(y\in P_m'\), and we can choose a lift \(\widetilde y\in P'\).

For every subgroup \(U_n\) in §6, we have
\[
P^{[m]}\subset U_n^{[m-1]}.
\tag{7.1}
\]
Indeed \(P'\subset U_n\), and taking \(m-1\) further derived steps gives this inclusion. It follows that the image of \(\widetilde y\) in \(U_n/U_n^{[m-1]}\) centralizes the image of \(c^\lambda\).

In \(U_n\), the curve \(c\) is simple nonseparating by §6. The genus is at least two, and \(m-1\ge2\). We may therefore apply the earlier frozen nonseparating theorem (3.2), obtaining a coefficient \(\beta_n\in\mathbf Z_\Sigma\) with
\[
\widetilde y\equiv c^{\beta_n}\pmod{U_n^{[m-1]}}.
\tag{7.2}
\]

Since \(m-1\ge2\), the subgroup \(U_n^{[m-1]}\) is contained in \(P''\). Reducing (7.2) modulo \(P''\) shows that the image of \(\widetilde y\) in \(P_2\) is \(c^{\beta_n}\). The full order statement (5.1), already valid in \(P_2\), implies that this coefficient is unique. Hence all \(\beta_n\) equal one \(\beta\).

Thus
\[
\widetilde y c^{-\beta}\in\bigcap_n U_n^{[m-1]}
                         =P^{[m]}
\]
by (6.6). Therefore \(y=c^\beta\) in \(P_m\).

Every element of \(X_c\) plainly centralizes \(c^\lambda\), so
\[
C_{P_m}(c^\lambda)=X_c
\qquad(m\ge3,\ \lambda\ \text{regular}).
\tag{7.3}
\]
Equations (5.2), (5.3), and (7.3) prove the full assertion (2.2).

The proof uses the established nonseparating theorem only after constructing covers in which the separating curve has become nonseparating. It does not apply that theorem directly to the original separating curve.

## 8. Adversarial controls and precise scope

### 8.1 A common false strengthening at depth two

The metabelian centralizer is not \(X_c\): §4 explicitly gives the element
\[
a_1ca_1^{-1}\in P_2'\setminus X_c,
\]
and it centralizes \(c\) because \(P_2'\) is abelian. Thus a self-centralizing conclusion beginning at \(m=2\) would be false, even at exponent \(1\).

### 8.2 Zero exponent

At \(\lambda=0\), the centralizer and the normalizer of the generated subgroup are both \(P_m\). Hence “nonzero” cannot be omitted from (2.1), and zero cannot be added to the cyclic-centralizer range (2.2).

The normalizer-centralizer identity (1.1) nevertheless remains true at zero. One must distinguish it from the equality with \(N(X_c)\): the latter is \(P_2'\) at depth two and \(X_c\) at greater depth, not the whole \(P_m\).

### 8.3 Depth one

The separating curve belongs to \(P'\), so its image in \(P_1\) is \(1\). Thus \(X_c\cong\mathbf Z_\Sigma\) fails at \(m=1\). The full-order assertion correctly begins at depth two.

### 8.4 Essentiality and the two positive genera

If one side had genus zero, it would be a disk and \(c\) would be null-homotopic in the closed surface. Then \(c=1\), so the full-order and nonzero-exponent centralizer assertions would fail.

The assumptions \(h,k\ge1\) also have two visible roles in the proof: they provide one handle on each side for the Heisenberg quotient, and ensure that both parts of the dual graph have at least two vertices. A torus has no essential separating simple curve of the stipulated kind.

### 8.5 Side interchange does not produce an inner inversion

When the two genera coincide, an external surface symmetry may interchange the sides. This does not supply an element of \(P_m\) that normalizes \(X_c\) by inversion. If such an inner conjugation existed, the Heisenberg quotients would force \(1=-1\) in every \(\mathbf Z_p\), which is false, including for \(\mathbf Z_2\). The normalizer argument concerns inner conjugation by elements of \(P_m\), not arbitrary outer automorphisms.

### 8.6 Small primes, divisible integers, and infinite prime sets

The Heisenberg matrices and commutator identities work over \(\mathbf Z_2\) and \(\mathbf Z_3\) without alteration. The group-ring argument divides neither by an integer exponent nor by its primary component; it uses injectivity of multiplication by a nonzero \(\lambda_p\).

In the covering argument one may use \(n=2^r\) or \(n=3^r\) when the corresponding prime belongs to \(\Sigma\). For infinite \(\Sigma\), the family of all finite \(\Sigma\)-integers still has intersection (6.5). No finiteness of \(\Sigma\), no unit hypothesis on \(\lambda\), and no coprimality condition on a positive integer exponent is required.

### 8.7 Why arbitrary abelian covers would be an unsafe shortcut

Not every abelian cover makes a separating curve nonseparating. For example, take a nontrivial abelian quotient supported entirely on the \(H\)-side and trivial on the \(K\)-side. Its dual graph has one \(H\)-vertex, one \(K\)-vertex per deck element, and exactly one edge to each such vertex. It is a star, so every lifted curve is separating.

This is an analytical adverse control for the new topological step. The proof deliberately uses the explicit congruence covers (6.1), whose quotient is nontrivial on both sides and whose dual graph is the complete bipartite graph (6.3).

### 8.8 Higher-depth exponents with some zero components

For \(\lambda\ne0\) with a zero primary component and \(m\ge3\), identity (1.1) is proved, but the value of its common centralizer-normalizer is not determined here. The proof of (7.3) invokes the regular-exponent nonseparating theorem. No necessity assertion for that regularity condition in the separating setting is inferred without a further argument.

### Scope table

| Exponent and depth | \(C(c^\lambda)=N(X_{c^\lambda})\) | \(N(X_c)\) |
|---|---|---|
| \(\lambda=0,\ m=2\) | \(P_2\) | \(P_2'\) |
| \(\lambda\ne0,\ m=2\) | \(P_2'\) | \(P_2'\) |
| \(\lambda=0,\ m\ge3\) | \(P_m\) | \(X_c\) |
| \(\lambda\) regular, \(m\ge3\) | \(X_c\) | \(X_c\) |
| \(\lambda\ne0\) with some zero components, \(m\ge3\) | Equality proved; common subgroup not determined here | \(X_c\) |

## 9. Sources, dependency limits, and check ledger

The prior frozen report is the direct dependency for the translation lemma, completed-group-ring facts, derived-intersection lemma, and nonseparating theorem. Its exact digest appears in §1.

The inherited external mathematical input is:

Yamaguchi, N. (2026). *Center-freeness of finite-step solvable groups arising from anabelian geometry* (arXiv:2601.07112v4). https://arxiv.org/abs/2601.07112v4

Pinned source: https://arxiv.org/pdf/2601.07112v4

Precise input locator: §1.1, pp. 4–5, Proposition 1.1, the profinite Fox exact sequence. This source was directly read during the earlier protected attempt. It attributes that sequence to Ihara's Appendix Theorem A-2; no new direct read of Ihara is claimed here.

The present report does not attribute the separating extension or its complete-bipartite-cover proof to Yamaguchi. Those are the statement-only deductions displayed in this record.

| Check | Actual method | Result |
|---|---|---|
| Full order of the separating element at every depth | Explicit two-sided integral Heisenberg quotient for every \(p\in\Sigma\) | Proved |
| Metabelian centralizer for every nonzero exponent | Fox-module calculation, first using the complementary handle and then one nonzero primary component | Proved |
| Properness in \(P_2'\) | Explicit conjugate outside \(X_c\) | Proved |
| Normalizer-centralizer equality for every exponent | Heisenberg rigidity on the nonzero support; separate zero-exponent calculation | Proved |
| Nonseparating lifts in the selected covers | Exact component count and complete bipartite dual graph | Proved |
| Sufficiency of the cover family | Directed congruence subgroups with intersection \(P'\) | Proved |
| Higher-depth regular-exponent centralizer | Earlier nonseparating theorem applied in the selected covers, followed by derived intersection | Proved |
| Unsafe replacement by arbitrary abelian covers | Explicit one-sided quotient with a star dual graph | Refuted |
| Other natural boundary cases | Analytical controls in §8 | Scope recorded |
| Manuscript or new author-proof review | Not performed before freeze | No comparison claim |
| Code, numerical computation, or formal replay | None written or run | No computational claim |

## 10. Freeze rule

SEPARATING_INDEPENDENT_FREEZE.json records the UTC completion time, this file's SHA-256 digest, the earlier frozen dependency hashes, the exact allowed exposure, and the absence of mathematical code or formal replay. This report must remain unchanged after the hash is communicated. Any later author-proof exposure or manuscript comparison must be recorded in a separate file.
