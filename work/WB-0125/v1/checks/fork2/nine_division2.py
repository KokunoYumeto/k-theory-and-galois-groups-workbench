# which root polynomial belongs to 3P=(0,0)?  numerical check on E: y^2+y=x^3  (fork 2, 1 Dec 2026)
from mpmath import mp, mpf, mpc, polyroots, cbrt, exp, pi
mp.dps = 40
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if abs(x1 - x2) < mpf(10) ** -25:
        if abs(y1 + y2 + 1) < mpf(10) ** -25: return None
        l = 3 * x1 ** 2 / (2 * y1 + 1)
    else: l = (y2 - y1) / (x2 - x1)
    x3 = l ** 2 - x1 - x2
    y3 = -(l * (x3 - x1) + y1) - 1
    return (x3, y3)
w = exp(2j * pi / 3)
for name, co in (('y^3-3y^2-6y-1', [1, -3, -6, -1]), ('y^3+6y^2+3y-1', [1, 6, 3, -1])):
    for y0 in polyroots(co):
        u = mpc(y0 ** 2 + y0)
        for k in range(3):
            x0 = u ** (mpf(1) / 3) * w ** k
            P = (x0, mpc(y0)); P3 = add(add(P, P), P)
            print(name, mp.nstr(y0, 8), k, None if P3 is None else (mp.nstr(P3[0], 5), mp.nstr(P3[1], 5)))
