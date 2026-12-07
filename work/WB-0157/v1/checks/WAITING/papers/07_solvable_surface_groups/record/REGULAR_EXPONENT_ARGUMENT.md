# Proposed exponent strengthening: root argument

7 December 2026 UTC. GPT-6 Astra Pro; inherited effort setting not exposed. This is the author-side proof, not an independent check. The separate statement-only worker has received only the proposed statements and must freeze its attempt before seeing this file. The original paper's integer statements remain under audit; this extension is not certified until the separate checks succeed.

## Motivation and scope

The supplied closing question asks about profinite exponents. Reading the original translation argument (after Yamaguchi Lemma 1.4) shows that its integer condition is used to force arbitrary p-divisibility of projected orbit coefficients and to cancel the exponent in finite free Z_Sigma modules. Both properties hold for lambda in Z_Sigma with lambda_p nonzero for every p. Such an exponent will be called regular, meaning a non-zero-divisor of Z_Sigma. Infinite Sigma permits regular exponents which are not a nonzero integer times a unit; therefore this is more than renaming the original finite-Sigma statement.

## Translation lemma for a regular exponent

Let B be any abelian pro-Sigma group, R=Z_Sigma[[B times Z_Sigma]], and t the standard generator of the last factor. Decompose the compact coefficient ring as the product over p in Sigma of R_p=Z_p[[B times Z_Sigma]]. Assume (t^lambda−1)f=0. Fix p, a finite quotient B_0 and a cyclic coordinate quotient C_M, with M a positive Sigma-integer. At level C_L, L divisible by M, the coefficients of f_p are constant on the cosets of H_L=<lambda mod L>. Projection sends the sum of an H_L-orbit to |H_L|/|H_M| times the sum of its image H_M-orbit. For L=M p^k, the p-valuation of this ratio is

max(v_p(M)+k−v_p(lambda_p),0)−max(v_p(M)−v_p(lambda_p),0),

which tends to infinity since lambda_p is nonzero. Thus each coefficient at B_0 times C_M is divisible by every p-power and vanishes. Every p and every finite quotient was arbitrary, so f=0. No other primary component is inverted. Finite levels themselves have nonzero invariant vectors; their compatible projections force the vanishing.

For A=Z_Sigma^d, the ideal (t_1^lambda−1)R is compact and closed. At every finite quotient of A, quotienting the group ring by this element replaces its first cyclic factor by its quotient by the cyclic image of lambda. Compact exactness passes this to the inverse limit:

R/(t_1^lambda−1)R = Z_Sigma[[(Z_Sigma/lambda Z_Sigma) times Z_Sigma^(d−1)]].

The first factor may be infinite if Sigma is infinite, which is why B was allowed to be any abelian pro-Sigma group. Multiplication by t_2−1 on this quotient is injective by the preceding argument with exponent1.

## Closed surfaces

In the completed surface module, put h=A_1^lambda−1. If hv=fD, the a_1 coordinate modulo h gives (1−B_1)f=0. The quotient translation lemma gives f=hf_0. Injectivity of h then gives v=f_0D, so the fixed module is zero.

The finite class-two quotient gives lambda(v wedge a_1)=0 in the finite free integral wedge quotient W. Regularity makes multiplication by lambda injective, so the original second-handle argument forces v in Z_Sigma a_1. This proves the metabelian centralizer after removing the unique a_1-power.

At higher depth, use exactly the original integer-modulus abelian covers U_q. The geometric lift x^q remains a simple nonseparating curve; if u centralizes x^lambda modulo P^[m], it centralizes (x^q)^lambda modulo U_q^[m−1]. Simultaneous induction in all genera and regular lambda gives u_0 in X_(x^q) U_q^[m−1]. Compact intersection removes the cyclic factors and gives P^[m]. A normalizer of X_(x^lambda), which is isomorphic to Z_Sigma, acts by a unit alpha; abelianization gives lambda=lambda alpha, hence alpha=1. Slimness follows from integer powers of two independent handle generators as before.

