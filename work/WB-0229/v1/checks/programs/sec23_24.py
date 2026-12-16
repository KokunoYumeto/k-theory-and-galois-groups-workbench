# Checks of explicit claims in M04 sections 23-24 (L7153-8303).
import sympy as sp
from itertools import product
ok = []
def chk(name, cond):
    ok.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
def mm(A, B, n):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) % n for j in range(2)) for i in range(2))
def red(A, n): return tuple(tuple(x % n for x in r) for r in A)
def inv(A, n):
    (a,b),(c,d) = A; return red(((d,-b),(-c,a)), n)  # det 1
def comm(A, B, n): return mm(mm(mm(A,B,n),inv(A,n),n),inv(B,n),n)
def gen(gens, n):
    I = red(((1,0),(0,1)), n); seen = {I}; fr = [I]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mm(x,g,n)
                if y not in seen: seen.add(y); nf.append(y)
        fr = nf
    return seen
U = ((1,1),(0,1)); L = ((1,0),(-1,1)); S = ((0,1),(-1,0)); R = ((0,-1),(1,-1))
chk('S = ULU', mm(mm(U,L,100),U,100) == red(S,100))
chk('R = -UL', red(tuple(tuple(-x for x in r) for r in mm(U,L,100)),100) == red(R,100))
# mod 16: [U^2, L^2] = C0 = [[13,8],[8,5]], C0^2 = 9I, C0^4 = I, central, derived subgroup = <C0>
U2 = mm(U,U,16); L2 = mm(L,L,16)
C0 = comm(U2, L2, 16)
chk('[U^2,L^2] = [[13,8],[8,5]] mod 16', C0 == ((13,8),(8,5)))
chk('C0^2 = 9I mod 16', mm(C0,C0,16) == ((9,0),(0,9)))
chk('C0^4 = I mod 16', mm(mm(C0,C0,16),mm(C0,C0,16),16) == ((1,0),(0,1)))
chk('C0 commutes with U^2, L^2', mm(C0,U2,16)==mm(U2,C0,16) and mm(C0,L2,16)==mm(L2,C0,16))
Gp = gen([U2, L2], 16)
D = gen([comm(a,b,16) for a in Gp for b in Gp], 16)
chk('derived subgroup of <U^2,L^2> mod 16 is <C0> (order 4)', D == gen([C0],16) and len(D) == 4)
# SL2(F3)
G3 = gen([red(U,3), red(L,3)], 3)
chk('|SL2(F3)| = 24', len(G3) == 24)
D3 = gen([comm(a,b,3) for a in G3 for b in G3], 3)
chk('derived subgroup has order 8', len(D3) == 8)
Sq = red(S,3); USU = mm(mm(red(U,3),Sq,3),inv(red(U,3),3),3)
chk('derived subgroup = <S, USU^-1>', D3 == gen([Sq, USU],3))
chk('S^2 = USU^-1^2 = -I', mm(Sq,Sq,3) == ((2,0),(0,2)) and mm(USU,USU,3) == ((2,0),(0,2)))
# abelianization label: l(U)=l(L)=1 means U and L have the same image in G/D3 (order 3); R = -UL: l(R) = 2
def coset(x): return frozenset(mm(x,d,3) for d in D3)
cU, cL, cR = coset(red(U,3)), coset(red(L,3)), coset(red(R,3))
cUU = coset(mm(red(U,3),red(U,3),3))
chk('l(L) = l(U)', cU == cL)
chk('l(R) = 2 = l(U^2)', cR == cUU)
cent = {x for x in G3 if mm(x,red(R,3),3) == mm(red(R,3),x,3)}
Rp = [((1,0),(0,1)), red(R,3), mm(red(R,3),red(R,3),3)]
chk('centralizer of R = {+-R^j}', cent == set(Rp) | {red(tuple(tuple(-v for v in r) for r in x),3) for x in Rp})
# J = diag(-1,1) over F3: J U J^-1 = U^2, J S J^-1 = -S
J = ((2,0),(0,1))
Jinv = J  # J = diag(2,1) over F3 has J^2 = I (det J = -1, so the det-1 inverse formula of inv() does not apply)
chk('J^2 = I (F3)', mm(J,J,3) == ((1,0),(0,1)))
chk('JUJ^-1 = U^2 (F3)', mm(mm(J,red(U,3),3),Jinv,3) == mm(red(U,3),red(U,3),3))
chk('JSJ^-1 = -S (F3)', mm(mm(J,Sq,3),Jinv,3) == red(((0,-1),(1,0)),3))
# Lemma finite frame interchange (mod 8)
X = red(mm(U,U,8),8); Y = red(mm(L,L,8),8); R8 = red(R,8); Z0 = ((7,0),(0,7)); C08 = ((5,0),(0,5))
chk('[X,Y] = 5I mod 8', comm(X,Y,8) == C08)
N0 = gen([X,Y,Z0],8); P = gen([X,R8],8)
chk('|N0| = 64', len(N0) == 64)
chk('|P| = 192', len(P) == 192)
chk('R X R^-1 = Y', mm(mm(R8,X,8),inv(R8,8),8) == Y)
chk('R Y R^-1 = Z0 (XY)^-1', mm(mm(R8,Y,8),inv(R8,8),8) == mm(Z0, inv(mm(X,Y,8),8),8))
chk('Z0 = (R Y R^-1) X Y', Z0 == mm(mm(mm(mm(R8,Y,8),inv(R8,8),8),X,8),Y,8))
# kappa: X -> -S, R -> U (F3); check it is a well-defined homomorphism by BFS on pairs
mS = red(((0,-1),(1,0)),3); U3 = red(U,3)
I8 = ((1,0),(0,1)); I3 = ((1,0),(0,1))
img = {I8: I3}; fr = [I8]; consistent = True
while fr:
    nf = []
    for x in fr:
        for g, h in ((X, mS), (R8, U3)):
            y = mm(x,g,8); z = mm(img[x],h,3)
            if y in img:
                if img[y] != z: consistent = False
            else:
                img[y] = z; nf.append(y)
    fr = nf
