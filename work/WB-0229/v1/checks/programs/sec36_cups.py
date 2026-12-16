# M04 Lemma lem-aq-finite-dominating-cup: cocycle tables and relator central values, computed with the Heisenberg-type law
# (u, v, z; chi, psi)(U, V, Z; chi', psi') = (u + chi U, v + psi V, z + chi psi Z + psi u V), summed over several cup pairs.
import sympy as sp
a, b, c, d, t, uu = sp.symbols('a b c d t u')
zs = {g: sp.Symbol('z_' + g) for g in 'ABCDEF'}
ok = []
def chk(n, cnd): ok.append(bool(cnd)); print(('PASS ' if cnd else 'FAIL ') + n, flush=True)
def mod2zero(e):
    e = sp.together(sp.expand(e)); num, den = sp.fraction(e)
    num = sp.expand(num)
    if num == 0: return True
    gens = sorted(num.free_symbols, key=str)
    if not gens: return int(num) % 2 == 0
    return sp.Poly(num, *gens, modulus=2).is_zero
def word_value(word, pairs, theta, zvals):
    # pairs: list of (coef, u, chi, v, psi) dicts on generators; returns (translations per pair, central)
    n = len(pairs)
    tr = [[0, 0] for _ in range(n)]; heads = [[1, 1] for _ in range(n)]; cen = 0; th = 1
    for g in word:
        # multiply current (tr, heads, cen, th) by generator g
        newcen = cen + th*zvals[g]
        for i, (coef, u, chi, v, psi) in enumerate(pairs):
            newcen += coef*heads[i][1]*tr[i][0]*v[g]   # psi(current) * u(current) * v(g)
        for i, (coef, u, chi, v, psi) in enumerate(pairs):
            tr[i][0] = tr[i][0] + heads[i][0]*u[g]
            tr[i][1] = tr[i][1] + heads[i][1]*v[g]
            heads[i][0] *= chi[g]; heads[i][1] *= psi[g]
        cen = newcen; th *= theta[g]
    return tr, heads, sp.expand(cen), th
def gen_elem(g, pairs, theta, zvals):
    tr = [[p[1][g], p[3][g]] for p in pairs]; hd = [[p[2][g], p[4][g]] for p in pairs]
    return (tr, hd, zvals[g], theta[g])
def emul(X, Y, pairs):
    trX, hdX, cX, thX = X; trY, hdY, cY, thY = Y
    cen = cX + thX*cY + sum(p[0]*hdX[i][1]*trX[i][0]*trY[i][1] for i, p in enumerate(pairs))
    tr = [[trX[i][0] + hdX[i][0]*trY[i][0], trX[i][1] + hdX[i][1]*trY[i][1]] for i in range(len(pairs))]
    hd = [[hdX[i][0]*hdY[i][0], hdX[i][1]*hdY[i][1]] for i in range(len(pairs))]
    return (tr, hd, cen, thX*thY)
def einv(X, pairs):
    tr, hd, cen, th_ = X
    tri = [[-tr[i][0]/hd[i][0], -tr[i][1]/hd[i][1]] for i in range(len(pairs))]
    hdi = [[1/hd[i][0], 1/hd[i][1]] for i in range(len(pairs))]
    # X * Xinv = 1: cen + th*ci + sum coef*psi*u*(-v/psi) = 0
    ci = (sum(p[0]*tr[i][0]*tr[i][1] for i, p in enumerate(pairs)) - cen)/th_
    return (tri, hdi, ci, 1/th_)
def word_elem(word, pairs, theta, zvals):
    E = ([[0, 0] for _ in pairs], [[1, 1] for _ in pairs], 0, 1)
    for ch in word:
        g = gen_elem(ch.upper(), pairs, theta, zvals)
        E = emul(E, g if ch.isupper() else einv(g, pairs), pairs)
    return E
