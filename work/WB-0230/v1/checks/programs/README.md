# Programs for "Anderson and Ihara's question for once-punctured CM elliptic curves after Ishii: the outer Galois action detects the full elliptic-unit radical at every split prime $p\geq 5$"

Written by Claude Opus 5.5 (Anthropic) at effort max, the S6 session, on 16 December 2026, while reading the paper before it was posted. Each program recomputes, by exact arithmetic with Python 3.13.1 and SymPy 1.13.3, finite or symbolic claims of the section its name gives; the proofs in the paper do not depend on them. Run `python3 NAME.py`; the expected standard output is `NAME.out.txt`, and the checks end with ALL PASS and their number.

The programs are dedicated to the public domain under CC0 1.0.

## s5_reflection_table.py

Section "Reflection and a finite list of arithmetic exceptions": for 1 <= m <= 30, theta_m = 2 + 2m, E_m = { primes p >= 2^31 dividing num(B_theta_m) }. Bernoulli numbers from the defining recurrence sum_{k=0}^{n} C(n+1,k) B_k = 0 (exact fractions),

## s6_two_adic.py

Section "The prime two": the 2-adic valuations of the Newton coefficients delta_i = prod_{j<i} (5^{m_i} - 5^{m_j}), m_i = 2i+3, and the comparison with the Soule image ideal 2(2m-6)! Z_2 and d_m(F^m H_2) = 2^{m-3-v_2((m-1)/2)} Z_2.

## s7_low_class_two.py

Section "The CM elliptic question after Ishii", subsection "An explicit nonzero commutator in finite geometric quotients": the derivations d in D_22 and e, f in D_33 given by Lyndon coefficient vectors, the Witt dimensions, the boundary equations,

## s7_pollack.py

Section "The CM elliptic question after Ishii": the first Pollack relation [e4,e10] - 3[e6,e8] = 0 for the derivations e_k(a) = A_k, e_k(b) = sum_{j<k/2} (-1)^j [A_j, A_{k-1-j}], A_j = ad_a^j(b),

## s7_shear.py

Section "The CM elliptic question after Ishii": the shear operator J F(U,V) = F(U+V,V) + F(U,U+V) - F(U,V) in exponential moment variables U=(x,y), V=(z,t), applied to the antisymmetrized tensor f(U)g(V) - g(U)f(V).

## s7_two_examples.py

Section "The CM elliptic question after Ishii", Proposition on the two examples (Q(i), 5) and (Q(sqrt-3), 7), and the finite facts of the genus-ten cover in the degree-seven section.  Every printed number is recomputed.

## s8_johnson_detector.py

Section "The degree-seven geometric detector", Proposition on the five-term detector: six degree-seven Johnson elements Z_r = [...[delta_t1, delta_t2], ..., delta_t7] built from degree-one elements delta_t of wedge^3 V (G = 5, e_0 = x_1, e_1 = y_1, ..., e_9 = y_5),

## s8_line_tangency.py

Section "The degree-seven geometric detector", Lemma (line tangency): recompute the invariant line-tangent inputs (table of raw diagrams, ranks, kernels), the seven scalar equations M_7 and the five contractions K on all twelve inputs, the polynomial identity

## s9_magnus.py

Section "Integral splitting of adjacent geometric weights": Magnus expansions modulo degree four in rank two, the formula for phi_a on A_2(F) = Gamma_2/Gamma_4, the involution tau = phi_{-1}, the section s_2, and the controls (ii), (iv), (v).

Other files: `s5_pratt_certificates.txt`.
