# Section "The prime two": the 2-adic valuations of the Newton coefficients
# delta_i = prod_{j<i} (5^{m_i} - 5^{m_j}), m_i = 2i+3, and the comparison with the
# Soule image ideal 2(2m-6)! Z_2 and d_m(F^m H_2) = 2^{m-3-v_2((m-1)/2)} Z_2.
from math import factorial

def v2(n):
    n = abs(n); assert n != 0
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

checks = 0
N = 60
for k in range(1, 200):
    assert v2(5**(2*k) - 1) == 3 + v2(k); checks += 1
for i in range(N):
    mi = 2*i + 3
    d = 1
    for j in range(i):
        d *= 5**mi - 5**(2*j + 3)
    assert v2(d) == 3*i + v2(factorial(i)) if i > 0 else d == 1
    checks += 1
    m = mi
    kappa_val = v2(2 * factorial(2*m - 6))
    assert kappa_val == 3*i + v2(factorial(i)) + 1 if i > 0 else kappa_val == 1
    checks += 1
    # kappa_m = (2^{m-1}-1)(m-1)! d_m, with d_m image 2^{m-3-v_2((m-1)/2)} Z_2
    assert (2**(m-1) - 1) % 2 == 1
    dm_val = m - 3 - v2((m - 1)//2)
    assert v2(factorial(m - 1)) + dm_val == kappa_val
    checks += 1
# weight three: delta_0 = 1 and kappa_3(F^3 H_2) = 2 Z_2
assert 2 * factorial(0) == 2
# points 5^{1+2^r}-1 converge 2-adically to 4: v_2((5^{1+2^r}-1)-4) = v_2(5(5^{2^r}-1)) = r+2,
# checked with modular arithmetic (the integers themselves are far too large)
for r in range(1, 60):
    mod = 2**(r + 3)
    x = (pow(5, 1 + 2**r, mod) - 5) % mod
    assert x % 2**(r + 2) == 0 and x % 2**(r + 3) != 0
    checks += 1
print('ALL PASS', checks)
