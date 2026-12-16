# M04 section 36 checks: free maps on P_4, pentagon commutator table, the diagonal polynomial B(T) over k = F_{2^162},
# and the relator central values of the adjacent-edge cup calculation.
import sympy as sp
ok = []
def chk(n, c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ') + n, flush=True)
# ---------- free group words ----------
def red(w):
    out = []
    for g in w:
        if out and out[-1][0] == g[0] and out[-1][1] == -g[1]: out.pop()
        else: out.append(g)
    return out
def inv(w): return [(g, -e) for g, e in reversed(w)]
def mul(*ws):
    r = []
    for w in ws: r = red(r + w)
    return r
x = [('x',1)]; y = [('y',1)]; X_ = inv(x); Y_ = inv(y)
def img(w, m):  # m: generator -> word
    r = []
    for g, e in w: r = mul(r, m[g] if e == 1 else inv(m[g]))
    return r
G = ['A','B','C','D','E','F']   # A12 A13 A14 A23 A24 A34
idx = {'A':(1,2),'B':(1,3),'C':(1,4),'D':(2,3),'E':(2,4),'F':(3,4)}
name = {v:k for k, v in idx.items()}
def gw(s): return [(c,1) for c in s]
rels = []
for (i,j,k) in ((1,2,3),(1,2,4),(1,3,4),(2,3,4)):
    ij, ik, jk = name[(i,j)], name[(i,k)], name[(j,k)]
    w1 = gw(ij+ik+jk); w2 = gw(ik+jk+ij); w3 = gw(jk+ij+ik)
    rels += [mul(w1, inv(w2)), mul(w1, inv(w3))]
comm = lambda a, b: mul(a, b, inv(a), inv(b))
rels += [comm(gw('A'), gw('F')), comm(gw('C'), gw('D')), comm(gw('E'), mul(inv(gw('D')), gw('B'), gw('D')))]
# the five maps of eq-aq-finite-five-free-quotients
xy_ = mul(X_, Y_)
maps = {1: {'A':[],'B':[],'C':[],'D':x,'E':xy_,'F':y},
        2: {'A':[],'B':x,'C':xy_,'D':[],'E':[],'F':y},
        3: {'A':x,'B':[],'C':xy_,'D':[],'E':y,'F':[]},
        4: {'A':x,'B':xy_,'C':[],'D':y,'E':[],'F':[]},
        5: {'A':x,'B':xy_,'C':y,'D':y,'E':mul(Y_,X_),'F':x}}
for i, m in maps.items():
    chk('pi_%d is a homomorphism (all 11 relators -> 1)' % i, all(img(r, m) == [] for r in rels))
# folding map eq-aq-finite-folding-map in X, Y
Xw = [('X',1)]; Yw = [('Y',1)]; Zw = inv(mul(Xw, Yw))
fold = {'A':Xw,'F':Xw,'B':Yw,'C':Zw,'D':Zw,'E':mul(inv(Zw), Yw, Zw)}
chk('folding map is a homomorphism', all(img(r, fold) == [] for r in rels))
# pentagon commutator table: pairs (D,F),(AB,EF),(A,D),(A,DE),(BD,F)
pairs = [(gw('D'),gw('F')), (gw('AB'),gw('EF')), (gw('A'),gw('D')), (gw('A'),gw('DE')), (gw('B')+gw('D'),gw('F'))]
table = {1:[1,0,0,0,1], 2:[0,1,0,0,1], 3:[0,1,0,1,0], 4:[0,0,1,1,0], 5:[1,0,1,0,0]}
def kind(u, v):
    if comm(u, v) == []: return 0
    if (u, v) in ((x, y), (y, x)): return 1
    return None
res = {i: [kind(img(U, m), img(V, m)) for U, V in pairs] for i, m in maps.items()}
chk('pentagon commutator table', res == table)
print('   images:', {i: [(img(U,m), img(V,m)) for U,V in pairs] for i,m in maps.items() if res[i] != table[i]})
# ---------- the field k = F_2[z]/(Phi_163) ----------
P = 163; DEG = 162
PHI = (1 << 163) - 1   # 1 + X + ... + X^162
def kred(a):
    # reduce mod Phi: X^162 = 1 + X + ... + X^161
    while a.bit_length() > DEG:
        top = a.bit_length() - 1
        a ^= PHI << (top - DEG)
    return a
def kmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return kred(r)
def kpow(a, n):
    r = 1
    while n:
        if n & 1: r = kmul(r, a)
        a = kmul(a, a); n >>= 1
    return r
def kinv(a): return kpow(a, (1 << DEG) - 2)
z = 2  # zeta = X
chk('zeta has order 163 in k', kpow(z, 163) == 1 and z != 1)
# xi in F_8: an element of order 7 with xi^3 + xi + 1 = 0
e7 = ((1 << DEG) - 1) // 7
xi = None
for cand in range(3, 400):
    t = kpow(cand, e7)
    if t != 1:
        for tt in (t, kmul(t,t), kpow(t,4), kpow(t,3), kpow(t,5), kpow(t,6)):
            if kmul(kmul(tt,tt),tt) ^ tt ^ 1 == 0: xi = tt; break
    if xi: break
chk('xi with xi^3 + xi + 1 = 0 found', xi is not None)
def c0(u):
    u %= P
    if u == 0: return 0
    j = next(j for j in range(DEG) if pow(2, j, P) == u)
    return kpow(xi, pow(2, j % 3))
chk('c0(-u) = c0(u)', all(c0(-u) == c0(u) for u in range(1, P)))
chk('c0(2u) = c0(u)^2', all(c0(2*u) == kmul(c0(u), c0(u)) for u in range(1, P)))
# B(zeta^u) = c0(2u)/(zeta^u + 1)^2, B(1) = 0; recover coefficients b_k by inverse DFT (163 = 1 in char 2)
Bv = [0]*P
zp = [kpow(z, u) for u in range(P)]
for u in range(1, P):
    d = zp[u] ^ 1
    Bv[u] = kmul(c0(2*u), kinv(kmul(d, d)))
b = []
for kk in range(P):
    s = 0
    for u in range(P):
        if Bv[u]: s ^= kmul(Bv[u], zp[(-u*kk) % P])
    b.append(s)
chk('all b_k lie in F_2', all(v in (0, 1) for v in b))
supp = [kk for kk in range(P) if b[kk] == 1]
print('   support of B:', len(supp), 'terms; first:', supp[:12])
chk('B has a coefficient outside {0,161}', any(kk not in (0, 161) for kk in supp))
chk('B(1) = 0 (even support size)', len(supp) % 2 == 0)
# re-evaluate B at zeta and compare
Bz = 0
for kk in supp: Bz ^= zp[kk % P]
chk('B(zeta) = xi^2/(zeta-1)^2', Bz == kmul(kmul(xi, xi), kinv(kmul(zp[1]^1, zp[1]^1))))
print('ALL PASS' if all(ok) else 'SOME FAIL', len(ok))