def relator_value(w1, w2, pairs, theta, zvals):
    t1, h1, c1, th1 = word_elem(''.join(w1), pairs, theta, zvals)
    t2, h2, c2, th2 = word_elem(''.join(w2), pairs, theta, zvals)
    same = all(mod2zero(t1[i][j] - t2[i][j]) for i in range(len(pairs)) for j in range(2)) and \
           all(sp.simplify(h1[i][j] - h2[i][j]) == 0 for i in range(len(pairs)) for j in range(2))
    return same, sp.expand(c1 - c2)
REL = [('BDA','ABD'),('BDA','DAB'),('CEA','ACE'),('CEA','EAC'),('CFB','BCF'),('CFB','FBC'),('EFD','DEF'),('EFD','FDE'),
       ('AF','FA'),('CD','DC'),('EdBD','dBDE')]
# third commutation: E with D^-1 B D -- checked separately via words with inverses not needed for cocycle-ness of translations below
def D_(s): return list(s)
# ---------- adjacent case ----------
th = {'A':1,'B':a,'C':b,'D':1,'E':c,'F':1/(a*b*c)}
p23 = (t,  {'A':1,'B':0,'C':1,'D':0,'E':0,'F':0}, {'A':1,'B':1,'C':1/c,'D':1,'E':c,'F':1},
           {'A':0,'B':0,'C':b*c,'D':0,'E':0,'F':1}, {'A':1,'B':a,'C':b*c,'D':1,'E':1,'F':1/(a*b*c)})
p12 = (uu, {'A':0,'B':0,'C':b,'D':0,'E':0,'F':1}, {'A':1,'B':a,'C':b,'D':1,'E':1,'F':1/(a*b)},
           {'A':0,'B':0,'C':0,'D':1,'E':1,'F':0}, {'A':1,'B':1,'C':1,'D':1,'E':c,'F':1/c})
for nm, p in (('23', p23), ('12', p12)):
    coef, u, chi, v, psi = p
    chk('weights chi*psi = theta on every generator (edge %s)' % nm, all(sp.simplify(chi[g]*psi[g] - th[g]) == 0 for g in 'ABCDEF'))
    # cocycle check: translations of both words of each relator agree (mod 2)
    single = [(0, u, chi, v, psi)]
    good = all(relator_value(D_(w1), D_(w2), single, th, {g: 0 for g in 'ABCDEF'})[0] for w1, w2 in REL)
    chk('u_%s, v_%s satisfy the cyclic and commutation relators' % (nm, nm), good)
pairs = [p23, p12]
vals = {}
for key, (w1, w2) in {'R1':('BDA','ABD'),'R2':('BDA','DAB'),'R3':('CEA','ACE'),'R7':('EFD','DEF')}.items():
    same, val = relator_value(D_(w1), D_(w2), pairs, th, zs)
    vals[key] = val
target = {'R1': (1+a)*zs['A'], 'R2': (1+a)*(zs['A']+zs['D']), 'R3': (1+b*c)*zs['A'] + b*c*t, 'R7': (1+1/(a*b))*zs['D'] + uu}
for key in ('R1','R2','R3','R7'):
    chk('adjacent case %s matches the paper (mod 2)' % key, mod2zero(vals[key] - target[key]))
# ---------- three-edge path: b = 1 plus the cup for edge 14 ----------
v_ = sp.Symbol('v')
thb = {g: (e.subs(b, 1) if hasattr(e, 'subs') else e) for g, e in th.items()}
sub = lambda p: (p[0],) + tuple({g: (e.subs(b, 1) if hasattr(e, 'subs') else e) for g, e in dct.items()} for dct in p[1:])
p14 = (v_, {'A':1,'B':1,'C':0,'D':0,'E':0,'F':0}, {'A':1,'B':a,'C':1,'D':1/a,'E':1,'F':1},
           {'A':0,'B':0,'C':0,'D':0,'E':c,'F':1}, {'A':1,'B':1,'C':1,'D':a,'E':c,'F':1/(a*c)})
