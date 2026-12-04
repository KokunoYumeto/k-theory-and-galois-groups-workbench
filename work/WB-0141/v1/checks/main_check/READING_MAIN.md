# Main's reading of the reconstruction paper (Sections stage-2 final, papers/04_reconstruction; 4,221 lines, 69 pp.)

Main 84594201, Claude Opus 5.5 at effort max, 3 Dec 2026. (Section time labels corrected at 16:15 UTC: they had been written without reading the clock.) For the 4 Dec posting decision (number 13, to be confirmed or
dropped to fork 2 before 23:30 UTC). Kept as I go so a context reset loses nothing.

## The run's own verification (read first)
- REVIEWS/INDEPENDENT/RECON_MAIN_THEOREMS_REPROOF_STATUS.md: the three arithmetic main theorems (Thms 1.1-type
  jardenreconstructionintro, two-line, finitely-generated) reconstructed from statements only (frozen 10:27/10:43 UTC),
  PASS relative to the published inputs (Jarden-Petersen Thm 1.3(ii), Asayama Thm 1.4, AT Prop 3.3/5.1, CHW Thm 4.18(5));
  geometric part targeted-checked by a second agent.
- REFEREE_reconstruction_stage2.md: source-guided referee reading of every statement and proof: passes; the remaining
  question q-recon-wild (arbitrary slim core-free rank-two wild subgroup) is stated in the paper as open.
- No correction of anyone's published work in the paper (grep): no author notes owed for errors. A note to Asayama
  (his Conjecture 1.3 proved for e >= 2) may be worth sending after posting: bears on his published conjecture.

## Lines 1-364 (Sections 1-4, start of 5): read 3 Dec between 16:09 and 16:14 UTC
- Thm (one-element criterion, thm-recon-oneclass): CHW Thm 4.18(5) point-function criterion; Lemma whole-residues
  (trace to P^1 with t having its only pole at q; class = beta - r kappa(t) on the punctured line since Pic = 0 and units
  are c t^m prod (t - c_i)^{m_i}; two evaluations t0, a t0 give -r kappa(a) = class of an actual element; (S) gives r in Z;
  higher dimension by a transverse curve): correct. Lemma proper-pic (NS finitely generated + Kummer-faithful Pic^0):
  correct, including lim Pic[n] = 0. The proof: div(F_n) = D + n B_n, [D] in every n Pic = 0, F_n/g = c_n h_n^n, constant
  fixed at x0, Kummer injectivity: correct.
- Lemma two-commutator (infinite l-adic order over the field fixed by two powers): commutator translation
  (1 - c_2^d) w_1 + (c_1^d - 1) w_2 with N_d(T)(T - 1) = c^d - 1: correct.
- Prop separation: probability p_l = (1 - 1/(l-1)^2)(1/l)(1 - 1/l) + (1/(l-1)^2)(1/l^2)(1 - 1/l^2) >= 1/(2l): checked
  (fixed root of a iff u in F_l d, since sigma_i fixes a^{1/l} zeta^j iff u_i + (chi_i - 1) j = 0); joint disjointness by
  commutator subgroups: correct. Prop power-separation: coprime splitting, N_d invertible when c^d != 1: correct.
- Thm two-line: independence -> a prime where a is an l-th power in K_{sigma,d} and b is not, contradicting the level-l
  relation; dependence b^n = a^s gives n alpha_l = s (infinite l-adic order), alpha in Q cap Zhat = Z, b = a^m by
  Kummer-faithfulness (Asayama Thm 1.4 for number-field bases): correct.
- Prop procyclic obstruction; Lemma finite extensions (R(k) => R(E)); Prop central obstruction (z central: point function
  a -> z(a) on A^1, not polynomial since it fixes k but moves Omega; R(k) => G_k slim); Cor one generator fails over every
  finite extension: correct as written.
- Thm finitely generated sampling fields: F^x/mu(F) free abelian; JP Thm 1.3(ii) for abelian varieties; AT Prop 3.3:
  correct given the cited statements (to read at the source: Asayama Conj 1.3 and Thm 1.4, JP Thm 1.3(ii), AT Prop 3.3).

