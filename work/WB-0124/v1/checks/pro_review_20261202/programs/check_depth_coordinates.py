#!/usr/bin/env python3
"""Exact sanity check for the depth-coordinate correction in the final remark.

GPT-6 Astra Pro (OpenAI), 2026-12-02. Separate mode/effort not exposed.
This is new review code. B0=B1=0 because f-1 starts in total degree three.
"""
from pathlib import Path
import argparse
import hashlib
import json
import sympy as sp
from sympy.functions.combinatorial.numbers import stirling


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,
                        default=Path(__file__).with_name('depth_coordinates.json'))
    args = parser.parse_args()
    s = sp.Symbol('s')
    B = {k:sp.Symbol('B%d'%k) for k in range(2,8)}
    E = sp.exp(s).series(s,0,8).removeO()-1
    composed = sp.series(sum(B[k]*E**k for k in B),s,0,8).removeO().expand()
    coefficients = {}
    for n in range(2,8):
        b = composed.coeff(s,n)
        independent = sum(B[k]*sp.factorial(k)*stirling(n,k)/sp.factorial(n)
                          for k in range(2,n+1))
        assert sp.expand(b-independent) == 0
        coefficients[str(n)] = str(b)
    assert composed.coeff(s,3) == B[3]+B[2]
    assert composed.coeff(s,4) == B[4]+sp.Rational(3,2)*B[3]+sp.Rational(7,12)*B[2]
    result = {'status':'PASS','assumption':'B0=B1=0',
              'definition':'B(exp(s)-1)=sum b_n s^n',
              'coefficients':coefficients,
              'independent_check':'k! S(n,k)/n!, with Stirling numbers of the second kind'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','b3':coefficients['3'],'b4':coefficients['4'],
                      'sha256':hashlib.sha256(args.output.read_bytes()).hexdigest()}))


if __name__ == '__main__':
    main()
