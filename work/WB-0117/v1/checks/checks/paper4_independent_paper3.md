# Statement-only independent check of the full Paper3 K1 presentation

Date:24 November2026. Checker:GPT-6 Astra Pro, effort setting not exposed, instance `/root/circuits`. The statement and listed standard reductions were received from `/root/operator_k` before this check. No Paper3 manuscript, proof, or check file was opened. This is a same-model statement-only reconstruction with explicitly supplied auxiliary background; it is not an independent derivation of that background.

## Statement received

Let P be a nonempty finite set of primes, Γ={±∏q^{n_q}}, and let W be the subset of (∏_{q∈P}Q_q)×R with at most one zero coordinate. Put N=C_0(W)⋊Γ. Write K=∏Z_q^×, Y_p=∏_{q≠p}Z_q^×, choose a clopen transversal T of c↦−c on K, and put A=C(T,Z), L=C(K,Z), M_p=C(Y_p,Z). Let σ_p g(b)=g(p^{-1}b), d_p=1−σ_p, j_p g=g∘pr_p, and ρl(c)=l(c)−l(−c), so a_p=ρj_p. The proposed presentation is

B:⊕_pM_p→A⊕⊕_pM_p,
B(g_p)=(Σ_p a_p g_p,(d_p g_p)_p),

with K_0(N)≅kerB and K_1(N)≅cokerB.

The supplied background includes free proper actions on each one-boundary open edge, their generic quotient K×R, the finite boundary mapping torus, and the relevant stratum connecting maps. The key issue is whether the full middle-group extension, rather than only its kernel and quotient, is determined by B.

## Reconstruction of the finite-edge group

Let U_p be the invariant open set on which the real coordinate and every q-adic coordinate for q≠p are nonzero. Normalize the q≠p valuations and the real sign. The remaining p-power action acts on Q_p×Y_p together with translation in the real logarithm. Its quotient is a mapping torus of the homeomorphism (x,b)↦(p x,p b). The supplied properness reduction identifies its crossed product up to Morita equivalence with the functions vanishing at infinity on this quotient.

Put F_p=C_c(Q_p×Y_p,Z). Since Q_p×Y_p is zero-dimensional, its C_0 algebra has K_0=F_p and K_1=0. Evaluation at one end of the mapping-torus interval gives the usual extension by the suspension; its six-term sequence therefore yields K_0(U_p⋊Γ)=ker(1−α_p) and K_1(U_p⋊Γ)=coker(1−α_p), where α_p f(x,b)=f(p^{-1}x,p^{-1}b). No extension ambiguity remains in this two-term model.

The kernel is zero. An invariant compactly supported function vanishes at every x≠0, because negative powers of p eventually leave its compact support, uniformly in b. Continuity then forces it to vanish at x=0 as well.

For the cokernel, split F_p by evaluation at x=0. Lift g∈M_p to 1_{Z_p}(x)g(b). The kernel of evaluation at0 is the direct sum of the integer-valued locally constant functions on the annuli p^k Z_p^××Y_p, k∈Z. Each annulus group is L. Thus, as groups,

F_p≅M_p⊕⊕_{k∈Z}L_k.

This decomposition is exact: a compactly supported locally constant function is constant in the x-coordinate on a sufficiently small ball around0, uniformly in b; subtracting the chosen lift leaves only finitely many annuli.

The annulus relations in coker(1−α_p) identify all L_k with one copy of L, using the automorphism induced by b↦p^{-1}b. On the chosen ball lift,

α_p(1_{Z_p}g)=1_{pZ_p}σ_p g
=1_{Z_p}σ_p g−1_{Z_p^×}σ_p g.

Consequently, after eliminating annuli, the remaining relation has coordinates (j_pσ_p g,d_p g) in L⊕M_p. The automorphism (l,m)↦(l+j_p m,m) changes this to (j_p g,d_p g). It fixes the embedded copy L⊕0. Therefore the finite-edge group, with its generic inclusion, is

Q_p=(L⊕M_p)/{(j_p g,d_p g):g∈M_p},

and the generic inclusion sends l to the class of (l,0). This explicit calculation determines the extension class missing from a boundary-only six-term argument.

## The real edge and gluing

