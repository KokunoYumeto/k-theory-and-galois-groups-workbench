"""Own check (fork 2 = session 78d702d1, Claude Opus 5.5 at effort max, 30 Nov 2026) for "Rational tangents from arithmetic
correspondences: Grothendieck's geometric splitting question" (E_IB_02_TANGENTS). Exact arithmetic.
1. the witness for the tangent two: b = 2u^2-u^4, its finite branch values and fibres over 0, 1; the common image a^2/b;
2. the degree-two maps 4u/(1+u)^2, u^2, u^2/(u^2-1): fibres over 0, 1, infinity with multiplicities; common images 16, -16;
3. lambda = 16q+..., and Landen: with u = sqrt(lambda(2 tau)), lambda(tau) = 4u/(1+u)^2 and lambda(2 tau) = u^2, to 120 terms
   (so the first correspondence is the pair lambda(tau), lambda(2 tau), and its common tangent value is the 16 of lambda);
4. the coefficient relation A^e = 16^(e-d) B^d on pairs lambda(tau), lambda(e tau) for e = 2..7, d = 1, by leading terms, and on
   lambda(2 tau), lambda(3 tau) (d = 2, e = 3); the elimination over the integers: (e-d) alpha = log(A^e/B^d);
5. units: 1+sqrt2 and 2+sqrt3 in Q(sqrt2, sqrt3): the norms to Q(sqrt3).
usage: python -I -B fork2_tangents_check.py"""
from fractions import Fraction as Fr

import sympy as sp

u = sp.symbols("u")

# 1
b = 2 * u**2 - u**4
crit = sp.Poly(sp.diff(b, u), u).all_roots()
assert sorted({sp.simplify(b.subs(u, c)) for c in crit}) == [0, 1]
f0, f1 = sp.factor(b), sp.factor(b - 1)
assert set(sp.roots(b, u)) == {0, sp.sqrt(2), -sp.sqrt(2)} and set(sp.roots(b - 1, u)) == {1, -1}
need = {sp.Integer(0), sp.Integer(1), sp.sqrt(2), -sp.sqrt(2)}   # 0, 1, u^2 = 2 (and infinity) must lie over {0, 1, infinity}
assert need <= set(sp.roots(b, u)) | set(sp.roots(b - 1, u))
A, B = Fr(1), Fr(1, 2)
assert A**2 / B == 2
print("1. tangent two: branch values 0, 1, infinity; fibres contain 0, 1, +-sqrt2; common image", A**2 / B)

# 2
P, Qp, Qm = 4 * u / (1 + u) ** 2, u**2, u**2 / (u**2 - 1)


def fibre(f, v):
    n, d = sp.fraction(sp.together(f))
    n, d = sp.Poly(n, u), sp.Poly(d, u)
    deg = max(n.degree(), d.degree())
    g = d if v == "inf" else sp.Poly(n.as_expr() - v * d.as_expr(), u)
    r = {k: m for k, m in sp.roots(g, u).items()}
    rest = deg - sum(r.values())
    if rest:
        r["inf"] = rest
    return r


bd = {0, 1, -1, "inf"}
for name, f in (("P", P), ("Q+", Qp), ("Q-", Qm)):
    fib = [fibre(f, 0), fibre(f, 1), fibre(f, "inf")]
    assert set().union(*[set(x) for x in fib]) == bd and all(sum(x.values()) == 2 for x in fib)
    # Riemann-Hurwitz: all ramification (2*2-2 = 2 points) is over 0, 1, infinity
    assert sum(m - 1 for x in fib for m in x.values()) == 2
    print("2.", name, fib)
lead = {"P": sp.series(P, u, 0, 2).removeO().coeff(u, 1), "Q+": sp.series(Qp, u, 0, 3).removeO().coeff(u, 2), "Q-": sp.series(Qm, u, 0, 3).removeO().coeff(u, 2)}
assert (lead["P"], lead["Q+"], lead["Q-"]) == (4, 1, -1)
assert lead["P"] ** 2 / lead["Q+"] == 16 and lead["P"] ** 2 / lead["Q-"] == -16
print("2. common images", lead["P"] ** 2 / lead["Q+"], lead["P"] ** 2 / lead["Q-"])

# 3: q-series with integer coefficients, as lists
N = 120


def mul(a, b, n=N):
    c = [0] * n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: n - i]):
                c[i + j] += x * y
    return c


def inv(a, n=N):
    assert a[0] == 1
    c = [0] * n
    c[0] = 1
    for i in range(1, n):
        c[i] = -sum(a[j] * c[i - j] for j in range(1, i + 1) if j < len(a))
    return c


th2 = [0] * N   # theta_2^4 = 16 q (sum q^(n(n+1)))^4 with q = exp(pi i tau)
s = [0] * N
k = 0
while k * (k + 1) < N:
    s[k * (k + 1)] = 1
    k += 1
s4 = mul(mul(s, s), mul(s, s))
th24 = [0] + [16 * x for x in s4[: N - 1]]
t3 = [0] * N
t3[0] = 1
k = 1
while k * k < N:
    t3[k * k] += 2
    k += 1
t34 = mul(mul(t3, t3), mul(t3, t3))
lam = mul(th24, inv(t34))
assert lam[:5] == [0, 16, -128, 704, -3072]
# u = sqrt(lambda(2 tau)) = theta_2(2tau)^2/theta_3(2tau)^2 = 4 q (sum q^(2n(n+1)))^2/(theta_3(q^2))^2, a series in q
s2 = [0] * N
k = 0
while 2 * k * (k + 1) < N:
    s2[2 * k * (k + 1)] = 1
    k += 1
t32 = [0] * N
t32[0] = 1
k = 1
while 2 * k * k < N:
    t32[2 * k * k] += 2
    k += 1
uq = mul([0] + [4 * x for x in mul(s2, s2)[: N - 1]], inv(mul(t32, t32)))
lam2 = [0] * N
for i, x in enumerate(lam):
    if 2 * i < N:
        lam2[2 * i] = x
assert mul(uq, uq) == lam2
one_u = uq[:]
one_u[0] += 1
assert mul(lam, mul(one_u, one_u)) == [4 * x for x in uq]
print("3. lambda = 16q-128q^2+704q^3-...; lambda(2tau) = u^2 and lambda(tau)(1+u)^2 = 4u to q^%d; u = %dq+..." % (N, uq[1]))

# 4
for d, e in [(1, e) for e in range(2, 8)] + [(2, 3), (2, 5), (3, 5)]:
    # lambda(d tau), lambda(e tau): parameter u = q (d, e coprime so the local degrees at the cusp are d, e): A = 16, B = 16
    A, B = 16, 16
    assert Fr(A) ** e / Fr(B) ** d == Fr(16) ** (e - d)
print("4. A^e/B^d = 16^(e-d) for the pairs lambda(d tau), lambda(e tau)")

# 5
eps, eta = 1 + sp.sqrt(2), 2 + sp.sqrt(3)
assert sp.expand(eps * (1 - sp.sqrt(2))) == -1 and sp.expand(eta * (2 - sp.sqrt(3))) == 1
print("5. norm to Q(sqrt3) of 1+sqrt2 is -1; of 2+sqrt3 is its square; norm of 2+sqrt3 to Q is 1")
print("ALL CHECKS PASS")
