# Independent characteristic-p reconstruction: second worker

## Status and provenance

**Outcome: the stated full nonabelian injectivity assertion is neither proved nor refuted by this reconstruction.** The work establishes several rigorous reductions, a useful sufficient condition, and a concrete failure of the corresponding abelian assertion. It identifies an exact remaining nonabelian obstruction. The abelian example is not presented as a counterexample to the requested assertion.

Worker metadata: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. Date: 30 November 2026.

The worker began from the assigned statement and did not open the original attachment, any existing source file, any earlier proof or audit, or any other agent's work. Only files newly created by this worker and independently downloaded primary-source files were read.

There was one incidental exposure in the first broad search result list: a personal-mirror result titled “The p-adic section conjecture | Plectis Atlas” displayed a characteristic-zero Kummer excerpt. The page was not opened. The worker immediately disclosed the incident to the parent and froze the reasoning that existed before the search returned. The separate pre-exposure record contains the URL, result identifier, exact short quotations, and mathematical content of the displayed excerpt. Therefore this run must **not** be labelled wholly unexposed. The excerpt did not supply a characteristic-p argument or remove the missing p-primary case.

All mathematical conclusions below are scoped to the arguments actually given. The published sources establish a historical unresolved case; this report does not claim to certify the worldwide research status as of 2026.

## 1. Exact formulation

