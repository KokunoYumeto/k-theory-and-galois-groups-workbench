# A unitary presentation of the full K1 group

Date: 2026-11-24. Model: GPT-6 Astra Pro; effort not exposed. This is a new derivation after the original boundary-map proofs had been read. It is not described as a blind check of those earlier proofs. The statement was sent to the separate root worker before the following proof was written.

Let P be nonempty, L=C(K_P,Z), M_p=C(Y_p,Z), sigma_p f(b)=f(p^{-1}b), d_p=1-sigma_p, and j_p:M_p→L the pullback dropping p. Let E⊂L be the sign-even functions. The proposed full group presentation is

K1(N_P) = (L ⊕ ⊕_p M_p) / < (E,0), (j_p g, d_p g) : p∈P, g∈M_p >.

After odd difference L/E≅C(T_P,Z), this is coker B, where
B(g_p)=(sum_p a_p g_p,(d_p g_p)_p), a_p g(c)=g(pr_p(c))-g(pr_p(-c)).
Its kernel is K0(N_P) by the already proved boundary formula.

## Explicit lift and relation

Fix p and ell=log p. The finite-edge quotient X_p has generic K_P×R and boundary B_p=(Y_p×R)/((b,t)~(p b,t+ell)). Let f∈M_p. On 0≤s≤ell define

u_f([b,s])=exp(2 pi i (s/ell) f(b)).

Both endpoint values are 1, so this defines a continuous unitary on B_p. Under the mapping-torus six-term sequence its K1 class is the class of f in M_p/d_pM_p.

On Y_p×R there is a continuous real lift phi_f with phi_f(b,0)=0 and exp(2 pi i phi_f(b,t))=u_f([b,t]). Explicitly, on [k ell,(k+1)ell] its slope in t is f(p^{-k}b)/ell, and its values at the endpoints are fixed by continuity and phi_f(b,0)=0. This is continuous in b because all functions involved at each bounded time interval are locally constant. It is additive in f.

Choose continuous chi(t)=1 for t≤0 and chi(t)=0 for t≥1. On the edge set

U_f(a,t)=exp(2 pi i chi(t) phi_f(pr_p(a),t)), and U_f|boundary=u_f.

For negative t this is precisely u_f([pr_p(a),t]), so it is continuous at the boundary by the proven edge convergence criterion. For positive large t it equals 1. Thus U_f−1∈C0(X_p), and f↦[U_f] is an additive map κ_p:M_p→K1(C0(X_p)). Transport it by the explicit edge Morita module and include the edge in N_P.

For g∈M_p define on the fundamental rectangle
G_g([b,s])=(1-s/ell)g(b)+(s/ell)g(p^{-1}b).
The endpoint equality G_g([b,ell])=g(p^{-1}b)=G_g([p^{-1}b,0]) makes this a continuous real function on B_p. Since u_{d_pg}=exp(-2 pi i G_g), uniqueness of the lifted logarithm gives
phi_{d_pg}(b,t)=g(b)-G_g([b,t]).

Therefore U_{d_pg} is the product of the generic loop exp(2 pi i chi(t)j_pg(a)) and the unitary exp(-2 pi i chi(t)G_g([pr_p(a),t])). The latter is null-homotopic in the unitization of C0(X_p): multiply its real exponent by lambda∈[0,1], with the corresponding boundary expression exp(-2 pi i lambda G_g). The former has winding −j_pg along increasing t. Hence

κ_p(d_pg) = − [j_pg] in K1(N_P).

## Presentation proof

Map L⊕⊕M_p into K1(N_P) by the generic inclusion on L and the κ_p on the other factors. It is surjective because its image surjects onto every finite-boundary K1 group, and the kernel of the boundary restriction is the generic image by six-term exactness. The displayed relations vanish: E is the real-boundary image; (j_pg,d_pg) vanishes by the unitary relation.

Conversely if (l,(f_p)) maps to zero, then every f_p=d_pg_p because its boundary class is zero. Subtract the defining relations (j_pg_p,d_pg_p), leaving (l−sum j_pg_p,0). This lies in the generic kernel im(delta), which is E+sum j_p ker d_p. The E part is already a defining relation, and for g∈ker d_p the relation (j_pg,d_pg) is (j_pg,0). Thus no further relation exists. This proves the presentation.

## Finite approximation

Choose increasing finite congruence quotients K_m through which sign acts freely; put Y_{p,m}=projection dropping p and T_m a compatible sign transversal. Every M_p and C(T_P,Z) is the union of the respective pullback function groups. B restricts to a finite integer matrix

B_m: ⊕ Z^{Y_{p,m}} → Z^{T_m} ⊕ ⊕ Z^{Y_{p,m}},
       g ↦ (sum a_{p,m}g, ((1-sigma_{p,m})g)_p).

The connecting maps are ordinary pullback of integer functions, which commute with B_m. Exactness of filtered colimits then gives K0=colim ker B_m and K1=colim coker B_m. This describes the full abelian extension by an explicit direct system, not an unspecified Ext class. An elementary direct-sum classification of the cokernel for arbitrary P is still a further problem.