## Regular powers of a free-basis element

This scope can be deduced without reproducing Yamaguchi's known integer theorem. A free pro-Sigma group L of rank d>=2 embeds as a retract into the closed genus-d group P via its basis y_i mapped to a_i, with the retraction b_i mapped to1 and a_i to y_i. Both maps descend to every derived quotient and their composite remains the identity. Thus L_m injects into P_m, and the closed-surface regular-power centralizer formula for a_1 restricts to C_(L_m)(y_1^lambda)=X_(y_1). The integer case and free-group slimness remain explicitly credited to Yamaguchi.

## Once-punctured boundary and normalizers

For m=2, the homology equation is lambda(e_(uU_q)−e_1)=0. It is not necessary to cancel lambda on the whole module. If uU_q is different from1, a lift of this relation to the boundary coefficient module has entries lambda and −lambda at two positions and zero at a third; for it to be diagonal, lambda must be zero. Therefore every nonzero lambda forces u in every U_q and hence F'. Conversely F_2' is abelian. This gives the full nonzero-exponent metabelian centralizer.

A normalizer of X_(c^lambda) sends c^lambda to c^(lambda alpha), where alpha is a unit on every supported primary component. Extend alpha by1 on the zero components to a unit of Z_Sigma. The same coefficient argument applied to lambda e_(uU_q)=lambda alpha e_1 forces u in all U_q. Then it lies in F_2' and centralizes c itself. The pre-existing argument gives N_(F_2)(X_c)=F_2' as well.

At depth m>=3, a centralizer with regular lambda maps into F_2', so its lift belongs to every U_q. There c is a free-basis element. Apply the just-proved regular free-basis formula at depth m−1 and intersect to obtain X_c F^[m]. For a normalizer of X_(c^lambda), its image in F_2 lies in F_2'; conjugation in U_q abelianization gives lambda e_1=lambda alpha e_1. Regularity and primitivity force alpha=1; the centralizer formula applies. N_(F_m)(X_c)=X_c is the lambda=1 case.

The at-least-two-puncture regular-power formula follows from its free basis, and the transporter proof replaces integer n by lambda with the same coefficient argument. No higher-depth answer for a nonregular nonzero boundary exponent is asserted.

## A sharp adverse case for closed metabelian groups

Suppose lambda_p=0 for some p in Sigma, including lambda=0. Work in the p coefficient component R_p=Z_p[[A]] of R=Z_Sigma[[A]], A=P_ab. Let H be the closed cyclic subgroup generated by A_1^lambda. It has no pro-p part. In each finite quotient Q of A, the image H_Q has order prime to p. The averages

 e_Q = |H_Q|^−1 sum_(h in H_Q) h

are compatible under quotient maps: every image element has the same number of preimages, and both subgroup orders are p-adic units. They define an element e_H of R_p with augmentation1, fixed by A_1^lambda. Place this element in the p coefficient component of R and put zero in the others.

Let w be the vector in R^(2g) whose second-handle coordinates are (1−B_2,A_2−1) and whose other coordinates are zero. Then d_1w=0. The class of e_H w in ker d_1/RD is fixed by A_1^lambda. It is nonzero: if e_H w=fD, the first-handle a_1 coordinate gives (1−B_1)f=0, so f=0 by translation with exponent1; then the second-handle a_2 coordinate would give e_H(1−B_2)=0, impossible because multiplication by B_2−1 is injective and e_H has augmentation1 in its p component. Thus the derived subgroup has a nonzero fixed element. It cannot belong to X_(a_1), whose intersection with the derived subgroup is trivial by abelianization. Hence C_(P_2)(a_1^lambda) is strictly larger than X_(a_1).

This proves that regularity is the exact condition for the closed metabelian cyclic formula, and is necessary for a theorem uniform in all derived depths. It does not claim failure at every higher depth, which would require a different lifting argument.
