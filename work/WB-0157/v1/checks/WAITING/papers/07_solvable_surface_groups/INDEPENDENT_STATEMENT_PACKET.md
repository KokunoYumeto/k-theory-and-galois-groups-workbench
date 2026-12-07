# Paper 07: protected statement packet

## Provenance

This packet records only the definitions and proposed statements supplied to the independent checker by the coordinating agent. It contains no manuscript text or draft proof. It was written on 2026-12-07 UTC before the checker opened any paper 07 manuscript, notes, run records, or source file.

The original two targets were supplied after paper 01 was completed at 2026-12-06 23:55:51 UTC. The exponent extensions below were supplied while the statement-only attempt remained protected. The checker is GPT-6 Astra Pro; the inherited effort setting is not exposed.

## Definitions

Let \(\Sigma\) be any nonempty set of primes and \(\mathbf Z_\Sigma=\prod_{p\in\Sigma}\mathbf Z_p\). All completions are pro-\(\Sigma\) completions of the indicated discrete oriented surface groups. Write

\[
G^{[0]}=G,\qquad G^{[j+1]}=\overline{[G^{[j]},G^{[j]}]},\qquad G_m=G/G^{[m]},\qquad X_u=\overline{\langle u\rangle}.
\]

A profinite group \(G\) is slim if \(C_G(H)=1\) for every open subgroup \(H\subset G\).

## Original target 1

Let \(P\) be the pro-\(\Sigma\) completion of the closed oriented surface group of genus \(g\ge2\), presented by

\[
\langle a_1,b_1,\ldots,a_g,b_g\mid\prod_{i=1}^g[a_i,b_i]=1\rangle.
\]

Let \(x\) be represented by an oriented based simple nonseparating closed curve. For every \(m\ge2\) and positive integer \(n\), the proposed statement is

\[
C_{P_m}(x^n)=N_{P_m}(X_{x^n})=X_x\cong\mathbf Z_\Sigma,
\]

and \(P_m\) is slim.

## Original target 2

Let \(F\) be the pro-\(\Sigma\) completion of a once-punctured oriented surface group of genus \(g\ge1\), free on \(a_1,b_1,\ldots,a_g,b_g\), and let

\[
c=\left(\prod_{i=1}^g[a_i,b_i]\right)^{-1}.
\]

For every positive integer \(n\), the proposed statements are

\[
C_{F_2}(c^n)=N_{F_2}(X_c)=F_2',\qquad X_c\cong\mathbf Z_\Sigma,\qquad X_c\subsetneq F_2',
\]

and, for every \(m\ge3\),

\[
C_{F_m}(c^n)=N_{F_m}(X_c)=X_c\cong\mathbf Z_\Sigma.
\]

## Additional statement-only targets

1. A coefficient \(\lambda\in\mathbf Z_\Sigma\) is called regular here if \(\lambda_p\ne0\) for every \(p\in\Sigma\). Replace the positive integer exponent \(n\) in both original targets by any regular \(\lambda\). In target 1 replace \(X_{x^n}\) by \(X_{x^\lambda}\). In target 2 the stated normalizer remains \(N(X_c)\).
2. Test the sharpness of the regularity hypothesis in the closed-surface metabelian case: a zero primary component of \(\lambda\) should make the cyclic centralizer formula fail.
3. In the once-punctured metabelian case, test the stronger statement for every nonzero \(\lambda\), even with some zero primary components:

\[
C_{F_2}(c^\lambda)=N_{F_2}(X_{c^\lambda})=F_2',\qquad N_{F_2}(X_c)=F_2'.
\]

The checker was not asked to decide the once-punctured higher-depth centralizers for a nonzero exponent having some zero primary components.

## Exposure restriction

Public primary mathematical sources may be read. Paper 07 draft proofs, the supplied manuscript, other checkers' notes, and run records must remain unopened until the independent report is frozen and its hash reported.
