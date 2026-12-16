# Section "Reflection and a finite list of arithmetic exceptions":
# for 1 <= m <= 30, theta_m = 2 + 2m, E_m = { primes p >= 2^31 dividing num(B_theta_m) }.
# Bernoulli numbers from the defining recurrence sum_{k=0}^{n} C(n+1,k) B_k = 0 (exact fractions),
# compared with SymPy; every numerator factored completely (product checked by multiplication);
# every prime factor proved prime: trial division below 2^20, otherwise a Lucas n-1 (Pratt)
# certificate with n-1 fully factored, recursively. The table printed in the paper is compared.
from fractions import Fraction
from math import comb, isqrt
from sympy import bernoulli, factorint, Rational
import time, sys

TABLE = {16: [151628697551], 17: [26315271553053477373], 18: [154210205991661],
         19: [1897170067619], 20: [1520097643918070802691], 22: [67568238839737],
         23: [153289748932447906241], 24: [47464429777438199], 25: [4534045619429],
         26: [1120412849144121779], 27: [19088082706840550550313],
         28: [6235242049, 37349583369104129], 29: [109317926249509865753025015237911],
         30: [28765594733083851481]}
BOUND = 2**31
SMALL = 2**20

B = [Fraction(1)]
for n in range(1, 63):
    B.append(-sum(comb(n + 1, k) * B[k] for k in range(n)) / (n + 1))

cert_lines = []
proved = {}
def prove_prime(q):
    """True if q is proved prime; records a Pratt certificate for q >= SMALL."""
    if q in proved:
        return proved[q]
    if q < SMALL:
        r = q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))
        proved[q] = r
        return r
    f = factorint(q - 1)
    prod = 1
    for r, e in f.items():
        prod *= r**e
    assert prod == q - 1
    for r in f:
        assert prove_prime(r), ('factor of q-1 not prime', q, r)
    for a in range(2, 10**6):
        if pow(a, q - 1, q) != 1:
            proved[q] = False
            return False
        if all(pow(a, (q - 1) // r, q) != 1 for r in f):
            cert_lines.append(f'{q}: witness {a}; q-1 = ' + ' * '.join(f'{r}^{e}' if e > 1 else f'{r}' for r, e in sorted(f.items())))
            proved[q] = True
            return True
    raise RuntimeError(('no witness found', q))

ok = 0
for m in range(1, 31):
    th = 2 + 2*m
    assert B[th] == Fraction(int(Rational(bernoulli(th)).p), int(Rational(bernoulli(th)).q)), ('recurrence vs SymPy', th)
    num = abs(B[th].numerator)
    t0 = time.time()
    f = factorint(num)
    prod = 1
    for q, e in f.items():
        prod *= q**e
    assert prod == num, (m, 'factorization product')
    for q in f:
        assert prove_prime(q), (m, q)
    big = sorted(q for q in f if q >= BOUND)
    want = sorted(TABLE.get(m, []))
    status = 'match' if big == want else 'MISMATCH'
    if big == want:
        ok += 1
    print(f'm={m:2d} theta={th:2d} num digits={len(str(num)):2d} factors={dict(sorted(f.items()))} E_m={big} {status} ({time.time()-t0:.1f}s)')
empty = [m for m in range(1, 31) if m not in TABLE]
print('empty E_m for m =', empty)
assert empty == list(range(1, 16)) + [21]
print('number of exceptional primes:', sum(len(v) for v in TABLE.values()))
assert sum(len(v) for v in TABLE.values()) == 15
with open(sys.argv[1] if len(sys.argv) > 1 else 's5_pratt_certificates.txt', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('Lucas n-1 (Pratt) certificates for every prime >= 2^20 met in the factorizations (and recursively in q-1)\n')
    fh.write('\n'.join(sorted(cert_lines, key=lambda s: int(s.split(':')[0]))) + '\n')
print('certificates written:', len(cert_lines))
print('ALL PASS' if ok == 30 else f'FAIL {30-ok}', ok)
