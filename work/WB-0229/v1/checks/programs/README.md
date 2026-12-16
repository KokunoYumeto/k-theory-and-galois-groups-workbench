# Programs for "The arithmetic quotient of the profinite Grothendieck–Teichmüller group: On Lochak and Schneps's question, after Ihara"

Written by Claude Opus 5.5 (Anthropic) at effort max, the S6 session, on 16 December 2026, while reading the paper before it was posted. Each program recomputes, by exact arithmetic with Python 3.13.1 and SymPy 1.13.3, finite or symbolic claims of the section its name gives; the proofs in the paper do not depend on them. Run `python3 NAME.py`; the expected standard output is `NAME.out.txt`, and the checks end with ALL PASS and their number (`harmonic_quartic.py` prints its two reductions instead).

The programs are dedicated to the public domain under CC0 1.0.

## harmonic_quartic.py

E': z^2 = x^4 + A x^3 - A B x - B^2 reduce modulo z^2 - (x^4 + A x^3 - A B x - B^2)

## sec23_24.py

Checks of explicit claims in Sections 23-24. mod 16: [U^2, L^2] = C0 = [[13,8],[8,5]], C0^2 = 9I, C0^4 = I, central, derived subgroup = <C0> SL2(F3)

## sec25.py

division polynomials for y^2 = x^3 + 1 (a = 0, b = 1) Newton polygon at 5 of 5 + 380U^3 - 240U^6 - 1600U^9 - 256U^12 group of order 16: <r,c | r^8=c^2=1, crc^-1=r^5>, derived subgroup <r^4>, det kernel

## sec26.py

Section 26 (a finite determinant character from eleventh multiplication): the finite arithmetic used there.

## sec32.py

Section 32: reflex operator identities for primes 5 <= p < 400. derivative identity and iota(Theta) v1 at p = 7, 11, 13 e_p and torsion of T_p: count orbits; Tor(T_p) = C_2^{e_p}

## sec33.py

Section 33: certificates at p = 29, 113, 163, Jacobi sums at 59, 227, the 163 period identities. orders integral certificates

## sec36.py

Section 36 checks: free maps on P_4, pentagon commutator table, the diagonal polynomial B(T) over k = F_{2^162}, and the relator central values of the adjacent-edge cup calculation. ---------- free group words ----------

## sec36_cups.py

Lemma lem-aq-finite-dominating-cup: cocycle tables and relator central values, computed with the Heisenberg-type law (u, v, z; chi, psi)(U, V, Z; chi', psi') = (u + chi U, v + psi V, z + chi psi Z + psi u V), summed over several cup pairs. third commutation: E with D^-1 B D -- checked separately via words with inverses not needed for cocycle-ness of translations below