chk('kappa well defined on P', consistent and len(img) == 192)
chk('kappa(5I) = -I', img.get(C08) == ((2,0),(0,2)))
ker = [x for x in img if img[x] == I3]
chk('kappa onto SL2(F3), kernel order 8', len(set(img.values())) == 24 and len(ker) == 8)
i0 = mS; t0 = U3; j0 = mm(mm(t0,i0,3),inv(t0,3),3)
chk('j0 = [[1,1],[1,2]]', j0 == ((1,1),(1,2)))
chk('i0^2 = j0^2 = [i0,j0] = -I', mm(i0,i0,3) == ((2,0),(0,2)) == mm(j0,j0,3) == comm(i0,j0,3))
chk('t0 j0 t0^-1 = i0 j0', mm(mm(t0,j0,3),inv(t0,3),3) == mm(i0,j0,3))
# Order-five: transvections, C, C^5, char poly
Jm = sp.zeros(4,4)
for i in range(3): Jm[i,i+1] = 1; Jm[i+1,i] = -1
chk('det J = 1', Jm.det() == 1)
e = [sp.Matrix([1 if k == i else 0 for k in range(4)]) for i in range(4)]
t = [sp.eye(4) + e[i]*e[i].T*Jm for i in range(4)]
Cm = t[0]*t[1]*t[2]*t[3]
chk('C = t1 t2 t3 t4 = displayed matrix', Cm == sp.Matrix([[0,0,0,1],[-1,0,0,1],[0,-1,0,1],[0,0,-1,1]]))
chk('C^5 = -I', Cm**5 == -sp.eye(4))
Xs = sp.symbols('X')
chk('charpoly C = X^4-X^3+X^2-X+1', sp.expand((Xs*sp.eye(4)-Cm).det() - (Xs**4-Xs**3+Xs**2-Xs+1)) == 0)
chk('braid relations', all(t[i]*t[i+1]*t[i] == t[i+1]*t[i]*t[i+1] for i in range(3)) and all(t[i]*t[j] == t[j]*t[i] for i in range(4) for j in range(4) if abs(i-j) > 1))
chk('t_i symplectic', all(ti.T*Jm*ti == Jm for ti in t))
v = sp.Matrix(sp.symbols('v0:4')); w = sp.Matrix(sp.symbols('w0:4'))
tv = sp.eye(4) + v*v.T*Jm; tw = sp.eye(4) + w*w.T*Jm; c = (v.T*Jm*w)[0]
chk('transvection commutator identity', sp.expand(tv*tw - tw*tv - c*(v*w.T + w*v.T)*Jm) == sp.zeros(4,4))
chk('transvection braid identity', sp.expand(tv*tw*tv - tw*tv*tw - (1-c**2)*(v*v.T - w*w.T)*Jm) == sp.zeros(4,4))
chk('cyclic basis e1,Ce1,C^2e1,C^3e1 = e1,-e2,e3,-e4', [Cm**k*e[0] for k in range(4)] == [e[0],-e[1],e[2],-e[3]])
# Riemann-Hurwitz for Y^2 = X^5 - 1 over t = X^5
chk('genus 2', sp.Rational(10)*(-2 + sp.Rational(4,5) + sp.Rational(1,2) + sp.Rational(9,10)) == 2)
# E3, E4 explicit numbers
x = sp.symbols('x')
E3 = x**3 + 1
psi3_E3 = sp.expand(3*x**4 + 6*0*x**2 + 12*1*x - 0)  # y^2 = x^3 + a x + b: psi3 = 3x^4+6ax^2+12bx-a^2
chk('E3 3-division 3X(X^3+4)', sp.expand(psi3_E3 - 3*x*(x**3+4)) == 0)
chk('E3 other 3-torsion ordinates: y^2 = -3', sp.simplify((x**3+1).subs(x**3, -4)) == -3)
dbl = (x**4 - 8*x)/(4*(x**3+1))   # x(2P) on y^2 = x^3 + 1
for xv in (-1+sp.sqrt(3), -1-sp.sqrt(3)):
    chk('x(2P) = -1 at x = %s' % xv, sp.simplify(dbl.subs(x, xv) + 1) == 0)
