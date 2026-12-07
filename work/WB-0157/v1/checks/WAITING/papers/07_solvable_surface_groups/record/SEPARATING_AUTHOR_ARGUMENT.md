# Separating curves: author proof before integration

GPT-6 Astra Pro; inherited effort setting not exposed by the runtime. Written 7 December 2026 after 00:25 UTC. This is a new root-authored argument, not yet integrated or certified by the separate statement-only worker. That worker was sent the statements alone before this record was written and has been instructed not to read it before freezing its report.

## Statements and conventions

Let Σ be any nonempty set of primes, let P be the pro-Σ completion of the closed oriented surface of genus g≥2, and let c be an oriented essential separating simple closed curve. After choosing a geometric handle basis and possibly reversing c, write c=∏_{i=1}^h[a_i,b_i], where 1≤h<g. Put P_m=P/P^[m] and X_c=closure〈c〉. Regular means λ_p≠0 for every p∈Σ.

Claim: X_c≅Z_Σ in every P_m, m≥2. At m=2, for every nonzero λ∈Z_Σ,

    C(c^λ)=N(X_{c^λ})=N(X_c)=P_2′, with X_c proper in P_2′.

At every m≥3 and regular λ, all three displayed groups are X_c. At every m≥2 and arbitrary λ, including zero, N(X_{c^λ})=C(c^λ); the one-sided transporter into X_c is also this group.

## 1. Full order and exponent rigidity

Use the class-two target constructed for the nonseparating abelian-coordinate lemma: V=Z_Σ^{2g}, W=Λ²V/Z_Σω, ω=Σ_i a_i∧b_i, and the bilinear multiplication on V×W whose commutator is the wedge pairing. It factors the closed surface relation and is metabelian. The image of c is the central vector Ω_h=Σ_{i≤h}a_i∧b_i. Choose one handle inside and one outside the cut. The difference of their wedge-coordinate functionals annihilates ω and takes Ω_h to 1. Hence Ω_h is primitive in W. Thus c has full Z_Σ order already in P_2 and therefore in every P_m.

If u c^λ u^{-1}=c^a, passage to this target gives λΩ_h=aΩ_h and hence a=λ. This proves the transporter-centralizer equality for every λ, and N(X_{c^λ})=C(c^λ) by the inclusions C⊂N⊂Trans. For λ=0 every group in this equality is the ambient group. There is no cancellation of a possibly zero component of λ here.

## 2. Metabelian centralizer for every nonzero exponent

Set A=P^ab, R=Z_Σ[[A]], and D=(1−B_1,A_1−1,…,1−B_g,A_g−1)^t. The checked surface-module computation gives P′/P″=ker(d_1)/RD. Put D_h equal to D in the first h handle pairs and zero elsewhere. Following the subrelator c in the abelian covering gives precisely its module class [D_h].

Let u∈P_2 centralize c^λ, and write a∈A for its abelianization. There is f∈R with

    (a−1)λD_h=fD.

An a-coordinate on a handle outside the cut gives 0=f(1−B_j). Translation by that coordinate is injective on R, so f=0. Choose p with λ_p≠0, and pass to R_p=Z_p[[A]], retaining the full mixed-prime deck group A. An inside coordinate gives

    (a−1)λ_p(1−B_i)=0.

Multiplication by λ_p is injective because R_p is an inverse limit of finite free Z_p-modules. Multiplication by B_i−1 is injective by the checked regular-translation argument. Thus a−1=0 in R_p. The map A→R_p^× is faithful: any distinct pair is separated in a finite quotient of A, where distinct group-ring basis vectors remain distinct over Z_p. Therefore a=1 in all of A, not merely in its p-primary quotient. Hence u∈P_2′. Conversely P_2′ is abelian and contains c, so it centralizes every power of c.

For strictness, suppose a_1 c a_1^{-1}=c^β. The module equation is (A_1−β)D_h=fD. An outside coordinate again gives f=0, and an inside coordinate gives A_1=β as an element of R. Augmentation forces β=1, contradicting the nontriviality of A_1 in A and the faithful group-ring inclusion. Thus a_1ca_1^{-1}∈P_2′ is not in X_c. The normalizer assertions now follow from exponent rigidity and the case λ=1.

