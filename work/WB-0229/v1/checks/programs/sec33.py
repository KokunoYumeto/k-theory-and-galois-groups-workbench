# M04 section 33: certificates at p = 29, 113, 163, Jacobi sums at 59, 227, the 163 period identities.
import sympy as sp
X = sp.symbols('X')
ok = []
def chk(n, c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ') + n)
P2 = lambda e: sp.Poly(e, X, modulus=2)
def Qpoly(p, g):
    h = (p-1)//2; n = 2*h; gi = pow(g, -1, p)
    phi = [1 if pow(gi, k, p) <= h else 0 for k in range(n)]
    return [phi[k] - phi[(k-1) % n] for k in range(h)]
E = lambda I: sum(X**j for j in I)
# orders
chk('29: 2^14 = -1, 2^4 = 16', pow(2,14,29) == 28 and pow(2,4,29) == 16)
chk('113: 3^56 = -1, 3^16 = 49', pow(3,56,113) == 112 and pow(3,16,113) == 49)
chk('163: 2^81 = -1, 2^54 = 104', pow(2,81,163) == 162 and pow(2,54,163) == 104)
chk('113: 3^12 = 2, 2^14 = -1, ord(2) = 28', pow(3,12,113) == 2 and pow(2,14,113) == 112 and sp.n_order(2,113) == 28)
for p, g in ((29,2),(113,3),(163,2)): chk('g = %d primitive mod %d' % (g,p), sp.n_order(g,p) == p-1)
Q = {p: Qpoly(p, g) for p, g in ((29,2),(113,3),(163,2))}
Q29 = -X + X**3 - X**4 + X**5 - X**7 + X**10 - X**11
Q113 = (-X**2 + X**5 - X**6 + X**13 - X**15 + X**16 - X**19 + X**21 - X**22 + X**23 - X**24 + X**26 - X**30 + X**37 - X**39
        + X**45 - X**47 + X**52 - X**53)
Ip = {2,4,9,13,16,18,20,25,27,31,35,42,44,49,52,54,57,67,70,73}
Im = {1,3,5,11,15,17,19,22,26,28,32,38,43,47,50,53,56,62,68,71,75}
Q163 = E(Ip) - E(Im)
for p, disp in ((29,Q29),(113,Q113),(163,Q163)):
    chk('Q_%d matches the definition' % p, sp.expand(sum(c*X**k for k, c in enumerate(Q[p])) - disp) == 0)
    chk('Q_%d(1) = -1' % p, disp.subs(X,1) == -1)
f = {29: X**3+X**2+1, 113: X**3+X**2+1, 163: X**2+X+1}
J = {29: {5,9,12},
     113: {10,11,12,13,18,19,21,23,24,25,26,29,34,35,37,40,45,48,52},
     163: {0,1,4,5,7,8,9,10,11,12,14,16,18,19,24,27,31,34,41,42,44,45,47,48,50,51,54,55,61,62,66,69,74,79,80}}
disp = {29: Q29, 113: Q113, 163: Q163}
for p in (29,113,163):
    h = (p-1)//2; F = P2(X**h + 1); Qb = P2(disp[p])
    chk('gcd(Q_%d, X^%d+1) = f mod 2' % (p,h), sp.gcd(Qb, F) == P2(f[p]))
    chk('certificate E_J Q = f mod (2, X^h+1) at %d' % p, (P2(E(J[p]))*Qb).rem(F) == P2(f[p]))
# integral certificates
lhs29 = sp.rem(sp.expand(Q29*X**2*(1+X**2+X**3+X**4)*(1+X**7)), X**14+1, X)
chk('Q29 X^2 (1+X^2+X^3+X^4)(1+X^7) = -2(1+2X^13) mod X^14+1', sp.expand(lhs29 + 2*(1+2*X**13)) == 0)
Ap = {1,5,7,12,14,21,22,23,26,28,29,35,36,37,42,43,47,49,50,51}; A2 = {3,17,24,39,45,48,52,53,55}
Am = {0,2,8,9,15,16,19,30,33,40,44,54}
A = E(Ap) + 2*E(A2) - E(Am)
r113 = sp.Poly(sp.rem(sp.expand(Q113*A), X**56+1, X), X)
coeffs = [r113.coeff_monomial(X**k) for k in range(56)]
chk('Q113 A = 2 mod (4, X^56+1)', coeffs[0] % 4 == 2 and all(c % 4 == 0 for c in coeffs[1:]))
chk('Q163 = 2(X+1) mod X^2-X+1', sp.expand(sp.rem(Q163, X**2-X+1, X) - 2*(X+1)) == 0)
chk('X^81+1 square-free mod 2', sp.gcd(P2(X**81+1), P2(sp.diff(X**81+1, X))).degree() == 0)
# e_p, signs at 113
def ep(p):
    d = sp.n_order(2, p); m = (p-1)//d; return m if d % 2 == 0 else m//2
chk('e_29 = e_163 = 1, e_113 = 4', (ep(29), ep(163), ep(113)) == (1,1,4))
chk('Q113 = 1+s^2+s^3 mod (2, s^4-1)', P2(Q113).rem(P2(X**4-1)) == P2(1+X**2+X**3))
chk('(1+s^2+s^3)(1+s+s^2) = 1 mod (2, s^4-1)', (P2(1+X**2+X**3)*P2(1+X+X**2)).rem(P2(X**4-1)) == P2(1))
# determinant valuations and cokernel killed by 2: integer det of Q on Z[s]/(s^h+1) and rank mod 2
def mat(p):
    h = (p-1)//2; q = Q[p]; M = sp.zeros(h, h)
    for j in range(h):          # column j = Q * s^j
        for i, c in enumerate(q):
            k = i + j
            if k >= h: M[k-h, j] -= c
            else: M[k, j] += c
    return M
for p, b in ((29,3),(113,3),(163,2)):
    M = mat(p); h = M.shape[0]
    A_ = [[int(M[i,j]) for j in range(h)] for i in range(h)]
    sign = 1; prev = 1
    for k in range(h-1):
        if A_[k][k] == 0:
            sw = next((i for i in range(k+1, h) if A_[i][k] != 0), None)
            if sw is None: A_[k][k] = 0; break
            A_[k], A_[sw] = A_[sw], A_[k]; sign = -sign
        for i in range(k+1, h):
            for j in range(k+1, h):
                A_[i][j] = (A_[i][j]*A_[k][k] - A_[i][k]*A_[k][j]) // prev
        prev = A_[k][k]
    d = sign*A_[h-1][h-1]
    v = sp.multiplicity(2, d) if d != 0 else None
    # rank mod 2 via GF(2) elimination
    rows = [[int(M[i,j]) % 2 for j in range(h)] for i in range(h)]
    r = 0
    for c in range(h):
        piv = next((i for i in range(r, h) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(h):
            if i != r and rows[i][c]: rows[i] = [x ^ y for x, y in zip(rows[i], rows[r])]
        r += 1
    chk('p=%d: det != 0, v2(det) = %d = h - rank_F2' % (p,b), d != 0 and v == b and h - r == b)
# Jacobi sums at 59 and 227 with chi(2) = zeta_p
for p in (29, 113):
    l = 2*p + 1
    chk('%d prime, 2 primitive mod %d' % (l,l), sp.isprime(l) and sp.n_order(2, l) == l-1 and pow(2,p,l) == l-1)
    ind = {pow(2,k,l): k for k in range(l-1)}
    n = [0]*p
    for x in range(2, l):
        u = x*(1-x) % l
        if u: n[ind[u] % p] += 1
    form = [2 + (lambda e: 0 if e == 0 else (1 if e == 1 else -1))(pow((1-pow(2,j+2,l)) % l, p, l)) +
            (lambda e: 0 if e == 0 else (1 if e == 1 else -1))(pow((1+pow(2,j+2,l)) % l, p, l)) for j in range(p)]
    chk('n_j formula at %d' % p, n == form)
    Z = sorted(j for j in range(p) if n[j] == 0); F4 = sorted(j for j in range(p) if n[j] == 4)
    chk('n_{p-2} = 1 and others in {0,2,4} at %d' % p, n[p-2] == 1 and all(n[j] in (0,2,4) for j in range(p) if j != p-2))
    if p == 29:
        chk('zero/four sets at 29', Z == [4,5,9,13,14,24,26] and F4 == [7,10,17,19,22,23,25])
    else:
        chk('zero/four sets at 113', Z == [0,9,15,16,17,21,24,28,38,46,56,57,59,62,70,73,75,77,80,82,96,97,98,101,102,107,108,110]
            and F4 == [3,5,20,25,33,35,42,43,44,45,49,55,58,61,68,69,72,78,79,83,86,87,90,91,95,99,103,105])
    # |J|^2 = l numerically
    import cmath
    z = cmath.exp(2j*cmath.pi/p)
    Jv = -sum(n[j]*z**j for j in range(p))
    chk('|J|^2 = %d' % l, abs(abs(Jv)**2 - l) < 1e-6)
    # r mod 2 as an element of F2[zeta]/(Phi_p), in the basis zeta^a, a = 1..p-1
    def red_mod2(exps):
        v = [0]*p
        for e in exps: v[e % p] ^= 1
        if v[0]:
            v[0] = 0
            for a in range(1, p): v[a] ^= 1
        return v
    rexps = [j+2 for j in Z] + [j+2 for j in F4]
    g = 2 if p == 29 else 3
    if p == 29:
        rb = red_mod2(rexps)
        t = red_mod2([e for e in range(p) if rb[e]] + [4*e for e in range(p) if rb[e]])   # r + s^2 r, s: zeta -> zeta^2
        beta = lambda a: red_mod2([a, -a])
        target = [0]*p
        for a in (2, 11, 12, 13):
            target = [x ^ y for x, y in zip(target, beta(a))]
        chk('theta_29((s-1)^2 delta) = beta_2+beta_11+beta_12+beta_13', t == target)
        # cyclic basis k: beta at 2^k
        ks = sorted(k for k in range(14) if any(pow(2,k,29) == a or pow(2,k,29) == 29-a for a in (2,11,12,13)))
        chk('A(s) = s + s^4 + s^7 + s^11', ks == [1,4,7,11])
        chk('A mod s^3+s^2+1 = s+1', P2(X+X**4+X**7+X**11).rem(P2(X**3+X**2+1)) == P2(X+1))
    else:
        rb = red_mod2(rexps)
        sq = red_mod2([2*e for e in range(p) if rb[e]])
        L = [x ^ y for x, y in zip(rb, sq)]
        # express L in the beta_k basis, beta_k = zeta^{3^k} + zeta^{-3^k}, k = 0..55
        Ik = []
        rem = L[:]
        for k in range(56):
            a = pow(3, k, 113)
            if rem[a]:
                Ik.append(k); rem[a] ^= 1; rem[113-a] ^= 1
        chk('L(delta) lies in M_113 (c-invariant, no remainder)', not any(rem))
        chk('support I at 113', Ik == [0,1,2,5,7,12,14,15,16,17,18,20,22,24,26,28,33,34,38,39,40,41,43,45,46,49,50,55])
        chk('sum over I of xi^k = 1+xi+xi^2', P2(E(Ik)).rem(P2(X**3+X**2+1)) == P2(1+X+X**2))
        chk('(xi-1)^2(1+xi+xi^2) = 1', (P2((X+1)**2*(1+X+X**2))).rem(P2(X**3+X**2+1)) == P2(1))
        chk('1 + xi^12 != 0', P2(1+X**12).rem(P2(X**3+X**2+1)) != P2(0))
# 163 periods
p = 163
H0 = sorted(set(pow(8, j, p) for j in range(200)))
chk('|H0| = 54, -1 in H0', len(H0) == 54 and 162 in H0)
chk('first 27 powers of 8', [pow(8,j,p) for j in range(27)] == [1,8,64,23,21,5,40,157,115,105,25,37,133,86,36,125,22,13,104,17,136,110,65,31,85,28,61])
chk('8^27 = -1', pow(8,27,p) == 162)
cos = [set((pow(2,i,p)*a) % p for a in H0) for i in range(3)]
def prodcoeffs(Si, Sj):
    c = [0]*p
    for a in Si:
        for b in Sj: c[(a+b) % p] += 1
    return (c[0], c[min(cos[0])], c[min(cos[1])], c[min(cos[2])]), all(len(set(c[t] for t in cos[i])) == 1 for i in range(3))
chk('period table coefficients', [prodcoeffs(cos[0],cos[0])[0], prodcoeffs(cos[1],cos[1])[0], prodcoeffs(cos[0],cos[1])[0]] == [(54,20,17,16),(54,16,20,17),(0,17,16,21)]
    and all(prodcoeffs(a,b)[1] for a, b in ((cos[0],cos[0]),(cos[1],cos[1]),(cos[0],cos[1]))))
c = [0]*p; c[0] = 1
for j in range(27):
    e = pow(8, j, p); c = [c[(t-e) % p] + c[(t+e) % p] for t in range(p)]
vals = (c[0], c[min(cos[0])], c[min(cos[1])], c[min(cos[2])])
chk('product certificate (823364, 823427, 823413, 823426)', vals == (823364, 823427, 823413, 823426) and all(len(set(c[t] for t in cos[i])) == 1 for i in range(3)))
chk('823364 + 54(...) = 2^27', 823364 + 54*(823427+823413+823426) == 2**27)
import cmath
z = cmath.exp(2j*cmath.pi/p)
th = [sum(z**a for a in cos[i]) for i in range(3)]
lhs = 1
for j in range(27): lhs *= z**pow(8,j,p) + z**(-pow(8,j,p))
chk('prod = -62 + th0 - 13 th1 (numeric)', abs(lhs - (-62 + th[0] - 13*th[1])) < 1e-8)
chk('prod = -(5+th1)^2 (numeric)', abs(lhs + (5+th[1])**2) < 1e-8)
print('ALL PASS' if all(ok) else 'SOME FAIL', len(ok))
