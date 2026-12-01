# Independent re-proof: global tangent vectors are not intrinsic to the marked arithmetic diagram

Date: 30 November 2026. Checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by this runtime. Worker: tripod_audit. Type: independent re-proof by the same model. Input was the theorem statement only, sent by charp_audit. No source proof or K17 lines 13891–14072 were opened before this argument was produced.

## Statement checked

Let S=G_m over Q, C=P^1 minus {0,1,infinity}, U=S×C, and mark the relative cusp zero of C and a constant normal basis b_0. The diagram consisting of cusp inertia I, its actual normalizer N in Pi=pi_1(U), the map Pi→G=pi_1(S)→G_Q, the constant tangential splitting, and the rational base section t=1 admits a continuous automorphism which fixes I and G_Q pointwise but carries the I-conjugacy class defined by the global normal vector t b_0 to a class not defined by any global nowhere-zero normal vector. The automorphism is allowed to act nontrivially on G.

## Re-proof

Use the rational point 1 of S and the rational tangential base point b_0 at zero of C. The characteristic-zero product comparison for geometric fundamental groups, compatible with these base points and their arithmetic actions, gives

Pi = (B × F) ⋊ G_Q,

where B=widehat Z(1) is the geometric fundamental group of S and F is the geometric fundamental group of C. The action on B is cyclotomic. The geometric cusp inertia I is the marked procyclic subgroup of F. The projection to G=B⋊G_Q forgets F. The constant tangent splitting has zero I-coordinate and the base section t=1 has zero B-coordinate.

Choose lambda in widehat Z^× whose 2-adic component is 3 and whose l-adic component is 1 for every odd l. Define

Phi(b,f,g)=(lambda b,f,g).

Scalar multiplication on B commutes with the cyclotomic G_Q-action, so Phi is a continuous group automorphism. It is the identity on I and on the chosen copy of G_Q. Because it fixes I pointwise, it preserves its actual normalizer N: for every x, the condition xIx^{-1}=I is equivalent to Phi(x)I Phi(x)^{-1}=I. This establishes preservation of the genuine normalizer without replacing it by an assumed decomposition subgroup. It induces (b,g)↦(lambda b,g) on G. The constant tangent splitting and the rational base section are preserved as marked maps.

The normal line along S×{0} is trivialized by b_0. Its nowhere-zero global sections are exactly c t^n b_0 for c∈Q^× and n∈Z, since the units of Q[t,t^{-1}] are Q^×t^Z. Kummer functoriality says that the corresponding cusp splitting has I-valued cocycle kappa(c)+n b. In particular the splitting for t b_0 has I-coordinate b over the geometric base coordinate b.

Its image under Phi is the graph I=lambda^{-1}b' over b'=lambda b. Equivalently the transformed splitting is Phi∘s_t∘Phi_G^{-1}. If it were I-conjugate to a splitting from c t^n b_0, restricting to the geometric base B would give n=lambda^{-1}. Indeed conjugation by u∈I changes a cocycle by a coboundary g↦u-g u, and the action of the geometric base B on I is trivial, so this coboundary vanishes on B. Thus the geometric slope is an I-conjugacy invariant.

But no integer n equals lambda^{-1} in widehat Z. Its image in Z_3 would force n=1 (the embedding Z→Z_3 is injective), whereas its image in Z_2 would force n=1/3. These are incompatible. Therefore the transformed I-conjugacy class is not geometric in the required global-normal-vector sense.

## Scope and dependencies

The automorphism does act on the geometric base B; a statement requiring the identity on all of G is not proved by this construction. It preserves the constant tangent splitting in the natural commutative-diagram sense, not every individual base group element. No claim about reconstruction from enhanced data fixing all algebraic base morphisms is made.

Dependencies to cite in a publication: characteristic-zero geometric product/Künneth comparison for etale pi_1 (can be obtained from Riemann existence and the product theorem for topological pi_1); Kummer interpretation of tangent sections; the elementary unit calculation for Q[t,t^{-1}]. These dependencies have not yet been opened afresh in this independent re-proof, so the check is a same-model re-proof relative to these named standard inputs, not a literature-verification event.

Outcome: theorem proved at exactly the stated scope. No use of the source proof.