## 3. A full abelian cover makes each lift nonseparating

For q≥2 with prime factors in Σ, let U_q=ker(P→A/qA). Its discrete covering surface is connected and closed. Since c has zero abelian deck image, every lift of c maps to c with degree one.

Cut the base surface along c into two connected surfaces with one boundary, of genera h and g−h. The deck group decomposes as A_q=A_{q,h}×A_{q,g−h}, with |A_{q,h}|=q^{2h} and |A_{q,g−h}|=q^{2(g−h)}. The image of the fundamental group of the first piece is exactly A_{q,h}, and that of the other is exactly A_{q,g−h}. Therefore the connected components of their preimages are indexed respectively by A_{q,g−h} and A_{q,h}. Boundary lifts are indexed by A_q, and the lift with deck label (s,t) joins the left component t to the right component s.

The dual graph of the cut covering surface is consequently the complete bipartite graph K_{q^{2h},q^{2(g−h)}}. Both vertex parts have at least two elements (indeed at least four). Every edge lies in a four-cycle, so deleting any one edge leaves the graph connected. The pieces themselves are connected. Cutting the covering surface along one chosen lift deletes exactly its edge while retaining all other gluings. The resulting surface is connected. Thus each lifted curve is simple and nonseparating.

The full abelian quotient matters: if a quotient kills the homology of one side, its graph can be a star, whose edges are bridges. That is an adverse control against an unjustified assertion for arbitrary abelian covers.

## 4. Descent at depth at least three

Let m≥3 and λ regular. If u∈P_m centralizes c^λ, its image in P_2 belongs to P_2′ by Section2. Any representative u in P therefore lies in P′, and in every U_q. Also P^[m]⊂U_q^[m−1], because P′⊂U_q. The relation [u,c^λ]∈P^[m] consequently makes the images commute in U_q/U_q^[m−1].

By Section3 the lifted c is nonseparating on the closed covering surface, and m−1≥2. Apply the already checked closed nonseparating centralizer theorem there to obtain

    u∈X_c U_q^[m−1]

for every q≥2 in Q_Σ. The closed cyclic factor X_c is independent of q. The directed compact-intersection lemma and ∩_q U_q=P′ give

    ∩_q X_c U_q^[m−1]=X_c (∩_q U_q^[m−1])=X_c P^[m].

Thus the centralizer is X_c in P_m. Section1 gives both normalizers, including N(X_c) by λ=1.

## 5. Checks and limits

No assertion is made for a contractible separating curve; essentiality gives positive genus on both sides. Genus two, a singleton prime set, primes2 and3, an infinite Σ, and λ with exactly one nonzero component at depth two are included. The proof does not divide by2, does not claim that a regular exponent is an integer times a unit, and does not infer a full mixed-prime abelianization from its p-primary projection. Higher-depth centralizer values for nonregular nonzero λ are not classified here. The normalizer-transporter identity nevertheless holds for all exponents because Ω_h is primitive.

## 6. Literature attribution discovered after this argument was written

At about00:29UTC the citation worker located the same abelian-cover reduction in Boggi and Zalesskii (2019), *A restricted Magnus property for profinite surface groups*, proof of Theorem1.5, arXiv1408.5419v2 PDF10. Root then read that proof, Definition1.1 and Proposition3.6 with Lemma3.5 in the downloaded primary PDF extraction. The downloaded PDF SHA256 is bf233af7d4396cca46fe7a3c2667b905e81c6a073c3291ed56ac61896a190b8a. Their Proposition3.6 gives cyclic power normalizers for algebraically simple curves in pro-S completions for extension-closed classes S, including full prosolvable completions. A class of groups of fixed bounded derived length is not extension-closed. Thus their theorem does not supply the finite-depth centralizer formula, but the covering idea is prior and must be credited. The independent worker was told only that a prior source for a covering idea had been found, without the source or mathematical detail, and was asked to freeze its proof before exposure. Its exact exposure log governs the independence claim.