Let \(k=\mathbf F_q\), of characteristic \(p\), and let \(C/k\) be smooth, proper, geometrically connected, with \(g(C)\ge 2\). Set
\[
 \Delta=\pi_1(C_{\bar k})^{(p')},\qquad
 \Pi=\pi_1(C)/\ker\{\pi_1(C_{\bar k})\to\Delta\}.
\]
Thus
\[
 1\longrightarrow\Delta\longrightarrow\Pi
 \overset{\mathrm{pr}}{\longrightarrow}G_k\longrightarrow1.
\]
The entire group \(G_k\simeq\widehat{\mathbf Z}\), including its pro-p factor, remains in this sequence.

For a finite extension \(k'/k\), the relevant arithmetic group is
\[
 \Pi_{k'}=\mathrm{pr}^{-1}(G_{k'}).
\]
Its geometric kernel remains \(\Delta\). Let
\[
 \kappa_{k'}:C(k')\longrightarrow
 \operatorname{Sec}(\Pi_{k'}\to G_{k'})/\Delta
\]
be the point-section map. The target assertion is injectivity of every \(\kappa_{k'}\). Neither section surjectivity nor a quotient of the constant-field Galois group is involved.

A finite étale cover is admissible here when its geometric Galois closure has order prime to p. Merely having degree prime to p is not a sufficient substitute for this condition.

## 2. What abelian Kummer theory actually proves

Fix \(x\in C(k)\) and use it to define \(i_x:C\to J=\operatorname{Pic}^0(C)\), \(z\mapsto[z-x]\). The geometric abelianization is
\[
 \Delta^{\mathrm{ab}}\simeq T^{(p')}J
   =\prod_{\ell\ne p}T_\ell J.
\]
For \(\ell\ne p\), the finite étale multiplication map \([\ell^n]:J\to J\) gives an injection
\[
 J(k)/\ell^nJ(k)\hookrightarrow H^1(G_k,J[\ell^n]).
\]
The image of a point-section difference under abelianization is the compatible Kummer class of its Abel–Jacobi difference. This identification is explicitly checked in Saïdi and Tamagawa (2009, proof of Proposition 1.8(vi), pp. 146–147).

Consequently,
\[
 \kappa_k(x)=\kappa_k(y)
 \quad\Longrightarrow\quad
 [y-x]\in\bigcap_{\ell\ne p,\ n\ge1}\ell^nJ(k)
 =J(k)[p^\infty].                                      \tag{2.1}
\]
The final equality is elementary finite abelian-group theory: multiplication by any \(\ell\ne p\) is an automorphism on the p-primary part, while sufficiently high powers of \(\ell\) eliminate the \(\ell\)-primary component from this intersection.

Conversely, p-primary differences have zero prime-to-p abelian Kummer class. This converse is only an assertion about the geometrically abelian quotient, not about \(\Pi\).

If \(x\ne y\), then \([y-x]\ne0\): a principal divisor \(y-x\) would give a degree-one morphism \(C\to\mathbf P^1\), contradicting positive genus. Therefore:

**Proved sufficient condition.** If \(J(k)[p^\infty]=0\), the requested point-section map over k is injective. More generally, it is enough that no nonzero p-primary element of \(J(k)\) be represented by the difference of two k-rational points. The same proof applies separately over every finite extension.

In particular, if the geometric Jacobian has no nonzero p-power torsion points, this establishes injectivity over every finite extension. This special case must not be silently imposed on an arbitrary curve.

Extending constants does not eliminate an already nonzero p-primary divisor class. The natural injection \(J(k)\to J(k')\) preserves its exact order. Thus constant-field extension alone cannot turn (2.1) into \([y-x]=0\).

## 3. A concrete abelian obstruction in the required genus range

Consider the smooth projective normalization over \(\mathbf F_2\) of
\[
 y^2+y=x+\frac1x+\frac1{x+1}
       =x+\frac1{x(x+1)}.                               \tag{3.1}
\]
Let \(P_0,P_1,P_\infty\) denote the unique points above \(0,1,\infty\).

Here is an independent verification of the relevant geometry. The right side has exactly three simple poles. It cannot be \(h^2+h\) over \(\overline{\mathbf F}_2(x)\), since a pole of \(h^2+h\) has even order. Hence the Artin–Schreier extension is geometrically connected and separable of degree two. At each simple pole it is totally ramified, with residue degree one and different exponent two. Locally, if \(t\) is a parameter at a pole and \(u=1/y\), the equation gives \(t=a u^2+a u^3+O(u^4)\), with \(a\ne0\); the differential has order two, giving that different exponent. Riemann–Hurwitz gives
\[
 2g(C)-2=2(-2)+3\cdot2=2,
\]
so \(g(C)=2\). All three ramification points are \(\mathbf F_2\)-rational.

The rational functions x and x+1 have divisors
\[
 \operatorname{div}(x)=2(P_0-P_\infty),\qquad
 \operatorname{div}(x+1)=2(P_1-P_\infty).                \tag{3.2}
\]
Each of the three pairwise point differences is nonzero and has order two. Nonvanishing again follows from the impossibility of a degree-one function on a positive-genus curve. Therefore the three distinct rational points have identical prime-to-2 **abelian** point-section classes.

A small reproducible arithmetic check was also performed. Equation (3.1) has no nonpole rational fibers over \(\mathbf F_2\), and no nonpole points over \(\mathbf F_4\), so
\[
 \#C(\mathbf F_2)=\#C(\mathbf F_4)=3.
\]
There are no closed points of degree two and there are six effective rational divisors of degree two. For a genus-two curve, Riemann–Roch says that every degree-two divisor class is effective, the canonical class has three effective rational representatives over \(\mathbf F_2\), and every other degree-two class has exactly one. Hence
\[
 \#J(\mathbf F_2)=6-(3-1)=4.
\]
The two distinct nonzero classes in (3.2), together with their sum, show
\[
 J(\mathbf F_2)\simeq(\mathbf Z/2\mathbf Z)^2.
\]
The accompanying Python file checks the finite-field point counts; the genus and divisor arguments above are mathematical, not inferred from enumeration.

This example demonstrates that the missing case is real already in genus two. It gives **no conclusion** about whether these three points have equal classes in the full nonabelian \(\Pi\).

## 4. Nonabelian centralizers: a valid rigidity statement with a limited consequence

The relevant rigidity input is
\[
 C_\Delta(s(H))=1                                      \tag{4.1}
\]
for a section on any open subgroup \(H\subset G_k\). It follows from Saïdi and Tamagawa (2009, Lemma 1.7, p. 144). One way to understand its mechanism is to put a hypothetical nontrivial centralizing geometric element into the abelianization of a suitable finite étale neighborhood; it would yield a nonzero invariant prime-to-p Tate-module element, whereas a Jacobian over a finite field has only finitely many rational points.

Two useful consequences can be proved directly.

### 4.1. Equality after finite extension already implies equality before it

Suppose two sections \(s_1,s_2:G_k\to\Pi\), after a geometric conjugation, agree on an open subgroup H. For every \(\gamma\in G_k\), both \(s_1(\gamma)\) and \(s_2(\gamma)\) commute with the common subgroup \(s_1(H)=s_2(H)\), because \(G_k\) is abelian. Their quotient lies in \(\Delta\), and (4.1) forces it to be 1. Thus \(s_1=s_2\).

This proves injectivity of restriction on section classes. It does not prove injectivity of the map from rational points to section classes.

### 4.2. Full-group conjugacy and geometric conjugacy agree for rational-point sections

A section is uniquely determined by its image, since projection maps that image isomorphically onto \(G_k\). If \(aD_xa^{-1}=D_y\) with \(a\in\Pi\), write
\[
 a=\delta s_x(\gamma),\qquad \delta\in\Delta.
\]
The second factor normalizes \(D_x\). Thus \(aD_xa^{-1}=\delta D_x\delta^{-1}\). Consequently no ambiguity between \(\Pi\)-conjugacy and \(\Delta\)-conjugacy rescues the requested assertion.

A logical trap is worth recording precisely. Self-centralizing stabilizers separate different lifts *above one geometric point*. They do not imply that points in two different geometric fibers have different stabilizers. An abstract group can act on two disjoint copies of the same homogeneous space; points in those two components have equal stabilizers. That observation is only a diagnostic of the proposed inference, not an algebraic-curve counterexample.

## 5. Exact reduction to the exceptional commensurability locus

Let \(\widetilde C\) be the profinite étale covering determined by \(\Pi\), with constant field \(\bar k\). For a closed point \(\widetilde z\), let \(D_{\widetilde z}\subset\Pi\) be its stabilizer. Since C is proper, there is no inertia at its points, and projection identifies \(D_{\widetilde z}\) with the absolute Galois group of the residue field downstairs.

Define an exceptional pair to be distinct points \(\widetilde x,\widetilde y\) whose decomposition subgroups are commensurable. Write \(\widetilde E\) for the union of these pairs and \(E_C\) for its image in C.

**Proved equivalence.**
\[
 \bigl(\kappa_{k'}\text{ is injective for every finite }k'/k\bigr)
 \quad\Longleftrightarrow\quad \widetilde E=\varnothing. \tag{5.1}
\]

For the forward implication, suppose an exceptional pair exists. Let
\[
 Z=D_{\widetilde x}\cap D_{\widetilde y}.
\]
The subgroup Z is open in both decomposition groups. Its image \(H=\mathrm{pr}(Z)\) is open in \(G_k\), and the inverse image of H inside either decomposition group equals Z, because projection is injective there. Pass to the finite extension corresponding to H. The underlying geometric points then give rational points with equal section images.

These rational points are distinct. Indeed, if the geometric images were equal, some \(\delta\in\Delta\) would send \(\widetilde x\) to \(\widetilde y\). Commensurability would make \(\delta\) centralize a common open subgroup of their decomposition groups: both \(\tau\) and \(\delta^{-1}\tau\delta\) lie in the first decomposition group and have the same projection, hence are equal. Equation (4.1) gives \(\delta=1\), contradicting distinctness of the lifted points.

Conversely, distinct rational points over a finite extension with geometrically conjugate section images admit lifts with equal decomposition groups in the restricted arithmetic group. Their decomposition groups in \(\Pi\) are then commensurable, producing an exceptional pair.

Thus the all-finite-extensions quantifier is mathematically substantive: it asks for complete emptiness of the exceptional locus, not merely finiteness.

The opened published result is that \(E_C\) is finite in the prime-to-p case (Saïdi & Tamagawa, 2009, Proposition 1.8(vi) and Corollary 1.11, pp. 144–148). The strongest conclusion established here from it is injectivity away from the exceptional locus.

## 6. Finite étale neighborhood and cover arguments

Suppose, for contradiction, that distinct \(x,y\in C(k)\) have one common section image \(D=s(G_k)\), after choosing compatible lifts. For every sufficiently small characteristic open subgroup \(N\subset\Delta\), the subgroup
\[
 H_N=N D\subset\Pi
\]
defines a geometrically connected finite étale admissible cover \(C_N\to C\). The chosen lifts of x and y determine rational points \(x_N,y_N\in C_N(k)\) whose sections still coincide. In particular,
\[
 [x_N-y_N]\in J_{C_N}(k)[p^\infty]                    \tag{6.1}
\]
for every such neighborhood.

A completed proof by this route must show that (6.1) cannot persist throughout all compatible neighborhoods. Knowing it for the base Jacobian is insufficient, and merely taking the genus or degree of the cover large does not establish its failure.

There is an exact obstruction to a frequently tempting shortcut. For an admissible finite étale cover \(f:Y\to C\),
\[
 E_Y=f^{-1}(E_C).                                      \tag{6.2}
\]
This is Saïdi and Tamagawa (2018, Proposition 2.11(i); opened arXiv v1, p. 15). Independently, its mechanism is transparent: Y and C have the same universal covering in this category, and replacing a group by an open subgroup preserves commensurability of its point stabilizers.

Accordingly, if an exceptional point exists, it remains exceptional in every admissible finite étale cover. Equation (6.2) does not prove existence, but it blocks any argument claiming that an arbitrary high cover automatically avoids the exceptional locus. Finiteness at each level is compatible with growth of its inverse image.

There is also a useful exact cover-separation formulation. Distinct point-section classes can be separated in a finite geometric quotient by compactness of \(\Delta\): if every finite quotient admitted a geometric conjugator, the corresponding closed sets of possible conjugators would have the finite-intersection property, yielding a conjugator in \(\Delta\). Equivalently, when the section classes differ, some admissible étale neighborhood of the first section admits no rational lift of the second point. Proving existence of such a neighborhood for every distinct pair is another formulation of the original geometric issue, not an automatic consequence of residual finiteness.

### Why a norm or gonality argument was not completed

A relation \(p^n(x_N-y_N)\sim0\) supplies a function of degree \(p^n\) with one zero and one pole. As the cover degree grows, so may n. No uniform bound on n was obtained. The norm to the base sends the point difference back to \([x-y]\), but does not bound the order of a lift: the kernels of norm maps can contain new p-primary torsion.

Similarly, an estimate on the genus or gonality of \(C_N\) does not contradict an unbounded degree \(p^n\). This is the precise missing step in this cover/Jacobian attack.

## 7. Configuration-space and cuspidalization attack

Let
\[
 U=(C\times C)\setminus\operatorname{diag}(C),
 \qquad f:U\to C
\]
be the first projection. Its geometric fiber at x is \(C_{\bar k}\setminus\{x\}\). The proposed argument requires the full prime-to-p sequence
\[
 1\longrightarrow\Delta_{C_{\bar k}\setminus\{x\}}
 \longrightarrow\Delta_U\longrightarrow\Delta_C
 \longrightarrow1.                                    \tag{7.1}
\]
The initial 1 is the crucial unproved input in this reconstruction.

If (7.1) were available with the corresponding arithmetic fiber identifications, equality \(D_x=D_y\) would identify the two pullbacks of \(\Pi_U\to\Pi_C\), and therefore give an isomorphism
\[
 \Pi_{C\setminus\{x\}}\simeq\Pi_{C\setminus\{y\}}
\]
compatible with their maps to \(\Pi_C\). The prime-to-p anabelian isomorphism theorem would produce an isomorphism of punctured curves over C. Such an isomorphism forces the omitted points to agree.

This approach was considered independently before the relevant final remark in the source was opened. The opened source then supplied exact corroboration: Saïdi and Tamagawa (2009), **Remark 3.14, pp. 177–178**, explicitly leave emptiness of \(E_C\) and this left-exactness step unresolved. In arXiv:0801.1452v2 the same discussion is **Remark 3.13, pp. 33–34**. The numbering must not be mixed.

Later cuspidalization work was checked for the missing input. Wakabayashi's construction is formulated for a single geometrically pro-\(\ell\) quotient, \(\ell\ne p\), and its Remark 3.10.1 expressly allows nonunique points corresponding to a decomposition-group class (Wakabayashi, 2016; opened arXiv v1, Theorem A and Remark 3.10.1, pp. 2–3 and 35). It does not supply (7.1) for the full class of all finite groups of order prime to p.

There is no valid replacement of the full geometric prime-to-p group by the product of its pro-\(\ell\) quotients. The former has finite nonnilpotent quotients involving several primes; the latter only records pronilpotent information. Separate constructions for each \(\ell\) therefore do not automatically assemble into the required full prime-to-p construction.

## 8. Additional nonabelian attacks and their stopping points

### 8.1. Wild automorphisms and Schur–Zassenhaus

For the characteristic-two example, the Artin–Schreier involution fixes all three ramification points. One might try to use conjugacy of order-two complements in extensions by odd-order groups to identify their entire arithmetic decomposition groups.

This is insufficient. After conjugating the order-two complements to agree, Frobenius lifts need only differ by an element of the centralizer of that involution. Coprime complement conjugacy does not make this centralizer trivial.

A concrete finite-group diagnostic is the Heisenberg group over an odd field:
\[
 (a,b,c)(a',b',c')=(a+a',b+b',c+c'+ab').
\]
The automorphism
\[
 \iota(a,b,c)=(-a,-b,c)
\]
has order two and acts without fixed vectors on the two-dimensional abelianization. Nevertheless it fixes the nontrivial center \(\{(0,0,c)\}\). Thus even abelian fixed-point freeness of a wild-order automorphism does not establish the needed nonabelian centralizer assertion. No arithmetic equality of full point sections was obtained from the Artin–Schreier example.

### 8.2. Frobenius weights, point counts, and Chebotarev

Frobenius rigidity establishes (4.1), and point counts can characterize the collection of point decomposition groups. Neither argument, as implemented here, proves that one such group can label only one geometric point.

In a neighborhood tower of a hypothetical common section, the number of rational lifts of the common class could stabilize at a finite integer greater than one. The growing genus in the Weil estimate does not by itself contradict this. Chebotarev density controls frequencies of conjugacy classes in finite quotients; it does not assert injectivity of the assignment of individual closed points to Frobenius classes.

### 8.3. Curve reconstruction alone

The anabelian isomorphism theorem is a theorem about isomorphisms of hyperbolic curves. The maps \(x,y:\operatorname{Spec}k\to C\) are not in that source category. Accordingly, full faithfulness on curve isomorphisms is not a proof of faithfulness on rational-point maps. The configuration-space argument explains precisely what additional input would connect these two issues.

## 9. Precise residual obstruction and usable conclusion

The remaining geometric possibility is a distinct pair of geometric points, defined over some finite constant extension, possessing a Frobenius-invariant prime-to-p étale path. Such a path would make their full section classes equal. It would also force every compatible pair of lifts in every admissible neighborhood to have nonzero p-primary Abel–Jacobi difference.

The opened results restrict all such pairs to a finite exceptional locus. They do not exclude the locus. The attempts above produce neither a universal separator nor a pair with a proved invariant nonabelian path.

The following are therefore justified deliverables of this reconstruction:

1. The abelian implication (2.1) and its exact p-primary kernel.
2. Injectivity under the stated no-p-primary-difference condition, over each finite extension satisfying it.
3. The explicit genus-two abelian obstruction (3.1).
4. Restriction injectivity for section classes and the precise conjugacy comparison.
5. Equivalence (5.1) between the all-finite-extensions claim and emptiness of the commensurability exceptional locus.
6. A precise conditional proof through (7.1), with its missing hypothesis identified.
7. A verified distinction between the full prime-to-p group, a single pro-\(\ell\) group, and the full/tame fundamental group.

**Publication-facing disposition:** do not mark the full assertion proved on the basis of this worker. Do not replace “almost injective” by “injective,” and do not cite the characteristic-two example as a full nonabelian counterexample. A further theorem establishing complete separation, or a genuinely new argument excluding the residual pairs, is required.

## 10. Opened primary references and version discipline

Saïdi, M., & Tamagawa, A. (2009). A prime-to-p version of Grothendieck's anabelian conjecture for hyperbolic curves over finite fields of characteristic p > 0. *Publications of the Research Institute for Mathematical Sciences, 45*(1), 135–186. https://doi.org/10.2977/PRIMS/1234361157

The published EMS PDF was opened and downloaded. Also opened: arXiv:0801.1452v2, dated 14 January 2008. For the decisive unresolved-case discussion use published Remark 3.14, not arXiv Remark 3.13 without a version label.

Saïdi, M., & Tamagawa, A. (2018). A refined version of Grothendieck's anabelian conjecture for hyperbolic curves over finite fields. *Journal of Algebraic Geometry, 27*(3), 383–448. https://doi.org/10.1090/jag/708

Opened mathematical text: arXiv:1708.08773v1, dated 28 August 2017, 55 pages. The published bibliographic record was independently identified; direct access to the target publisher landing page was blocked. Proposition locators in this report refer explicitly to the opened arXiv version where appropriate.

Wakabayashi, Y. (2016). On the cuspidalization problem for hyperbolic curves over finite fields. *Kyoto Journal of Mathematics, 56*(1), 125–164. https://arxiv.org/abs/1507.00622

Opened mathematical text: arXiv:1507.00622v1, dated 2 July 2015, 44 pages. The cited Theorem A and Remark 3.10.1 refer to that version. Its PDF text extraction emitted syntax warnings from PDF objects; the mathematical passages cited were readable and were checked in the extracted text.

A 31-page institutional manuscript by Shota Tsujimura, dated 30 March 2024, was also screened for a later solution. Its introduction and matching passages concern isomorphism theorems, not a solution of the present point-separation obstruction. It is not a mathematical dependency of this report, and its publication status was not verified.

## 11. Reproducibility and frozen scope

The source-metadata file records source URLs, versions, exact locators, byte sizes, SHA-256 digests, and web identifiers. Downloaded sources remain solely in the worker's designated scratch-source directory and are not deliverable attachments.

The events file records the incidental exposure, version-number correction, arithmetic checks, and final unresolved disposition. The manifest lists and hashes only this worker's deliverables. It includes a digest of the pre-exposure reasoning record.

No later access to an existing proof or another agent's reconstruction occurred before freezing this report.

