"""Exact illustrative norm and interpolation calculations over Q(t)."""
from sympy import Poly, diff, expand, rem, resultant, symbols

x, z, t, u, v = symbols("x z t u v")
fiber = x**2 - t
function = x + t
norm = expand(resultant(fiber, z - function, x))
assert norm == expand((z - t)**2 - t)
print("Quadratic projection x^2=t, output x+t: B(Z)=(Z-t)^2-t.")

# Evaluating a monic quadratic at all roots of Z^5-2 and squaring gives a
# quartic. Five distinct evaluations determine all five coefficients.
basis = z**5 - 2
assert expand(rem(expand(norm**2), basis, z) - norm**2) == 0
assert Poly(basis, z).gcd(Poly(diff(basis,z),z)).degree()==0
coefficients = Poly(expand(norm**2),z).all_coeffs()
assert coefficients[:3] == [1, -4*t, 6*t**2-2*t]
print("Five conjugates of a fifth root of two determine the squared norm; the cubic coefficient is -4t.")

# A general C=(Z^2+uZ+v) with coefficients independent of t is a
# comparison for the logarithmic derivative. The numerator of R-c has
# degree at most four: divisibility by the degree-five orbit forces zero.
comparison=z**2 + u*z + v
delta=expand(diff(norm,t)*comparison - diff(comparison,t)*norm)
assert Poly(delta,z).degree() <= 3
c=symbols("c")
test=expand(delta - c*norm*comparison)
assert Poly(test,z).degree()==4 and Poly(test,z).LC()==-c
assert expand(rem(test,basis,z)-test)==0
print("The cleared logarithmic-derivative equation has degree at most four; its leading coefficient is -c.")

# Constant-root factors are precisely the ambiguity left by differentiation.
b=(z-1)*(z-t)
bp=(z-3)*(z-t)
assert expand(diff(b,t)*bp-diff(bp,t)*b)==0
assert expand(b*(z-3)-bp*(z-1))==0
print("Constant-root control: (Z-1)(Z-t) and (Z-3)(Z-t) have the same logarithmic derivative.")
