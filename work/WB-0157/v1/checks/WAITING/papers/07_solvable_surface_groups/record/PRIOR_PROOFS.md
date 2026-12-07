# Preserved original auxiliary proofs

These are proofs from the supplied, unposted AI-produced manuscript, retained when the main text was strengthened or shortened. They are not third-party source copies. Original integer conclusions were checked again in this audit. The original source hash and statement inventory are recorded separately.

## Integer translation argument, after Yamaguchi

```latex
\begin{lemma}[Translation in a completed group ring]\label{lem-solvable-translation}
Let $B$ be the product of a finite abelian $\Sigma$-group and finitely many
copies of $\Zs$. Let $t$ generate the last factor in
\[
 \mathcal R=\Zs[[B\times\Zs]].
\]
For every nonzero integer $n$, multiplication by $t^n-1$ on $\mathcal R$
is injective. If
$R=\Zs[[\Zs^d]]$ with coordinate generators $t_1,\ldots,t_d$ and $d\ge2$,
then
\[
 R/(t_1^n-1)R\cong
 \Zs[[(\Zs/n\Zs)\times\Zs^{d-1}]],
\]
and multiplication by $t_2-1$ on this quotient is injective.
\end{lemma}
\begin{proof}
The coefficient argument is that of \citet[Lemma~1.4]{YamaguchiCenter};
we verify it with the stated additional finite factor.
A negative $n$ reduces to a positive one by multiplication by a unit.
Put $\mathcal A=\Zs[[B]]$ and write
$\mathcal R=\varprojlim_{M\in\Qs}\mathcal A[C_M]$.
Let $n_\Sigma$ be the positive factor of $n$ supported on $\Sigma$.
If $(t^n-1)f=0$ and $M$ is divisible by $n_\Sigma$, the coefficients of
$f$ at level $C_M$ are constant on residue classes modulo $n_\Sigma$,
because $\gcd(n,M)=n_\Sigma$.
At level $C_{kM}$, for any $k\in\Qs$, coefficients at indices differing
by $M$ are equal. Projection to $C_M$ sums $k$ such coefficients.
Every coefficient at level $M$ therefore belongs to $k\mathcal A$ for
every $k\in\Qs$.

The intersection $\bigcap_k k\mathcal A$ is zero: projection to a finite
quotient of $B$ reduces this to the coefficientwise assertion
$\bigcap_k k\Zs=0$. Hence $f$ vanishes at every cofinal level $M$, and
$f=0$. Finite-level translation can have nonzero fixed vectors; it is the
projection through all larger levels that forces the vanishing.

The ideal $(t_1^n-1)R$ is closed, since it is the image of the compact group
$R$ under multiplication. At a coordinate quotient $(\Z/q)^d$ with
$n_\Sigma\mid q$, its group-ring quotient by $t_1^n-1$ replaces the first
coordinate by $\Z/n_\Sigma$. Compactness of the compatible preimage
fibres shows that passage to the inverse limit commutes with this quotient.
This gives the displayed isomorphism. The preceding translation argument,
applied to the second coordinate and with the finite first coordinate
included in $B$, gives the last assertion.
\end{proof}

```

## Longer surface-relation proof of the known orientation obstruction

The pro-prime antecedent is Quadrelli–Weigel (2020), Propositions2.1 and5.2; the main article now gives that credit and retains a shortened complete pro-Sigma proof.

```latex
\begin{proposition}[Closed-surface orientations]\label{prop-solvable-hilbert90-obstruction}
Let $P$ be the pro-$\Sigma$ completion of a closed oriented genus-$g$
surface group, $g\ge2$, and let $\ell\in\Sigma$.
An $\ell$-orientation of $P$ with infinite image does not satisfy
formal Hilbert~90.
\end{proposition}
\begin{proof}
Suppose $\theta$ has infinite image. Pass to the open normal subgroup
$H=\ker(P\to(\Z/\ell^2)^\times)$ induced by $\theta$.
Its quotient is a finite $\Sigma$-group, and
Lemma~\ref{lem-solvable-cover-topology} identifies $H$ with the
pro-$\Sigma$ group of a closed oriented covering surface.
The image $\theta(H)$ is still infinite and lies in $1+\ell^2\Z_\ell$.
Let $s\ge2$ be the least valuation of $\theta(h)-1$ among its nonidentity
values. Choose a geometric handle basis $a_i,b_i$ of $H$, and set
\[
 \alpha_i=\frac{\theta(a_i)-1}{\ell^s}\pmod\ell,
 \qquad
 \beta_i=\frac{\theta(b_i)-1}{\ell^s}\pmod\ell.
\]
At least one of these coefficients is nonzero. Otherwise all topological
generators, and hence $H$, would map into $1+\ell^{s+1}\Z_\ell$,
contradicting the definition of $s$.

A continuous crossed homomorphism $f:H\to T/\ell^{s+1}T$ obeys
$f(uv)=f(u)+\theta(u)f(v)$.
Writing $u_i=f(a_i)$ and $v_i=f(b_i)$, evaluation on one commutator gives
\[
 f([a_i,b_i])=(1-\theta(b_i))u_i+(\theta(a_i)-1)v_i.
\]
Every commutator has character one, so evaluation on the surface relator
and division by $\ell^s$ give the necessary condition
\begin{equation}\label{eq-solvable-orientation-obstruction}
 \sum_i(-\beta_i\overline u_i+\alpha_i\overline v_i)=0
 \quad\text{in }\F_\ell.
\end{equation}
This is a nonzero linear condition on the mod-$\ell$ generator values.
But $\theta$ is trivial modulo $\ell$, and all assignments of generator
values in $\F_\ell$ define continuous homomorphisms from $H$ to $\F_\ell$,
since its abelianization is free over $\Zs$.
Choose an assignment violating
\eqref{eq-solvable-orientation-obstruction}.
It defines a class of $H^1(H,T/\ell T)$ that cannot lift to
$H^1(H,T/\ell^{s+1}T)$.
Coboundaries reduce to zero modulo $\ell$, so changing representatives
cannot remove the obstruction. This contradicts formal Hilbert~90.
\end{proof}

```