## Lines 364-663 (end of Section 5 to Section 9): read 3 Dec between 16:09 and 16:14 UTC
- Thm scalar point functions: y(ut0)y(vt0)/y(t0)^2 has class -r kappa(t) (checked: the beta terms cancel): correct.
- Lemma Kummer restriction (no invariant vectors in T_l G_m or T_l A^dual by Kummer-faithfulness; restriction injective
  on H^1(-, Zhat(1))): correct. Lemma extending the point function (generalized Albanese, Spiess-Szamuely Prop 4.3; the
  relations sum n_i j(x_i) = 0 killed by Kummer-faithfulness): correct.
- Section 6 (G1-G4 from Carlson-Stix / CHW; Prop extend: graph closure, valuation-ring domination at codimension one,
  Hartogs; gluing without separatedness of Y): correct as written.
- Lemma constructible + REMARK 7.2: the exceptional set need not be closed (U = A^1 into A^1 coprod D(t): bijective
  fibre at 0 only); "Constructibility ... replaces the closedness assertion in the proof of [CS, Proposition 6.16]".
  Example checked. => a small correction to Carlson-Stix's proof (Prop 6.16): AUTHOR NOTE CANDIDATE (Carlson, Stix) after
  reading CS Prop 6.16 at the source.
- Lemma topos (gamma_V iso by constructibility + enough quasi-sections), proof of the relative theorem (awn, h-descent):
  correct as written.
- Section 8: Question q-recon-wild (open); Lemma pointwise Kummer data (h = -x on two balls; ratio +-1 an n-th power
  since mu_2n in K; JTWY Cor 6.13): correct. Lemma translated torsor: b = (q+1)/(q-1), v(b -+ 1) = v(2) < r, and
  (h(1) - b)/(1 - b) = q: checked by hand; the forcing of m = 0, n = 1, kappa(A) = 0 mod p: correct.
- Lemma norm transfer: correct.

## Lines 663-952 (Section 10, henselian criterion; start of Section 11): read 3 Dec between 16:09 and 16:14 UTC
- Lemma henselian continuity (CHW Prop 3.6, Thm A.8; JTWY Cor 6.13 since (a) makes kappa_L(p) nonzero): correct.
- Lemma rational residues (corestriction residue uses residue degrees; ratio at t0, p^m t0 gives kappa(b) = m alpha
  kappa(p), (b) makes alpha rational): correct.
- Lemma power descent: R = sigma P / P agrees with lambda(sigma P)/lambda(P) in F(Z) at infinitely many constants, so
  R in F(Z), fixed by sigma, R^e = 1 by telescoping, R = 1 by monicity: checked, correct.
- Lemma norm polynomials: roots of unity uniformly discrete (|zeta - 1|_p >= p^{-1/(p-1)}), analytic branches of
  N_i^{m_i} = R_i(t), interpolation at d+1 constants, power descent, globalization by residues and normality; the final
  complex step (|P(a)| = |Q(a)| on a dense set => P Pbar = Q Qbar in Z, Zbar; coefficient of Z^j Zbar^d gives p_j = q_j):
  checked, correct.
- Proof of the criterion (CHW Thm 4.18(4); one graph component of degree one by the second generic projection; poles
  excluded by henselian approach and continuity): correct as written.
- Lemma local Kummer (P_M/N_M central in G_M/N_M since commutators lie in ker chi_p cap P_M): correct. Lemma affine
  complements (H^1(J, V) = 0, complements conjugate, a subspace of dimension <= r in V^2 of dimension 2r): correct.

## Lines 952-1237 (Section 11 wild pairs; Section 12 radical criterion): read 3 Dec between 16:09 and 16:14 UTC
- Prop wild arithmetic ((a) since N fixes mu_infty; (b) by determinants of two Haar evaluations and the valuation
  functional): correct. Prop wild free factor (Iwasawa: P free pro-p of countably infinite rank; Frattini criterion;
  malnormality of free factors, Herfort-Zalesskii; slimness): correct. Thm wild reconstruction, Cor scalar points: correct.
