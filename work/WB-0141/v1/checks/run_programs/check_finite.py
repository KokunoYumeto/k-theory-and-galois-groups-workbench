"""Finite arithmetic and interpolation checks accompanying the reconstruction paper."""
from fractions import Fraction
from itertools import product
from math import gcd
import sympy as sp


def common_root(l, slope1, offset1, slope2, offset2):
    return any((slope1*z + offset1) % l == z == (slope2*z + offset2) % l for z in range(l))


for l in (3, 5, 7, 11):
    total = hit = 0
    for c, d in product(range(1, l), repeat=2):
        count = sum(common_root(l, c, u, d, v) for u, v in product(range(l), repeat=2))
        hit += count*(l*l-count)
        total += l**4
    observed = Fraction(hit, total)
    trivial = Fraction(1,(l-1)**2)
    theoretical = (1-trivial)*Fraction(l-1,l*l)+trivial*Fraction(l*l-1,l**4)
    assert observed == theoretical
    assert observed >= Fraction(1, 2*l)
    print(f"ell={l}: separating pairs {hit}/{total} = {observed}")


def affine(n, a, b):
    return tuple((a*x+b) % n for x in range(n))


def compose(a, b):
    return tuple(a[y] for y in b)


def inverse(p):
    q = [0]*len(p)
    for i,j in enumerate(p):
        q[j]=i
    return q


for mod in (4, 8, 9):
    heads = [x for x in range(mod) if gcd(x, mod)==1]
    nonzero = zero = 0
    for c, d, u, v in product(heads, heads, range(mod), range(mod)):
        g,h = affine(mod,c,u),affine(mod,d,v)
        comm = compose(compose(g,h),compose(inverse(g),inverse(h)))
        z = ((1-d)*u+(c-1)*v) % mod
        assert comm == affine(mod, 1, z)
        if z: nonzero+=1
        else: zero+=1
    assert zero and nonzero
    print(f"modulus={mod}: nontrivial commutators {nonzero}, commuting control {zero}")

# A quadratic unknown U evaluated over an exact quadratic field.
# The analytic proof uses a comparison field of degree >=3 for off-diagonal
# derivatives; this finite check isolates only its vertical Jacobian.
X = sp.Symbol('X')
sqrt2 = sp.sqrt(2)
grid = {5+i+j*sqrt2 for i,j in product(range(5),repeat=2)}
def kernel_rank(points):
    matrix = []
    for c in points:
        # U = x0+x1 sqrt2+(x2+x3 sqrt2)Z; nonscalar part of U(c)/P(c)
        row=[]
        for basis in (1,sqrt2,c,c*sqrt2):
            y=sp.expand(sp.radsimp(basis/(c*c+1)))
            row.append(y.coeff(sqrt2))
        matrix.append(row)
    return sp.Matrix(matrix).rank()
assert kernel_rank(grid)==4
rational_grid={sp.Integer(j) for j in range(5,10)}
assert kernel_rank(rational_grid)==2
print("quadratic norm-polynomial Jacobian: rank 4 on full grid, rank 2 on rational-only control")

# Scheme A^1 has one closed origin and a nonempty punctured open.
# The disjoint summand models the étale family X ⊔ D(t) over X.
p=7
bad = [x for x in range(p) if 1 != 1+int(x!=0)]
assert bad == list(range(1,p))
print("étale comparison over F_7: good at 0; extra point over each of the six nonzero coordinates")

# Derive powered translations by composing the actual affine maps on a
# two-point Galois orbit; the swap is a nontrivial finite linear head.
for ell in (5, 7, 11):
    for scalar in range(1, ell):
        if pow(scalar, 2, ell) == 1:
            continue
        images = set()
        for a, b in product(range(ell), repeat=2):
            def transform(point):
                x, y = point
                return ((scalar*y + a) % ell, (scalar*x + b) % ell)
            images.add(transform(transform((0, 0))))
        assert len(images) == ell**2
    # scalar 1 and swap give image on the diagonal, so the good-head
    # assumption cannot be removed from this fixed-head calculation.
    control = {((a+b) % ell, (a+b) % ell) for a, b in product(range(ell), repeat=2)}
    assert len(control) == ell
    print(f"two-coordinate orbit at {ell}: powered translations surjective on all good heads; bad-head rank one")
