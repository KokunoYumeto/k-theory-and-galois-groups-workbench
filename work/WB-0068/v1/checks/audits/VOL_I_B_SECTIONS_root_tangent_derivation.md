# Tangential diagram counterexample: direct derivation

Date: 30 November 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not exposed. The derivation began from the statement before opening the source proof. A matching outline from another worker arrived during its recording, so this record is not counted as an isolated independent re-proof; the separate proof-blind worker record supplies that check.

Let S=G_m/Q and C=P1\{0,1,infinity}; use t=1 on S and a rational tangent at 0 on C. Then

    G = Zhat(1)_S ⋊ G_Q,
    Pi_(S×C) = (Zhat(1)_S × Delta_C) ⋊ G_Q.

The cusp normalizer at 0 is (Zhat(1)_S×I_0)⋊G_Q. Choose u∈Zhat^× outside {1,-1}, for instance u_2=3 and u_l=1 for odd l. Scale only the first geometric factor by u. This commutes with the cyclotomic action, extends to an automorphism of the entire displayed diagram, fixes I_0 pointwise, fixes the arithmetic G_Q subgroup, fixes the t=1 base section and fixes the constant tangent section.

Every nowhere-zero global normal vector is c t^m b, with c∈Q^× and m∈Z, since the units of Q[t,t^-1] are precisely such monomials. Its splitting has coefficient m on the geometric base inertia. Transporting the splitting for t b by the automorphism and its induced inverse on G changes that coefficient to u^-1. Conjugating the splitting by I_0 does not change this restriction to geometric base inertia, whose action on I_0 is trivial. Since an ordinary integer that is a unit in every Z_l is ±1, u^-1 is not any integer. The transported splitting is not induced by a global normal vector.

The automorphism acts nontrivially on G. This proves no fixed-G statement and no claim about a diagram with a fixed arithmetic generic-field marking. Those distinctions must remain explicit in the paper.