Let U_∞ be the open set where all finite coordinates are nonzero. Normalizing their valuations leaves (K×R)/{(c,r)∼(−c,−r)}, homeomorphic to T×R using the chosen transversal. Hence its crossed product has K_0=0 and K_1=A. The generic inclusion L→A is ρ, with the two half-lines contributing opposite orientations. This also agrees with the supplied real-boundary connecting map: kerρ consists exactly of the sign-even pullbacks.

The open sets U_∞ and U_p cover W. Any two distinct ones intersect in the generic open set J, whose crossed product has K_0(J)=0 and K_1(J)=L. Mayer–Vietoris for this finite family of ideals reduces to the star-shaped complex

L^{⊕P} → A⊕⊕_pQ_p,
(l_p) ↦ (Σ_pρ(l_p),(-[l_p,0])_p).

Its kernel is K_0(N), and its cokernel is K_1(N). This follows either by iterating the two-ideal Mayer–Vietoris exact sequence, or by the Čech sequence with all nonempty intersections equal to J; the contractible simplex removes the redundant higher terms. One must use Mayer–Vietoris in K-theory, not incorrectly assert that the sum map from a direct sum of intersecting ideals is a *-homomorphism.

Now eliminate the L coordinate inside each Q_p using these generic relations. The resulting generators are precisely A⊕⊕M_p, and each relation (j_p g,d_p g) becomes (ρj_p g,d_p g)=(a_p g,d_p g). This proves K_1(N)≅cokerB as a full group presentation, not merely an exact sequence with those endpoint groups.

For the kernel, [l_p,0]=0 in Q_p holds exactly when l_p=j_p g_p and d_p g_p=0 for some g_p. The function pullback j_p is injective, so this g_p is unique. The remaining relation is Σ_pρj_p g_p=0. Thus the kernel is exactly kerB, proving the K_0 presentation as well.

## Checks and limitations

- Sign choices in the Mayer–Vietoris map or in the suspension generator change generators by their negatives. They do not change the isomorphism class. The displayed choice gives the stated a_p and1−σ_p.
- The row operation above is necessary: using the ball lift gives j_pσ_p before that operation. Ignoring this discrepancy without an explicit change of generators would leave an unjustified identification.
- For P={p}, Y_p is a point, d_p=0 and a_p=0, so the presentation predicts K_0(N)=Z and K_1(N)=C(T,Z)⊕Z. This is consistent with the real and circle-boundary six-term sequence.
- Cokernels of1−σ_p need not be free; the proof does not split their extension by assuming freeness. It constructs the extension through the annulus presentation.
- The argument depends on the supplied properness/Morita reductions and on standard mapping-torus and ideal Mayer–Vietoris exact sequences. Those prerequisites were not independently reproved here. The new middle-group presentation is independently reconstructed from the statement.

Outcome:the proposed full K_0/K_1 presentation is supported by this independent construction, subject to the stated standard reductions and chosen orientation conventions.
# Additional statement-only check: coherent Busby sums

This addition was written on 24 November 2026 after operator_k supplied only the abstract statement below. I have not opened Paper3 main.tex or its proof/check files. It is separate from the preceding annulus/Mayer–Vietoris derivation. The supplied local extension maps and their coherence are treated as hypotheses, not reproved.

## Supplied statement and necessary conventions