- Thm radical-kernel criterion, Lemma radical residues: Lang's p-adic six exponentials (Serre's expose, Thm 1, p. 15-02):
  three Q-independent logs (powers of three primes other than p, close to 1) and exponents 1, d rho with algebraic values
  => 1, d rho dependent => rho rational: correct (6 > 5); log c_i = d rho log r_i from the rational local Kummer
  relation: correct. D_a uniformly isolated at 1 (v_p(zeta a^q) = q v_p(a)): correct; the replacement steps in the
  henselian proof (P_t(c)/P_g(t,c) in D_a, ratio -> 1 at c = p^{-m}): correct.

## Lines 1237-1516 (Thm radical generic; Section 13 algebraic descent; Section 14 unit kernel, start): read 3 Dec between 16:09 and 16:14 UTC
- Thm generic pairs fixing a radical (exact local kernel Q_p kappa(a) on N_a; D_a fixed; affine complements; two-character
  determinant; free factor via finite codimension in P/Phi(P)): correct.
- Lemma algebraic descent (R(L) => R(k) for L/k algebraic: slicing at finite constant objects, limit of finite-stage
  functors (Stacks 0EYL, 01ZM; CHW A.8, A.9), pinnedness, descent of the unit by Galois invariance): correct as written.
  Cor subfields: correct.
- Prop unit kernel (U1), (U2): local Kummer space = valuation line + principal-unit line; W = units with log in Q_p =
  units with a power in F_0: correct.

## Lines 1516-1845 (Section 14 end; Section 15 start): read 3 Dec between 16:09 and 16:14 UTC
- Prop translated values (U3): R_g constant 1 gives g(a) + b = g(b) + a and g(a) b = g(b) a, so delta (b - a) = 0;
  then a rational c with v_p(a - c) > v_p(a - b) breaks the unit condition: checked, correct. (U4), (U5): correct.
  W cap (1 - W) in F_0 cup Q(mu_infty); zeta_3 for p = 2 mod 3, (1 - zeta_3)^6 = -27: checked.
- Lemma metabelian comparison: [[1+E12, 1+E23], [1+E34, 1+E45]] = 1 + E15 != 1 so P'' != 1; malnormality: checked.
- Prop affine point functions: lines to lines over F_0 (d_n = b + p^n (b - a), (U5)), additivity by parallelograms,
  Q-linearity, alpha_0 = 1 from x = p, then (U3) gives f(x) = x: checked, correct.
- Thm finite local kernel criterion; Lemma unit grid (B >= 2d, degree <= 2d - 1 per variable, non-proportional linear
  parts give U(X) Q(Y) = V(Y) P(X) in independent variables, proper fractions vanish): checked, correct.
- Lemma algebraization of the actual norm (first part: coefficients in M by the local germ and Hensel; injective vertical
  Jacobian by the grid lemma with sigma nontrivial on the cubic field; implicit function theorem; etale => algebraic
  germs): correct so far.

## Lines 1845-2174 (Section 15 end; Section 16 subspace theorem): read 3 Dec between 16:09 and 16:14 UTC
- Lemma algebraization, second part: block-splitting over C_p, logarithmic differentiation with sigma != 1, tau
  nontrivial on the cubic field (two nonidentity embeddings, one excluded at most), grid lemma => off-diagonal derivatives
  vanish; algebraicity in T_1; agreement of germs; M-linear differential with values in M_0 is zero as [M:M_0] > 1:
  checked, correct.
- Proof of the finite local kernel criterion (valuation at c = z + p^m forces the monic polynomials equal): correct.
  Thm generic rational-unit fields (e alpha = v_p(N b) since u is a unit): correct.
- Thm fixed local unit subspace (N_F/N_U = Lambda_U; xi(g n g^-1) = chi_p(g) xi(n) gives normality; exact local kernel;
  pointwise fixedness via integral restriction into Z_p(1); determinant argument; small germ in M_0 by exp/log): correct.
  Cor arbitrary algebraic unit: correct.

