# M04 section 26 (a finite determinant character from eleventh multiplication): the finite arithmetic used there.
from fractions import Fraction as Fr
ok = []
def chk(n, c): ok.append(bool(c)); print(('PASS ' if c else 'FAIL ') + n, flush=True)
S = set(pow(2, k, 33) for k in range(10))
chk('S = <2> in (Z/33)^x is {1,2,4,8,16,17,25,29,31,32}', sorted(S) == [1, 2, 4, 8, 16, 17, 25, 29, 31, 32])
chk('32 = 2^5 and 17 = 2^9 mod 33', pow(2, 5, 33) == 32 and pow(2, 9, 33) == 17)
num = [(11 + 3 * k) % 33 for k in range(11)]
chk('numerators (11+3k) mod 33 meeting S: {2,8,17,29,32}', sorted(set(num) & S) == [2, 8, 17, 29, 32])
chk('k mod 3 counts for 0 <= k < 11: 4, 4, 3', [sum(1 for k in range(11) if k % 3 == r) for r in range(3)] == [4, 4, 3])
chk('Riemann-Hurwitz genus 10', (33 * (-2) + (33 - 3) + (33 - 11) + (33 - 1) + 2) // 2 == 10)
A0 = sorted(pow(3, k, 11) for k in range(5)); A1 = sorted((-a) % 11 for a in A0)
chk('A0 = <3> mod 11 and 6 A0 = A1 = -A0, 6 A1 = A0', sorted(6 * a % 11 for a in A0) == A1 and sorted(6 * a % 11 for a in A1) == A0)
chk('order of 17 mod 11 is 10; 289 = 3 mod 11', next(k for k in range(1, 20) if pow(17, k, 11) == 1) == 10 and 289 % 11 == 3)
def gam(s):
    s = s % 1
    return 1 if s.denominator == 33 and (s.numerator in S) else 0
dup = True
for den in [1, 2, 3, 4, 6, 8, 11, 12, 22, 33, 44, 66, 99, 132]:
    for a in range(den):
        s = Fr(a, den)
        dup &= (gam(s) + gam(s + Fr(1, 2))) % 2 == (gam(2 * s) + gam(Fr(1, 2))) % 2
chk('duplication identity mod 2 on the sample denominators', dup)
print('ALL PASS' if all(ok) else 'SOME FAIL', len(ok))
