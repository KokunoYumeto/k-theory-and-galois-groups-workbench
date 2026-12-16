import sympy as sp
x, y, v = sp.symbols('x y v')
ok = []
def chk(n, c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ') + n)
# division polynomials for y^2 = x^3 + 1 (a = 0, b = 1)
a, b = 0, 1
F = x**3 + a*x + b
psi = {0: 0, 1: 1, 2: 2*y, 3: 3*x**4 + 6*a*x**2 + 12*b*x - a**2,
       4: 4*y*(x**6 + 5*a*x**4 + 20*b*x**3 - 5*a**2*x**2 - 4*a*b*x - 8*b**2 - a**3)}
def P(n):
    if n in psi: return psi[n]
    m = n // 2
    if n % 2: r = P(m+2)*P(m)**3 - P(m-1)*P(m+1)**3
    else: r = (P(m)/(2*y))*(P(m+2)*P(m-1)**2 - P(m-2)*P(m+1)**2)
    r = sp.expand(sp.expand(r).subs(y**2, F)); r = sp.expand(r.subs(y**2, F))
    psi[n] = r; return r
def red(e):
    e = sp.expand(e)
    for _ in range(6): e = sp.expand(e.subs(y**2, F))
    return e
def xn(n):
    num = red(x*P(n)**2 - P(n-1)*P(n+1)); den = red(P(n)**2)
    return sp.cancel(num/den)
chk('x(2P) = (x^4-8x)/(4(x^3+1))', sp.simplify(xn(2) - (x**4-8*x)/(4*(x**3+1))) == 0)
chk('x(3P) = (x^9-96x^6+48x^3+64)/(9x^2(x^3+4)^2)', sp.simplify(xn(3) - (x**9-96*x**6+48*x**3+64)/(9*x**2*(x**3+4)**2)) == 0)
chk('x(2P)-x = -3x(x^3+4)/(4(x^3+1))', sp.simplify((x**4-8*x)/(4*(x**3+1)) - x + 3*x*(x**3+4)/(4*(x**3+1))) == 0)
chk('cross-multiplied numerator', sp.expand(9*v*(v-8)*(v+4)**2 - 4*(v+1)*(v**3-96*v**2+48*v+64) - (5*v**4+380*v**3-240*v**2-1600*v-256)) == 0)
p5 = red(P(5))
chk('psi_5 = 5x^12+380x^9-240x^6-1600x^3-256', sp.expand(p5 - (5*x**12+380*x**9-240*x**6-1600*x**3-256)) == 0)
# Newton polygon at 5 of 5 + 380U^3 - 240U^6 - 1600U^9 - 256U^12
pts = [(0,1),(3,sp.multiplicity(5,380)),(6,sp.multiplicity(5,240)),(9,sp.multiplicity(5,1600)),(12,0)]
chk('coefficient valuations 1,1,1,2,0', [p[1] for p in pts] == [1,1,1,2,0])
chk('Newton polygon one segment of slope -1/12', all(p[1] >= 1 - sp.Rational(p[0],12) for p in pts))
# group of order 16: <r,c | r^8=c^2=1, crc^-1=r^5>, derived subgroup <r^4>, det kernel
els = [(i,j) for i in range(8) for j in range(2)]
def mul(p, q):  # (r^i c^j)(r^k c^l) = r^(i + 5^j k) c^(j+l)
    i,j = p; k,l = q; return ((i + (5**j)*k) % 8, (j+l) % 2)
def inv(p):
    for q in els:
        if mul(p,q) == (0,0): return q
comms = {mul(mul(p,q),mul(inv(p),inv(q))) for p in els for q in els}
chk('derived subgroup = {1, r^4}', comms == {(0,0),(4,0)})
t = 2  # an element of order 4 in F_5^x
det = lambda p: (pow(t, p[0], 5) * (4 if p[1] else 1)) % 5
chk('det(c) = -1 = t^2', det((0,1)) == 4 == pow(t,2,5))
chk('det kernel = {1,r^4,r^2c,r^6c}', {p for p in els if det(p) == 1} == {(0,0),(4,0),(2,1),(6,1)})
chk('(r^2c)^2 = r^4', mul((2,1),(2,1)) == (4,0))
# product formula for Yelton: prod_{j != i}(z^j - z^i) = 5 z^(4i)
z = sp.exp(2*sp.pi*sp.I/5)
chk('prod_{j!=i}(a_j-a_i) = 5 a_i^4', all(abs(sp.N(sp.prod([z**j - z**i for j in range(5) if j != i]) - 5*z**(4*i), 30)) < 1e-25 for i in range(5)))
# F_81 checks: delta with delta^9 = -delta, the trace form alternating and Weil-adjoint; S^4 = -1
p = 3
GF = sp.GF(3)
# build F_81 = F_3[w]/(w^4 + w^3 + w^2 + w + 1)? use irreducible x^4 + x + 2 over F_3
mod = sp.Poly(x**4 + x + 2, x, modulus=3)
chk('x^4+x+2 irreducible over F_3', mod.is_irreducible)
def fm(p_, q_): return (sp.Poly(p_, x, modulus=3) * sp.Poly(q_, x, modulus=3)).rem(mod)
elems = [sp.Poly(sum(c*x**k for k, c in enumerate(cs)), x, modulus=3) for cs in __import__('itertools').product(range(3), repeat=4)]
one = sp.Poly(1, x, modulus=3)
def pw(e, n):
    r = one
    for _ in range(n): r = (r*e).rem(mod)
    return r
def tr(e): return (e + pw(e,3) + pw(e,9) + pw(e,27)).rem(mod)
deltas = [e for e in elems if not e.is_zero and (pw(e,9) + e).rem(mod).is_zero]
chk('delta^9 = -delta has solutions, all with delta^8 = -1', len(deltas) > 0 and all((pw(d,8) + one).rem(mod).is_zero for d in deltas))
d = deltas[0]
import random
random.seed(1)
samp = random.sample(elems, 12)
B = lambda u, w: tr((d*u*pw(w,9)).rem(mod))
chk('B alternating on samples', all(B(u,u).is_zero for u in samp))
chk('B skew on samples', all((B(u,w) + B(w,u)).rem(mod).is_zero for u in samp for w in samp))
zeta5 = [e for e in elems if not (e - one).is_zero and (pw(e,5) - one).rem(mod).is_zero][0]
chk('adjoint of zeta5 is zeta5^9 = zeta5^-1', all((B((zeta5*u).rem(mod), w) - B(u, (pw(zeta5,9)*w).rem(mod))).rem(mod).is_zero for u in samp for w in samp))
# S(u) = a u^3 similitude: find a with B(Su,Sv) = m B(u,v), m in {1,2}; then S^4 = a^40 = -1
good = []
for aa in elems:
    if aa.is_zero: continue
    for m in (1, 2):
        if all((B((aa*pw(u,3)).rem(mod), (aa*pw(w,3)).rem(mod)) - m*B(u,w)).rem(mod).is_zero for u in samp[:6] for w in samp[:6]):
            good.append((aa, m))
chk('similitudes S(u)=a u^3 exist and all have a^40 = -1', len(good) > 0 and all((pw(aa,40) + one).rem(mod).is_zero for aa, m in good))
print('ALL PASS' if all(ok) else 'SOME FAIL', len(ok))
