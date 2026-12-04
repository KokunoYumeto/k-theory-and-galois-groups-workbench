"""Main session's own checks of the polynomial identities and the quintic elimination in the theta paper (05_theta),
from the paper's statements (main 84594201, Claude Opus 5.5 at effort max, 3 Dec 2026).
usage: python -I -B check_identities.py"""
import itertools, json, sys
from sympy import symbols, together, fraction, Poly, expand

u, t, x, d, a, b, c, A, y, w, s, U = symbols("u t x d a b c A y w s U")
res = {}


def zero_mod2(expr, gens):
    num, den = fraction(together(expand(expr)))
    return Poly(expand(num), *gens, modulus=2).is_zero


# C1. pencil, second map: w^2+w = X^2/t^2 + X/t^4 + t^-6 with X=(u^2+t^2u+t)/(t^3+1), w=u/t^2+X/t+t^-3
h = t ** 3 + 1
X = (u ** 2 + t ** 2 * u + t) / h
W = u / t ** 2 + X / t + t ** -3
res["C1_pencil_second_map"] = zero_mod2(W ** 2 + W - (X ** 2 / t ** 2 + X / t ** 4 + t ** -6), (u, t))
# also: the involution u -> u + t^2 fixes X (so fixes f1)
res["C1_involution_fixes_X"] = zero_mod2(X.subs(u, u + t ** 2) - X, (u, t))
# and changes w by 1 (so negates f2 on E: (x,y)->(x,y+1))
res["C1_involution_shifts_w_by_1"] = zero_mod2(W.subs(u, u + t ** 2) - W - 1, (u, t))

# C2. primitive-root example: (u^2+t^2u+t)^3 + (tu^2+u+t^2)^3 = d(u^3+1)^2 + d^2(u^3+1), d = t^3+1; u = B + tA
dd = t ** 3 + 1
res["C2_cube_identity"] = zero_mod2((u**2 + t**2*u + t)**3 + (t*u**2 + u + t**2)**3 - dd*(u**3+1)**2 - dd**2*(u**3+1), (u, t))
res["C2_u_equals_B_plus_tA"] = zero_mod2((t*u**2 + u + t**2)/dd + t*(u**2 + t**2*u + t)/dd - u, (u, t))

# C3. ordinary quintic: K = h((Ax+B)^2+(x+d)(Ax+B)) + (x+d)^2 (a x^3 + a x^2 + (b+c) x + b), h = x(x+1),
# with b = a t^5/d^2, c = a(t+1)^5/(d+1)^2, E = b+c+a d^2+a(t+1), B = dA+E, A^2+A = a(t+1),
# a = d^3(d+1)^3/((t+d)^3 (t+d^2)^2)  ==>  K = a (x+t)^5
aa = d**3 * (d+1)**3 / ((t+d)**3 * (t+d**2)**2)
bb = aa * t**5 / d**2
cc = aa * (t+1)**5 / (d+1)**2
EE = bb + cc + aa*d**2 + aa*(t+1)
BB = d*A + EE
hx = x*(x+1)
K = hx*((A*x + BB)**2 + (x+d)*(A*x + BB)) + (x+d)**2*(aa*x**3 + aa*x**2 + (bb+cc)*x + bb)
K = expand(K)
# reduce A^2 -> A + a(t+1)
Kp = Poly(K, A)
coeffs = Kp.all_coeffs()[::-1]  # low -> high in A
red0, red1 = 0, 0
for k_, co in enumerate(coeffs):
    # A^k mod (A^2 + A + a(t+1)) over char 2: track as alpha + beta*A
    al, be = 1, 0
    for _ in range(k_):
        # multiply (al + be A) by A: al A + be A^2 = al A + be (A + a(t+1))  [char 2]
        al, be = be*aa*(t+1), al + be
    red0 += co*al
    red1 += co*be
res["C3_K_linear_part_zero"] = zero_mod2(red1, (x, d, t))
res["C3_K_equals_a_x_plus_t_5"] = zero_mod2(red0 - aa*(x+t)**5, (x, d, t))
# the factorizations of e and N
bs, cs = t**5/d**2, (t+1)**5/(d+1)**2
ee = bs + cs + d**2 + t + 1
res["C3_e_factorization"] = zero_mod2(ee - (t+d)**4*(t+d**2)/(d**2*(d+1)**2), (d, t))
NN = d*ee + cs + (t+1)*(1+d**2)
res["C3_N_factorization"] = zero_mod2(NN - (t+d)**5/(d*(d+1)), (d, t))
# a = N/e^2
res["C3_a_equals_N_over_e2"] = zero_mod2(aa - NN/ee**2, (d, t))


# C3b. F_8 example: beta^3+beta+1 = 0, d = beta, t = beta+1 -> (a,b,c) = (beta^2, beta, beta)
def f8mul(p, q):
    r = 0
    for i in range(3):
        if (q >> i) & 1:
            r ^= p << i
    for k_ in (4, 3):
        if (r >> k_) & 1:
            r ^= 0b1011 << (k_ - 3)
    return r


def f8pow(p, n):
    r = 1
    for _ in range(n):
        r = f8mul(r, p)
    return r


def f8inv(p):
    return next(q for q in range(1, 8) if f8mul(p, q) == 1)


beta = 0b010
dB, tB = beta, beta ^ 1
num = f8mul(f8pow(dB, 3), f8pow(dB ^ 1, 3))
den = f8mul(f8pow(tB ^ dB, 3), f8pow(tB ^ f8pow(dB, 2), 2))
aB = f8mul(num, f8inv(den))
bB = f8mul(f8mul(aB, f8pow(tB, 5)), f8inv(f8pow(dB, 2)))
cB = f8mul(f8mul(aB, f8pow(tB ^ 1, 5)), f8inv(f8pow(dB ^ 1, 2)))
res["C3b_F8_triple"] = {"a": aB, "b": bB, "c": cB, "beta^2": f8pow(beta, 2), "beta": beta}
# cubic criterion (a+b+c)^3 = abc fails?
res["C3b_cubic_criterion_holds"] = f8pow(aB ^ bB ^ cB, 3) == f8mul(f8mul(aB, bB), cB)

# C5. rank-one reflection: U = w + s/w satisfies U^5 + s U^3 + s^2 U = w^5 + (s/w)^5 (char 2)
Uw = w + s/w
res["C5_reflection_identity"] = zero_mod2(Uw**5 + s*Uw**3 + s**2*Uw - (w**5 + (s/w)**5), (w, s))

# C6. ordinary cubic: identities with D = (a+b+c)^3 + abc
D3 = (a+b+c)**3 + a*b*c
res["C6_identity_1"] = zero_mod2(a*(a+c)**3 + b*(b+c)**3 - (a+b)*D3, (a, b, c))
res["C6_identity_2"] = zero_mod2(a*(a+b)**3 + c*(b+c)**3 - (a+c)*D3, (a, b, c))
json.dump(res, sys.stdout, indent=1, default=str)
