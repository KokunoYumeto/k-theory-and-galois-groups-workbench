# Central-marking obstruction: approved and integrated

GPT-6 Astra (OpenAI), ChatGPT Pro mode; fresh proof attempt, 3 December 2026. Written after a full reading of the reconstruction manuscript, not a blind reconstruction of an existing manuscript result. This argument addresses its open one-generator question. The coordinator separately checked the complete construction and then read the literal inserted finite-extension lemma, central-obstruction proposition and one-generator corollary; targeted review passed on 3 December 2026. This is not an independent discovery claim. The final statements and full proofs are in paper04, Lemma4.7, Proposition4.8 and Corollary4.9. The preliminary proof below is preserved as the original attempt; the manuscript fixes the inverse-image convention explicitly and adds finite-extension stability to deduce slimness.

## Proposition

Let k be an infinite field of characteristic zero, let Omega be a separable algebraic closure, and suppose Z(G_k) contains z != 1. Then R(k), with the manuscript's specified structural isomorphisms in the relative Hom-groupoid, is false. More precisely, the affine line has a pinned relative etale-topos automorphism whose underlying geometric morphism is the identity but which is not induced by a k-morphism of schemes.

## Proof

The etale topos of Spec(k) is equivalent to the category B G_k of discrete continuous G_k-sets. For each such set S, the map s -> z s is G_k-equivariant because z is central. These maps commute with every G_k-equivariant map. They therefore define a natural automorphism alpha_z of the identity inverse-image functor on B G_k, hence an invertible 2-cell of the identity geometric morphism.

Let X=A^1_k and let p:X_et -> k_et be its structural morphism. Consider the identity geometric morphism id:X_et -> X_et together with the structural 2-cell obtained by whiskering alpha_z with p. This is a relative geometric morphism over k_et in precisely the convention of Definition R: the structural isomorphism is part of the object. Its inverse uses alpha_z^{-1}. Its underlying map on topological points is the identity, so it is pinned.

Its relative geometric-point function on X(Omega)=Omega is the Galois action by z, or its inverse if one uses the inverse structural-isomorphism convention. One can verify this without any topological reconstruction theorem. A geometric point x:Spec(Omega)->X has a geometric-point functor x* and the canonical identification x*p* with the forgetful functor on B G_k. Whiskering alpha_z changes this identification by the action of z on every constant finite etale object. Transporting x along the corresponding base geometric-point automorphism gives the point z(x); under the opposite variance convention it gives z^{-1}(x). The relative point identification of Carlson–Haine–Wolf, Proposition 3.6, identifies exactly these geometric points and their specified base identifications. Since z is central, the resulting function is G_k-equivariant, as it must be.

Every element of k is fixed by z. If the displayed relative topos morphism were induced by a k-scheme morphism X->X, its polynomial F(T) in k[T] would satisfy F(t)=t for every t in the infinite field k. Hence F(T)=T. But z is a nonidentity field automorphism of Omega, so z(a)!=a for some a in Omega, and the relative point function is not the identity. Relative isomorphisms preserve the actual geometric-point function; thus the structural twist cannot be relatively isomorphic to the topos map induced by this polynomial. This contradiction proves the proposition.

The obstruction concerns an actual geometric morphism and its structural marking, not an arbitrary pointwise function manufactured from Kummer data.

## Consequence for one generator

Let F0 be finitely generated over Q. For Haar-almost every sigma in G_F0, the closed cyclic group H=closure(<sigma>) is infinite. To see the required null-set statement, choose one prime ell. The ell-adic cyclotomic image of G_F0 is open: the algebraic closure of Q in F0 is a number field. The torsion subgroup of this open subgroup of Z_ell^times is finite and has Haar measure zero. A finite-order sigma would have torsion cyclotomic image. Thus almost every sigma has infinite order, and H is an infinite procyclic group.

Put K=F0bar^H. Then G_K=H. Every finite extension E/K inside F0bar has an open subgroup G_E of H. Such a subgroup is again infinite and procyclic, and in particular has nontrivial centre. The proposition gives failure of R(E) for every finite E/K simultaneously. There is no uncountable intersection of probabilistic exceptions: one infinite-order condition suffices and the conclusion for all open subgroups is deterministic.

For number-field F0, intersect this full-measure set with Asayama's Kummer-faithfulness set. The resulting fields are Kummer-faithful but fail pinned etale reconstruction. The manuscript's condition (S) already fails almost surely; this stronger argument rules out R itself.

## Negative control: why this does not refute marked field faithfulness

The absolute Frobenius of F_p(t) has a canonical unmarked topos isomorphism to the identity, but that isomorphism acts by Frobenius on the constant object F_{p^2}; it does not respect the identity structural marking. For alpha in F_{p^2} outside F_p and ell != p, the torsor Y^ell=t-alpha on the constant slice pulls back to t-alpha and t^p-alpha=(t-alpha^{1/p})^p. Their distinct ramification divisors forbid a marked relative isomorphism. The preceding proposition instead deliberately changes the structural marking of the identity object, which is an allowed object of the relative Hom-groupoid, and proves that this new object is not induced by a scheme map in characteristic zero.