## Lines 2174-2504 (Prop Picard-Tate caution; Section 17 general local constraints): read 3 Dec between 16:09 and 16:14 UTC
- Prop Picard-Tate caution: K fixed by the closed commutator of G_{Q_5}; y^2 = x^3 - x has [i] over F_0 (5 = 1 mod 4),
  Galois image on T_5 A abelian (centralizer of [i]), A[5^infty] in A(K), T_5 Pic(C) = Z_5^2: checked, correct.
- Thm finite local germ with a scalar test (rho rational via t0, t0 a^n; R(1/w) analytic with values in M_0, M-linear
  differential with values in M_0 vanishes): correct.
- Lemma unramified anchor (a = b_0/sigma(b_0), b_0 = 1 + p^m theta; log a != 0 with trace zero; minimal polynomial of sigma
  on its Q-span is Phi_5; (sigma^i - 1)x independent for i = 1, 2, 3; six exponentials): checked, correct.
- Thm any fixed local Kummer subspace: correct (same pattern as the unit subspace theorem; a not in D_V since its log is
  not sigma-fixed).

## Lines 2504-2863 (Section 18 wild commutator; Section 19 completed unramified field; Section 20 start): read 3 Dec between 16:09 and 16:14 UTC
- Lemma commutator restriction (P_M/S_M abelian with nontrivial cyclotomic character): correct. Prop commutator
  arithmetic: correct. Prop commutator group (S free pro-p, Ribes 3.12.5; UT_3(F_p) characters eta_i([x_0, x_j]) =
  delta_ij give infinite rank; free factor of S, malnormality; S in Phi(P) so not a free factor of P; [N:S] infinite):
  checked, correct. Thm commutator reconstruction: correct.
- Thm completed unramified germ (M cap Qbar = BF by the trace-dual basis; L = C(p^{1/l}) cyclic Eisenstein of degree l,
  grid {s + i + j theta}; at least two nonidentity restrictions to L; same norm algebraization): correct as written.

## Lines 2863-3203 (Section 20 infinite unramified radical constraints; Section 21 start): read 3 Dec between 16:09 and 16:14 UTC
- Lemma infinite unit uniformizer (p^c kills H^1(I/N, mu_{p^n}); uniform bound p^n | p^c v_p(b); finite intersection;
  p = 2: sqrt2 = zeta_8 + zeta_8^-1 fixed by N): checked, correct.
- Thm infinite unit kernel ({0} + (M cap C) for T; Q_p + (M cap C) for T_0): correct.
- Lemma radical groups (normal in D; J free pro-p of infinite rank: tame field of ramification e, residue degree f gives
  dimension (ef + 1) - (f + 1) = (e - 1) f): checked, correct.
- Lemma tame anchor (a = b/sigma(b), b = 1 + p^k theta, theta = p^{1/l}, l >= 5; log a ~ (1 - zeta) p^k theta != 0, trace
  zero, minimal polynomial Phi_l of degree >= 4; six exponentials): checked, correct.
- Thm intermediate unramified, Cor (T and T_0 families): correct.

