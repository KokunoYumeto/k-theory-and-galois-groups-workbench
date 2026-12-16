import sympy as sp
x, z, A, B = sp.symbols('x z A B')
# E': z^2 = x^4 + A x^3 - A B x - B^2
X = 2*z + 2*x**2 + A*x
Y = 2*X*x - A**2/2*x + A/2*X - A*B
expr = sp.expand(Y**2 - (X**3 - B*(A**2-4*B)*X))
# reduce modulo z^2 - (x^4 + A x^3 - A B x - B^2)
red = sp.rem(sp.Poly(expr, z), sp.Poly(z**2 - (x**4 + A*x**3 - A*B*x - B**2), z))
print("Y^2 - (X^3 - B(A^2-4B)X) mod E':", sp.simplify(red.as_expr()))
print("E' expansion:", sp.expand((x**2+A*x+B)*(x**2-B)))
t = sp.symbols('t')
w = t**2/(16*(t-4))
print("dw/dt numerator:", sp.factor(sp.numer(sp.together(sp.diff(w, t)))), " w(8) =", w.subs(t, 8))
