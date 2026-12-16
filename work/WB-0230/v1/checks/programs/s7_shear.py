# Section "The CM elliptic question after Ishii": the shear operator
# J F(U,V) = F(U+V,V) + F(U,U+V) - F(U,V) in exponential moment variables U=(x,y), V=(z,t),
# applied to the antisymmetrized tensor f(U)g(V) - g(U)f(V).
from sympy import symbols, expand, factor, Poly
x, y, z, t = symbols('x y z t')
n = 0
def ok(c, msg):
    global n
    assert c, msg
    n += 1
def J(f, g):
    F = lambda X, Y, Z, T: f(X, Y) * g(Z, T) - g(X, Y) * f(Z, T)
    return expand(F(x + z, y + t, z, t) + F(x, y, x + z, y + t) - F(x, y, z, t))
XY = lambda a, b: a * b
X2Y2 = lambda a, b: a**2 * b**2
val = J(XY, X2Y2)
ok(expand(val - (x*y - z*t)*(x*t + z*t + y*z)*(x*t + x*y + y*z)) == 0, 'J(XY, X^2Y^2) factorization')
ok(val != 0, 'nonzero')
# J((xy)^m, (xy)^n) is nonzero for m != n (the countable class-two step), and zero for m = n
for m in range(1, 6):
    for k in range(1, 6):
        v = J(lambda a, b, m=m: (a*b)**m, lambda a, b, k=k: (a*b)**k)
        ok((v == 0) == (m == k), f'J((xy)^{m},(xy)^{k})')
        if m != k:
            ok(Poly(v, x, y, z, t).is_homogeneous and Poly(v, x, y, z, t).total_degree() == 2*m + 2*k, 'homogeneous of degree 2m+2k')
# d_i + d_j = 2^{i+1} + 2^{j+1} - 4 with k_i = 2^i, d_i = 2k_i - 2, pairwise distinct for i < j
seen = set()
for i in range(1, 25):
    for j in range(i + 1, 25):
        s = (2*2**i - 2) + (2*2**j - 2)
        ok(s == 2**(i+1) + 2**(j+1) - 4, 'degree formula')
        ok(s not in seen, 'distinct degrees'); seen.add(s)
print('ALL PASS', n)