vv = (2+sp.sqrt(3))**sp.Rational(1,4); al = 3**sp.Rational(1,4)
om = sp.exp(2*sp.pi*sp.I/3); z24 = sp.exp(2*sp.pi*sp.I/24); z48 = sp.exp(2*sp.pi*sp.I/48)
chk('sqrt3-1+w = z24^5 sqrt3 v^-2', abs(sp.N(sp.sqrt(3)-1+om - z24**5*sp.sqrt(3)/vv**2, 30)) < 1e-25)
chk('-sqrt3-1+w = z24^11 sqrt3 v^2', abs(sp.N(-sp.sqrt(3)-1+om - z24**11*sp.sqrt(3)*vv**2, 30)) < 1e-25)
chk('(z48^5 alpha/v)^2 = sqrt3-1+w', abs(sp.N((z48**5*al/vv)**2 - (sp.sqrt(3)-1+om), 30)) < 1e-25)
chk('v^2 = (sqrt6+sqrt2)/2', sp.simplify(sp.sqrtdenest(sp.sqrt(2+sp.sqrt(3))) - (sp.sqrt(6)+sp.sqrt(2))/2) == 0)
x2 = 1 + 2*sp.sqrt(3)/3
chk('E4 3-division 3x^4-6x^2-1 vanishes at x^2 = 1+2sqrt3/3', sp.simplify(3*x2**2 - 6*x2 - 1) == 0)
y4 = sp.expand(x2*(x2-1)**2)   # y^4 = x^2 (x^2-1)^2
chk('y^4 = (4/9) sqrt3 (2+sqrt3)', sp.simplify(y4 - sp.Rational(4,9)*sp.sqrt(3)*(2+sp.sqrt(3))) == 0)
chk('z^4 = sqrt3 for z = y/(sqrt(2/3) v)', sp.simplify(y4/((sp.Rational(2,3))**2*(2+sp.sqrt(3))) - sp.sqrt(3)) == 0)
# Gaussian two-division: valuations v(a_n^2+1) = 2n-1 in Q2(2^(1/n)), v(alpha) = 1
def mulpoly(p, q, n):
    r = [sp.Integer(0)]*n
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            k = i + j
            if k >= n: r[k-n] += 2*a*b
            else: r[k] += a*b
    return r
def val(p, n):
    return min(n*sp.multiplicity(2, c) + k for k, c in enumerate(p) if c != 0)
for n, a in ((2, [1,1]), (4, [1,0,1,1]), (8, [1,0,0,0,1,0,1,1])):
    a2 = mulpoly(a, a, n); a2[0] += 1
    chk('v(a_%d^2+1) = %d' % (n, 2*n-1), val(a2, n) == 2*n - 1)
law = lambda a, b: (a + b + 4*a*b) % 8
pw = [1]
for _ in range(7): pw.append(law(pw[-1], 1))
chk('powers of index 1: 1,6,7,4,5,2,3,0', pw == [1,6,7,4,5,2,3,0])
chk('conductors (4,6,8) from discriminants', (4, (16-4)//2, (48-4-12)//4) == (4,6,8))
# N_{4,2}(4) mod 16
pts = set()
for s_, t_ in product(range(64), repeat=2):
    a_, b_ = 1 + 4*s_, 4*t_
    if (a_*a_ + b_*b_) % 256 == 1:   # norm one mod 256
        pts.add(((a_) % 16, b_ % 16))
chk('norm-one 1+4s+4ti mod 16 = 1+8t+4ti, order 4', pts == {((1+8*k) % 16, (4*k) % 16) for k in range(4)})
# commutator in the affine group
u_, t_, v_, s_ = sp.symbols('u t v s')
def amul(A, B): return (A[0]*B[0], A[1] + A[0]*B[1])
def ainv(A): return (1/A[0], -A[1]/A[0])
cm = amul(amul(amul((u_,t_),(v_,s_)), ainv((u_,t_))), ainv((v_,s_)))
chk('affine commutator (1,(1-v)t+(u-1)s)', sp.simplify(cm[0]) == 1 and sp.simplify(cm[1] - ((1-v_)*t_ + (u_-1)*s_)) == 0)
# r on F^ab and det(1-r)
rr = sp.Matrix([[0,-1],[1,-1]])
chk('det(1-r) = 3, r^3 = 1', (sp.eye(2)-rr).det() == 3 and rr**3 == sp.eye(2))
print('ALL PASS' if all(c for _, c in ok) else 'SOME FAIL', len(ok))
