# M04 section 32: reflex operator identities for primes 5 <= p < 400.
from fractions import Fraction as Fr
import sympy as sp
def primroot(p):
    return sp.primitive_root(p)
bad = []
X = sp.symbols('X')
for p in sp.primerange(5, 400):
    h = (p-1)//2; g = primroot(p); n = 2*h
    ginv = pow(g, -1, p)
    phi = [1 if pow(ginv, k, p) <= h else 0 for k in range(n)]
    Q = [phi[k] - phi[(k-1) % n] for k in range(h)]
    # group ring Z[C_n], element s^k <-> index k; [a] = s^{log_g a}
    log = {pow(g, k, p): k for k in range(n)}
    Phi = [0]*n
    for a in range(1, h+1): Phi[log[pow(a, -1, p)]] += 1
    def mul(A, B):
        C = [0]*n
        for i, x in enumerate(A):
            if x:
                for j, y in enumerate(B):
                    if y: C[(i+j) % n] += x*y
        return C
    sm1 = [0]*n; sm1[1] += 1; sm1[0] -= 1
    cm1 = [0]*n; cm1[h] += 1; cm1[0] -= 1
    Qfull = Q + [0]*h
    lhs = mul(sm1, Phi); rhs = mul(cm1, Qfull)
    if lhs != rhs: bad.append((p, 'reflex identity'))
    if sum(Q) not in (1, -1): bad.append((p, 'Q(1)'))
    # ([2]-2) Theta = Phi* - N  in Q[C_n]
    Theta = [Fr(0)]*n
    for a in range(1, p): Theta[log[pow(a, -1, p)]] += Fr(a, p)
    two = [0]*n; two[log[2]] += 1; two[0] -= 2
    lhs2 = [Fr(0)]*n
    for i, x in enumerate(two):
        if x:
            for j, y in enumerate(Theta): lhs2[(i+j) % n] += x*y
    if lhs2 != [Fr(Phi[k]) - 1 for k in range(n)]: bad.append((p, '([2]-2)Theta'))
    # unit test: gcd(Qbar, X^h+1) = 1 over F2  <=>  gcd(Qbar, X^m - 1) = 1, h = 2^v m
    Qp = sp.Poly(sum(c*X**k for k, c in enumerate(Q)), X, modulus=2)
    m = h
    while m % 2 == 0: m //= 2
    t1 = sp.gcd(Qp, sp.Poly(X**h + 1, X, modulus=2)).degree() == 0
    t2 = sp.gcd(Qp, sp.Poly(X**m - 1, X, modulus=2)).degree() == 0
    if t1 != t2: bad.append((p, 'unit test forms differ'))
    if (p-1) & (p-2) == 0 and not t1: bad.append((p, 'Fermat prime fails'))
    # sum of residues of the CM type: h(h+1)/2 = -1/8 mod p
    if (h*(h+1)//2 - (-pow(8, -1, p))) % p: bad.append((p, 'residue sum'))
    if p == 5 and Q != [0, -1]: bad.append((p, 'Q_5 = -s'))
print('primes checked:', len(list(sp.primerange(5, 400))), 'failures:', bad)
# derivative identity and iota(Theta) v1 at p = 7, 11, 13
num_ok = []
for p in (7, 11, 13):
    z = sp.exp(2*sp.pi*sp.I/p)
    s1 = sum(a*z**a for a in range(1, p))
    ok1 = abs(sp.N(s1 - p/(z-1), 30)) < 1e-20
    it = sum(sp.Rational(a, p)*(z**a - z**(-a)) for a in range(1, p))
    ok2 = abs(sp.N(it - (z+1)/(z-1), 30)) < 1e-20
    print(p, 'sum a z^a = p/(z-1):', ok1, ' iota(Theta)v1 = (z+1)/(z-1):', ok2)
    num_ok += [ok1, ok2]
# e_p and torsion of T_p: count orbits; Tor(T_p) = C_2^{e_p}
for p in sp.primerange(5, 60):
    d = sp.n_order(2, p); mp = (p-1)//d
    e = mp if d % 2 == 0 else mp//2
    # check: c = -1 acts on orbits of x2 on (Z/p)^x; self-conjugate orbits iff -1 in <2> iff d even
    orbits = set(frozenset(a*pow(2, k, p) % p for k in range(d)) for a in range(1, p))
    selfc = sum(1 for o in orbits if frozenset((-a) % p for a in o) == o)
    pairs = (len(orbits) - selfc)//2
    assert selfc + pairs == e, p
print('e_p formula agrees with the orbit count for p < 60')
print('ALL PASS' if not bad and all(num_ok) else 'SOME FAIL')