Let J be stable and σ-unital. For finite place sets P, assume essential extensions 0→I_P→N_P→D_P→0 with I_P=C(K_P)⊗J, nonempty compact K_P, and coherent injective maps Ψ_{P,P'} acting on ideals by pullback. For each local place v, let 0→J→E_v→B_v→0 have an injective extension map η_{v,P}:E_v→N_P whose ideal map is j_P(b)=1⊗b, and assume these maps are coherent. An auxiliary stabilization factor H_0 is preserved by every map. Choose a fixed countable family of orthogonal isometries S_v on H_0 and use the corresponding multipliers s_v in J and I_P. Only finitely many are summed for each P. These are the intended geometric conventions; an arbitrary infinite unqualified sum would require additional convergence hypotheses.

The claim is that the extension whose Busby map is τ_P^bal=Σ_v π_J(s_v)τ_vπ_J(s_v)^* embeds into N_P with ideal map j_P and quotient map α_P((a_v))=Σ_v s_v β_{v,P}(a_v)s_v^*. The embeddings should be coherent, with source maps the identity on J and zero insertion on the direct-sum quotient. The K-theory connecting map should be the sum of the local rows.

## Independent derivation

1. **Multiplier and corona maps.** The ideal map j_P is nondegenerate, because an approximate identity of J maps to an approximate identity of C(K_P)⊗J. It extends to an injective multiplier map M(j_P):M(J)→M(I_P). Its corona map Q(j_P) is also injective: if the constant multiplier 1⊗m belongs to C(K_P)⊗J, evaluating at any point of K_P gives m∈J. This is the important extra property that is not true for every nondegenerate ideal embedding.

2. **Essentiality of each local extension follows here.** If e∈E_v annihilates J on both sides, η_{v,P}(e) annihilates j_P(J), hence I_P by its approximate identity. Essentiality of I_P in N_P implies η_{v,P}(e)=0, and injectivity of η_{v,P} gives e=0. Thus E_v embeds faithfully in M(J), and τ_v is injective. Naturality of the local extension map gives Q(j_P)τ_v=τ_{N_P}β_{v,P}. It follows that β_{v,P} is injective as well.

3. **The finite orthogonal sum is a Busby homomorphism.** Orthogonality s_v^*s_w=0 for v≠w removes cross products, so τ_P^bal is a *-homomorphism on ⊕_v B_v. Multiplying a zero sum by π(s_v)^* and π(s_v) isolates τ_v(a_v); hence it is injective. Its pullback E_P^bal is therefore an essential extension of J. The same orthogonality proves α_P is a *-homomorphism; here the multipliers act on the quotient because the extra stabilization factor is fixed. Compatibility of multiplier extensions gives

   τ_{N_P} α_P = Q(j_P) τ_P^bal.

4. **Construct the middle-algebra map, not merely its K-theory class.** Identify N_P with the Busby pullback {(m,d)∈M(I_P)⊕D_P: π(m)=τ_{N_P}(d)} and identify E_P^bal with {(b,a)∈M(J)⊕⊕B_v: π(b)=τ_P^bal(a)}. The required map is

   (b,a) ↦ (M(j_P)b, α_P(a)).

   The compatibility in step3 proves that it lands in N_P. It is a *-homomorphism. If its image is zero, injectivity of M(j_P) gives b=0; then τ_P^bal(a)=0, so a=0. Its restriction to the ideal is j_P. This also shows that it is not necessary to assume a split extension or to choose compatible local lifts.

   An equivalent explicit construction chooses local lifts e_v of a_v and writes b−Σ_v s_v m(e_v)s_v^*∈J. Send this remainder by j_P and add Σ_v s_v η_{v,P}(e_v)s_v^*. Changing a lift changes the two terms by opposite ideal elements, so the expression is independent of the choices.

5. **Coherence.** For P⊂P', the same fixed isometries make τ_{P'}^bal(a,0)=τ_P^bal(a). Thus (b,a)↦(b,a,0) is an actual injective map of pullbacks, equal to the identity on J. The target maps preserve the multiplier action and the local η maps by hypothesis. Therefore the two compositions have the same ideal-multiplier coordinate and the same quotient coordinate, and hence agree in the essential target pullback. This proves coherence at the C*-algebra level.

6. **Connecting maps.** Restrict the balanced extension to each summand B_v. Its Busby map is the corner s_vτ_v(−)s_v^*. The corresponding ideal corner b↦s_vbs_v^* induces the identity on K_*(J), via the standard stable corner identification. Naturality of the six-term exact sequence identifies that summand's boundary map with the local boundary row. Since K_*(⊕_vB_v)=⊕_vK_*(B_v) for the finite sum, the full boundary is exactly the sum of those rows, with the same globally chosen connecting-map sign convention.

## Conclusion and limits

The abstract construction is valid under the stated finite-sum and preserved-stabilization conventions. The proof establishes injective middle-algebra maps and coherent identity-on-J source inclusions, not just equality of extension classes. The assumptions concerning actual geometric local maps, essential targets, and coherent stabilization remain prerequisites supplied in the statement. If one dropped the constant ideal form or nonempty compact K_P, injectivity of the corona map would require a separate hypothesis. No such defect occurs for the supplied form C(K_P)⊗J.
