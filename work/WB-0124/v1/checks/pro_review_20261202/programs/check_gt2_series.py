#!/usr/bin/env python3
"""Exact, fully specified degree <= 7 checks for E_IA_00_GT2.

New implementation by GPT-6 Astra Pro (OpenAI), 2026-12-02; separate mode and
effort are not exposed.  The historical truncated-series inputs were not found.
This script therefore supplies new reproducible tests and symbolic identities,
not a claim to have replayed the old run.  Every coefficient is an integer,
Fraction, or exact SymPy polynomial; no floating-point arithmetic is used.

The generic formal units in the exhaustive tests need not be GT elements.
The tested group-law identities hold in the larger group of tangential formal
automorphisms.  Genuine free-group words are used for the 27 parity fixtures.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction
from math import factorial
import argparse
import hashlib
import json
import time
import sympy as sp


class Algebra:
    def __init__(self, degree, symbolic=False):
        self.N = degree
        self.symbolic = symbolic
        self.one = {():1}
        self.S = {(0,):1}
        self.T = {(1,):1}

    def clean(self, P):
        if self.symbolic:
            P = {w:sp.expand(c) for w,c in P.items()}
        return {w:c for w,c in P.items() if c != 0 and len(w) <= self.N}

    def add(self, *terms):
        R = {}
        for a,P in terms:
            for w,c in P.items():
                R[w] = R.get(w,0)+a*c
        return self.clean(R)

    def mul(self, *polynomials):
        R = self.one
        for P in polynomials:
            D = {}
            for u,c in R.items():
                for v,d in P.items():
                    if len(u)+len(v) <= self.N:
                        w = u+v
                        D[w] = D.get(w,0)+c*d
            R = self.clean(D)
        return R

    def inv(self, P):
        assert P.get((),0) == 1
        Q = self.add((1,self.one),(-1,P))
        R, term = dict(self.one), dict(self.one)
        for _ in range(self.N):
            term = self.mul(term,Q)
            if not term:
                break
            R = self.add((1,R),(1,term))
        assert self.mul(R,P) == self.one
        return R

    def power(self, P, exponent):
        assert isinstance(exponent,int)
        if exponent < 0:
            return self.power(self.inv(P),-exponent)
        R = self.one
        while exponent:
            if exponent%2:
                R = self.mul(R,P)
            P = self.mul(P,P)
            exponent //= 2
        return R

    def binomial_power(self, P, exponent):
        """Polynomial generalized binomial series for the symbolic low check."""
        Q = self.add((1,P),(-1,self.one))
        term, R, coefficient = self.one, dict(self.one), 1
        for k in range(1,self.N+1):
            term = self.mul(term,Q)
            coefficient = coefficient*(exponent-k+1)/sp.Integer(k)
            R = self.add((1,R),(coefficient,term))
        return R

    def substitute(self, P, S, T):
        assert () not in S and () not in T
        cache = {():self.one}
        def image(w):
            if w not in cache:
                cache[w] = self.mul(image(w[:-1]), (S,T)[w[-1]])
            return cache[w]
        return self.add(*[(c,image(w)) for w,c in P.items()])

    def bracket(self, A, B):
        return self.add((1,self.mul(A,B)),(-1,self.mul(B,A)))

    def derivation(self, P, A):
        imageT = self.bracket(self.T,A)
        R = {}
        for w,c in P.items():
            for i,a in enumerate(w):
                if a == 1:
                    R = self.add((1,R),(c,self.mul({w[:i]:1},imageT,{w[i+1:]:1})))
        return R

    def ihara(self, A, B):
        return self.add((1,self.bracket(A,B)),(1,self.derivation(B,A)),
                        (-1,self.derivation(A,B)))

    def phi(self, a, b):
        y = self.add((1,self.one),(1,self.T))
        imageT = self.add((1,self.mul(self.inv(a),y,a)),(-1,self.one))
        return self.substitute(b,self.S,imageT)

    def star(self, a, b):
        return self.mul(a,self.phi(a,b))

    def right_divide(self, R, a):
        """Solve G star a = R by the contracting exact substitution equation."""
        G = self.one
        for _ in range(self.N+2):
            H = self.mul(R,self.inv(self.phi(G,a)))
            if H == G:
                assert self.star(G,a) == R
                return G
            G = H
        raise AssertionError('formal division failed to stabilize')

    def star_inv(self, a):
        G = self.right_divide(self.one,a)
        assert self.star(a,G) == self.one
        return G

    def star_power(self, a, exponent):
        assert isinstance(exponent,int)
        if exponent < 0:
            return self.star_power(self.star_inv(a),-exponent)
        R = self.one
        while exponent:
            if exponent%2:
                R = self.star(R,a)
            a = self.star(a,a)
            exponent //= 2
        return R

    def conjugate(self, a, b):
        return self.right_divide(self.star(a,b),a)

    def group_commutator(self, a, b):
        return self.mul(a,b,self.inv(a),self.inv(b))

    def log(self, a):
        Q = self.add((1,a),(-1,self.one))
        term, R = self.one, {}
        for k in range(1,self.N+1):
            term = self.mul(term,Q)
            R = self.add((1,R),(Fraction((-1)**(k+1),k),term))
        return R

    def exp(self, P):
        term, R = self.one, dict(self.one)
        for k in range(1,self.N+1):
            term = self.mul(term,P)
            R = self.add((1,R),(Fraction(1,factorial(k)),term))
        return R

    def hom(self, P, degree):
        return {w:c for w,c in P.items() if len(w) == degree}


def encode(P):
    return {''.join('ST'[i] for i in w):str(c) for w,c in sorted(P.items())}


def reduced2(P):
    R = {}
    for w,c in P.items():
        c = Fraction(c)
        assert c.denominator%2
        if c.numerator%2:
            R[w] = 1
    return R


def symbolic_low():
    A = Algebra(2,True)
    m,a = sp.symbols('m a')
    x,y = A.add((1,A.one),(1,A.S)), A.add((1,A.one),(1,A.T))
    z = A.inv(A.mul(x,y))
    C = A.bracket(A.S,A.T)
    f = A.add((1,A.one),(a,C))
    zm = A.binomial_power(z,m)
    ym = A.binomial_power(y,m)
    xm = A.binomial_power(x,m)
    Z = A.add((1,z),(-1,A.one))
    Fzx = A.substitute(f,Z,A.S)
    Fyz = A.substitute(f,A.T,Z)
    hexagon = A.mul(Fzx,zm,Fyz,ym,f,xm)
    expected = A.add((1,A.one),(3*a-m*(m+1)/2,C))
    assert hexagon == expected
    a_formula = m*(m+1)/6
    assert sp.expand(3*a_formula-m*(m+1)/2) == 0

    A = Algebra(3,True)
    a,alpha,beta = sp.symbols('a alpha beta')
    x,y = A.add((1,A.one),(1,A.S)), A.add((1,A.one),(1,A.T))
    X,Y = A.log(x),A.log(y)
    Cxy = A.bracket(X,Y)
    L = A.add((a,Cxy),(alpha,A.bracket(X,Cxy)),(beta,A.bracket(Y,Cxy)))
    f = A.exp(L)
    assert sp.expand(f[(0,0,1)]-(alpha-a/2)) == 0
    assert sp.expand(f[(0,1,1)]-(-beta-a/2)) == 0
    Si = A.add((1,A.inv(x)),(-1,A.one))
    Ti = A.add((1,A.inv(y)),(-1,A.one))
    fc = A.substitute(f,Si,Ti)
    G = A.right_divide(fc,f)
    C = A.bracket(A.S,A.T)
    wanted = A.add((1,A.one),(-2*alpha,A.bracket(A.S,C)),
                   (-2*beta,A.bracket(A.T,C)))
    assert G == wanted
    u,v,k = sp.symbols('u v k', integer=True)
    parity_residual = A.add((1,G),(-1,A.one),(-1,A.bracket(A.add((1,A.S),(1,A.T)),C)))
    for c in parity_residual.values():
        c = sp.expand(c.subs({alpha:u+(2*k+1)/2,beta:v-(2*k+1)/2}))
        assert all(int(d)%2 == 0 for _,d in sp.Poly(c,u,v,k).terms())
    return {'hexagon_degree2_factor':str(sp.expand(3*a-m*(m+1)/2)),
            'a_equals_m_mplus1_over_6':True,
            'SST_coefficient':'alpha - a/2','STT_coefficient':'-beta - a/2',
            'commutator_degree3':encode(A.hom(G,3)),
            'integrality_implies_odd_parity_symbolically':True}


def leading_checks():
    records = []
    for d,n in ((3,3),(3,4),(4,3)):
        A = Algebra(d+n)
        count = 0
        for u in product(range(2),repeat=d):
            P = {u:1}
            a = A.add((1,A.one),(1,P))
            for v in product(range(2),repeat=n):
                Q = {v:1}
                b = A.add((1,A.one),(1,Q))
                difference = A.add((1,A.star(a,b)),(-1,A.star(b,a)))
                assert difference == A.ihara(P,Q)
                count += 1
        records.append({'degrees':[d,n],'all_monomial_pairs':count,
                        'truncation_degree':d+n,'identity_exact':True})
    return records


def low_word_checks():
    A = Algebra(7)
    x,y = A.add((1,A.one),(1,A.S)),A.add((1,A.one),(1,A.T))
    w = A.group_commutator(x,y)
    wx,wy = A.group_commutator(x,w),A.group_commutator(y,w)
    Si = A.add((1,A.inv(x)),(-1,A.one))
    Ti = A.add((1,A.inv(y)),(-1,A.one))
    C = A.bracket(A.S,A.T)
    s3 = A.bracket(A.add((1,A.S),(1,A.T)),C)
    fixtures = []
    for a,u,v in product((-1,1,3),(-1,0,1),(-1,0,1)):
        f = A.mul(A.power(w,a),A.power(wx,u),A.power(wy,v))
        assert A.hom(f,2) == A.add((a,C))
        fc = A.substitute(f,Si,Ti)
        G = A.right_divide(fc,f)
        assert not A.hom(G,1) and not A.hom(G,2)
        assert reduced2(A.hom(G,3)) == reduced2(s3)
        assert all(Fraction(c).denominator == 1 for c in G.values())
        fixtures.append({'a':a,'u':u,'v':v,'word':'[x,y]^a [x,[x,y]]^u [y,[x,y]]^v',
                         'G_through_degree7':encode(G)})
    return fixtures


def jet_checks():
    records = []
    # Three representatives are tested.  Symbolic parity of binomial(t,2) and
    # binomial(t,3) for t=5+8k separately covers every such 2-adic multiplier.
    k = sp.symbols('k',integer=True)
    t = 5+8*k
    b2 = sp.Poly(sp.expand(t*(t-1)/2),k)
    b3 = sp.Poly(sp.expand(t*(t-1)*(t-2)/6),k,domain=sp.QQ)
    assert all(Fraction(c).numerator%2 == 0 and Fraction(c).denominator%2 for c in b2.all_coeffs())
    assert all(Fraction(c).numerator%2 == 0 and Fraction(c).denominator%2 for c in b3.all_coeffs())
    for n in (3,4,5):
        A = Algebra(n+2)
        C = A.bracket(A.S,A.T)
        for t,acoeff in ((5,1),(13,3),(-3,-1)):
            # The higher terms deliberately vary and are not assumed group-like.
            a = A.add((1,A.one),(acoeff,C),(2,{(0,0,1):1}),
                      (3,{(1,0,1):1}),(-1,{(0,1,1,0):1}))
            x,y = A.add((1,A.one),(1,A.S)),A.add((1,A.one),(1,A.T))
            St = A.add((1,A.power(x,t)),(-1,A.one))
            Tt = A.add((1,A.power(y,t)),(-1,A.one))
            count = 0
            for r in range(n,n+3):
                for w in product(range(2),repeat=r):
                    Q = {w:1}
                    b = A.add((1,A.one),(1,Q))
                    bt = A.substitute(b,St,Tt)
                    bp = A.conjugate(a,bt)
                    delta = A.star(bp,A.star_power(b,-t**n))
                    assert not A.hom(delta,n)
                    q = Q if r == n else {}
                    expected = A.add((1,A.one),(1,A.ihara(C,q)))
                    assert reduced2(delta) == reduced2(expected), (n,t,w,delta,expected)
                    count += 1
            records.append({'n':n,'multiplier':t,'a2_coefficient':acoeff,
                            'truncation_degree':n+2,'complete_monomial_tests':count,
                            'degree_n_vanishes_exactly':True,'full_jet_congruence':True})
    return {'symbolic_binomial2':str(b2.as_expr()),'symbolic_binomial3':str(b3.as_expr()),
            'both_even_in_Z2_for_all_k':True,'runs':records}


def convention_checks():
    A = Algebra(7)
    C = A.bracket(A.S,A.T)
    s3 = A.bracket(A.add((1,A.S),(1,A.T)),C)
    a = A.add((1,A.one),(1,C),(1,s3))
    b = A.add((1,A.one),(1,s3))
    c = A.add((1,A.one),(1,{(0,1,0,1):1}))
    assert A.star(A.star(a,b),c) == A.star(a,A.star(b,c))
    assert A.star(a,A.star_inv(a)) == A.one
    actual = A.star(A.star(A.star(a,b),A.star_inv(a)),A.star_inv(b))
    assert A.hom(actual,5) == A.ihara(C,s3)
    return {'star_associativity_fixture':True,'two_sided_star_inverse':True,
            'actual_commutator_degree5':encode(A.hom(actual,5))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('series_results.json'))
    args = parser.parse_args()
    start = time.perf_counter()
    result = {'provenance':'New fully specified computations; historical code and inputs not recovered.',
              'conventions':convention_checks(),'symbolic_low':symbolic_low(),
              'leading':leading_checks(),'low_word_fixtures':low_word_checks(),
              'jet':jet_checks(),'status':'PASS','seconds':time.perf_counter()-start}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'leading_basis_pairs':sum(r['all_monomial_pairs'] for r in result['leading']),
                      'low_word_fixtures':len(result['low_word_fixtures']),
                      'jet_basis_tests':sum(r['complete_monomial_tests'] for r in result['jet']['runs']),
                      'maximum_degree':7,'seconds':result['seconds'],
                      'result_sha256':hashlib.sha256(args.output.read_bytes()).hexdigest()}))


if __name__ == '__main__':
    main()