## Lines 3203-3522 (Section 21 no-germ criterion; Section 22 finite overgroups): read 3 Dec between 16:09 and 16:14 UTC
- Thm stable kernel criterion without a germ hypothesis: F = completion of E, F cap Qbar = E (G_E acts by isometries;
  Hensel), Gal(M/F) = Gal(E'/E); the anchor's Kummer extensions E(a^{1/p^n}) have unbounded degree, completion keeps the
  degree, L_0 of degree >= 3; grid, implicit function theorem over complete F (contraction), off-diagonal derivatives,
  M-linear differential with values in the closed proper subfield F; exact powers; ratio at c = 1/w identically 1; the
  graph argument: correct as written. This criterion subsumes the earlier finite-germ and completed-unramified ones.
- Thm finite overgroups (exact kernel D_V cap E^x when N_V normal in J; unramified anchor; determinant; K_0 of degree
  <= [J:N_V]; Core_J(N_V) = N_{V'} for the non-normal case): correct as written.

## Lines 3522-3855 (Prop nonstable kernel; Thm persistent kernel; Section 23 mixed base): read 3 Dec between 16:09 and 16:14 UTC
- Prop nonstable actual kernel: dim H^1(G_{F_0}, F_p) = [F_0:Q_p] + 2 (mu_p in F_0; Snowden); characters vanishing on N
  span <= 3 dimensions; b = (1 + t theta)/(1 + t q(theta)) has norm one and orbit p; in A x| C_p a nontrivial-head element
  has order p (the cyclic sum of a zero-sum vector is 0); A_0 = N_W finite-local annihilator; Thm finite overgroups:
  checked, correct.
- Thm persistent kernel failure: R/J_0 pro-prime-to-p; unramified M_n of degree l^n gives dim H^1(D_n, F_p) = [M_0:Q_p]
  l^n + 2 unbounded, so J_0 has infinite Frattini image; gamma = pi(g_0) of infinite order; the elementary fact (u = 1 +
  theta, b = sigma(u)/u in L minus L_0, all p-power roots in L since tau(b_n) = b_n for tau in C''): checked, correct.
- Thm mixed base (scalar rationality over K, stable kernel over L; base change to L' = LK' by the algebraic-descent limit;
  completion steps over L'; descent of the unit to K'): correct as written.

## Lines 3855-4221 (Sections 24-26, closing note, bibliography): read 3 Dec between 16:09 and 16:14 UTC. WHOLE PAPER READ.
- Lemma max pro-p kernel; Lemma detection on a normal closure (exceptional pairs in an affine image of dimension
  (r - s) + s = r < 2r): correct. Thm persistent reconstruction (H_0 = normal closure of h = H cap J_0; stable kernel over
  L = K F; unramified anchor of degree l >= 5 disjoint from the pro-p tower; mixed-base theorem): correct as written.
- Thm Grothendieck's field faithfulness (any k, any l, elementary abelian l-quotient; Kummer case: order q e prime to l;
  Artin-Schreier case: h^{qe} = h mod (z^p - z), simple pole not a coboundary): checked, correct. Remark 25.2 corrects our
  own earlier reading (identity vs t -> t^p on F_p(t)).
- Thm henselian reconstruction from a conjugate orbit (ratios g(t)/g(s) generate the torus; lambda_i rational;
  s > 2d conjugates; derivations give B/B' in Omega(Z); no constant roots so B = B'; graph of degree one; poles excluded in
  any valuation rank): correct as written. Example: B(Z) = (Z - t)^2 - t, B^2 has cubic coefficient -4t: checked.
- Prop residue characteristic: correct. Cor maximal abelian extensions of local fields (central element of infinite
  cyclotomic order; Q_p(mu_infty) not sub-q-adic since a f.g. extension of Q_q has finitely many roots of unity): correct.
- Closing note: programs 'Finite arithmetic', 'Translated torsors', 'Henselian norms' said to be in the workbench: CHECK
  before posting that they are there (paper folder code/).
- Bibliography to verify: HSS arXiv:2611.32721v1; Asayama arXiv:2601.10298v1 (Conjecture 1.3 and Theorem 1.4 -- the
  paper says its Theorem 4.10 proves Conj 1.3 for e >= 2: READ AT THE SOURCE); JP Thm 1.3(ii) (finite-extension
  quantifier); AT (bib lists only Prop 5.1 but the text cites Prop 3.3, Thm 3.1(2-ii), Thm 4.1, Thm 5.3: minor);
  CS Prop 6.16 (closedness: author-note candidate).

VERDICT SO FAR (16:14 UTC): no mathematical error found in a full reading; the run's own statement-first reconstruction
of the arithmetic main theorems and its referee reading agree. Remaining before posting: the source statements above,
the links, the programs in the workbench, the abstract length.
