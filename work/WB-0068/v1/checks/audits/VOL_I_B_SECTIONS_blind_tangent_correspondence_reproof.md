# Independent re-proof: recognizing rational tangent sections by a two-map correspondence

Date: 30 November 2026. Checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. Worker: tripod_audit. Type: independent re-proof by the same model, relative to named literature inputs. The input was the theorem statement sent by charp_audit, not its proof. No LM6 F.45 source proof was read before this argument.

## Statement

For a number field K let U=P^1_K minus {0,1,infinity}, E=pi_1(U), Delta=pi_1(U_Kbar), and I_0 the marked actual cusp inertia at zero. A section s:G_K→N_E(I_0) is represented by an ordinary nonzero K-rational tangent vector if and only if there exist an open subgroup H⊂E surjecting onto G_K, a cusp inertia J of H, a section sigma:G_K→N_H(J), and continuous open G_K-homomorphisms p,q:H→E such that p identifies J with I_0, q(j)=p(j)^2 on J, and p sigma and q sigma are Delta-conjugate to s.

Inputs granted in the task: the open Hom theorem for hyperbolic curves over number fields; marked Belyi existence; injectivity of cusp packets. Kummer functoriality at a rational cusp is also used.

## Reverse direction: the correspondence forces an ordinary tangent

The open arithmetic subgroup H is pi_1(Y) for a connected finite etale cover Y→U defined over K. Its surjection to G_K makes Y geometrically connected. The open Hom theorem realizes p and q, up to geometric conjugacy, by dominant K-morphisms f,g:Y→U. Their action on J identifies its cusp y on the smooth completion of Y with zero on the completion of U, with respective ramification indices one and two. Since N_H(J) admits a section of the full G_K, its image in G_K is all of G_K; hence y has residue field K.

Choose a local parameter u at y defined over K and use the coordinate t at zero of U. There are a,b∈K^× with

f^*t=a u+O(u^2), and g^*t=b u^2+O(u^3).

Choose the corresponding local tangential splitting at u=1. The section sigma has a completed Kummer parameter z∈widehat{K^×}. On cusp parameters, f maps z to [a]z and g maps z to [b]z^2 (multiplicative notation). The first-order coefficient and ramification degree determine these formulas; higher terms are units with residue one in the local ring and do not change the tangent Kummer class.

Cusp-packet injectivity turns the asserted geometric conjugacies into equality of these completed parameters at the marked target cusp. Thus

[a]z=[b]z^2,

so z=[a/b]. In particular its image s has tangent parameter [a^2/b], which is the Kummer class of a genuine nonzero element of K. Therefore s is ordinary rational tangential. Notice that the arithmetic identity z=z^2 up to actual scalar factors, rather than a choice of profinite generator alone, forces integrality in the multiplicative field.

## Forward direction: construction for a given tangent

Let s be represented by a tangent v∈K^× at zero. On P^1_K with coordinate u consider

f(u)=u, and g(u)=u^2/v.

Let D be the finite Galois-stable set containing 0,1,infinity and every root of u^2=v. By marked Belyi existence, choose a finite K-map r:P^1→P^1 with branch values in {0,1,infinity} such that D⊂r^{-1}({0,1,infinity}). Set Y=P^1 minus r^{-1}({0,1,infinity}). The restriction r:Y→U is finite etale, so H=pi_1(Y) is an open subgroup of E after choosing paths. Y is geometrically connected and H surjects G_K. Both f and g restrict to K-morphisms Y→U.

At y=0 their ramification indices are one and two, respectively. Their induced fundamental-group homomorphisms are open: f is an open immersion of hyperbolic curves and its pi_1-map is surjective; g factors as deletion of finitely many points followed by the finite etale map u↦u^2/v onto U, so its image has finite index. Choose cusp-compatible basepoint paths so p identifies J with the chosen I_0 and q(j)=p(j)^2.

Let sigma be the ordinary tangent section at y=0 with tangent parameter v in the u-coordinate. Its image under f has parameter v. Its image under g has parameter v^2/v=v. Therefore both induced sections are geometrically conjugate to s, and all required conditions hold.

## Scope of the check

This establishes the exact existence equivalence using the named open Hom, marked Belyi, cusp-packet and Kummer inputs. The source statement concerns actual arithmetic open homomorphisms and the full cusp packet; a purely abstract automorphism of the normalizer diagram does not provide those morphisms. This is compatible with the independent counterexample in VOL_I_B_SECTIONS_blind_tangent_reproof.md.

The present check has not itself reopened the named published inputs, so it is an independent mathematical re-proof conditional on those explicitly stated inputs, not a completed literature audit.