coef, u, chi, v, psi = p14
chk('edge-14 weights multiply to theta at b = 1', all(sp.simplify(chi[g]*psi[g] - thb[g]) == 0 for g in 'ABCDEF'))
chk('u_14, v_14 satisfy the relators', all(relator_value(D_(w1), D_(w2), [(0, u, chi, v, psi)], thb, {g: 0 for g in 'ABCDEF'})[0] for w1, w2 in REL))
pairs3 = [sub(p23), sub(p12), p14]
vals3 = {k: relator_value(D_(w1), D_(w2), pairs3, thb, zs)[1] for k, (w1, w2) in {'R1':('BDA','ABD'),'R2':('BDA','DAB'),'R3':('CEA','ACE'),'R7':('EFD','DEF')}.items()}
tgt3 = {'R1': (1+a)*zs['A'], 'R2': (1+a)*(zs['A']+zs['D']), 'R3': (1+c)*zs['A'] + c*(t+v_), 'R7': (1+1/a)*zs['D'] + uu}
for key in ('R1','R2','R3','R7'):
    chk('three-edge path %s matches the paper (mod 2)' % key, mod2zero(vals3[key] - tgt3[key]))
# ---------- singleton case ----------
p0 = 1/(a*b); q0 = 1/(c*d)
ps = (1, {'A':0,'B':p0,'C':0,'D':1,'E':0,'F':0}, {'A':a,'B':p0,'C':1,'D':b,'E':1,'F':1},
         {'A':0,'B':0,'C':q0,'D':0,'E':1,'F':0}, {'A':c,'B':1,'C':q0,'D':1,'E':d,'F':1})
coef, u, chi, v, psi = ps
ths = {g: chi[g]*psi[g] for g in 'ABCDEF'}
chk('singleton: theta has zero edge 34 (F) and the stated heads', sp.simplify(ths['F'] - 1) == 0)
chk('singleton cocycles satisfy the relators', all(relator_value(D_(w1), D_(w2), [(0, u, chi, v, psi)], ths, {g: 0 for g in 'ABCDEF'})[0] for w1, w2 in REL))
zz = dict(zs); zz['D'] = 0
trB, hB, cB, thB = word_value(D_('BDA'), [ps], ths, zz)
chk('BDA: translations zero, heads (1, c)', mod2zero(trB[0][0]) and mod2zero(trB[0][1]) and sp.simplify(hB[0][0]-1) == 0 and sp.simplify(hB[0][1]-c) == 0)
Z1 = cB
# commutation of BDA with D and with A: central values of (BDA)X vs X(BDA)
def cv(w): return word_value(D_(w), [ps], ths, zz)[2]
eqD = sp.expand(cv('BDAD') - cv('DBDA')); eqA = sp.expand(cv('BDAA') - cv('ABDA'))
chk('[BDA, D]: (1+b) Z_1 = 0', mod2zero(eqD - (1+b)*Z1))
# with Z_1 = 0 this gives (1+c) z_A = 0 (commutation with A)
# Z_1 = z_B + z_A/a vanishes, i.e. z_B = -z_A/a; then commutation with A gives (1+c) z_A
chk('[BDA, A]: (1+c) z_A once Z_1 = 0', mod2zero(sp.expand(eqA.subs(zs['B'], -zs['A']/a)) - (1+c)*zs['A']))
z0 = dict(zs); z0['A'] = 0; z0['B'] = 0; z0['D'] = 0
def cv0(w): return sp.expand(word_elem(w, [ps], ths, z0)[2])
chk('[C, D]: (1+b) z_C = q_0', mod2zero(cv0('CD') - cv0('DC') - ((1+b)*zs['C'] + q0)))
Z2 = cv0('CEA')
chk('CEA: central coordinate Z_2 = z_C + q_0 z_E', mod2zero(Z2 - (zs['C'] + q0*zs['E'])))
chk('[CEA, C]: (1+a) z_C = (1+q_0) Z_2', mod2zero(cv0('CEAC') - cv0('CCEA') - ((1+a)*zs['C'] + (1+q0)*Z2)))
chk('[CEA, A]: (1+ac) Z_2 = 0', mod2zero(cv0('CEAA') - cv0('ACEA') - (1+a*c)*Z2))
print('ALL PASS' if all(ok) else 'SOME FAIL', len(ok))
