#!/usr/bin/env python3
"""Exact checks of the independently reconstructed finite-cover witnesses."""
from pathlib import Path
import json
import sympy as sp

t=sp.symbols('t')
maps={'f':4*t/(1+t)**2,'g_plus':t**2,'g_minus':t**2/(t**2-1)}
boundary={'0','1','-1','infinity'}
out={}
for name,expression in maps.items():
    numerator,denominator=map(sp.expand,sp.fraction(sp.cancel(expression)))
    degree=max(sp.degree(numerator,t),sp.degree(denominator,t))
    assert degree==2
    fibers={}
    for value,polynomial in [('0',numerator),('1',numerator-denominator),('infinity',denominator)]:
        polynomial=sp.Poly(polynomial,t)
        roots={str(root):int(multiplicity) for root,multiplicity in sp.roots(polynomial.as_expr(),t).items()}
        if polynomial.degree()<degree:roots['infinity']=int(degree-polynomial.degree())
        assert sum(roots.values())==degree
        fibers[value]=roots
    assert set().union(*(set(fiber) for fiber in fibers.values()))==boundary
    ramification=sum(multiplicity-1 for fiber in fibers.values() for multiplicity in fiber.values())
    assert ramification==2*degree-2
    order=1 if name=='f' else 2
    leading=sp.limit(expression/t**order,t,0)
    out[name]={'expression':str(expression),'degree':int(degree),'boundary_fibers':fibers,
               'boundary_ramification_total':int(ramification),'zero_cusp_degree':order,
               'zero_leading_coefficient':str(leading),'derivative':str(sp.factor(sp.diff(expression,t)))}
assert out['f']['zero_leading_coefficient']=='4'
assert out['g_plus']['zero_leading_coefficient']=='1'
assert out['g_minus']['zero_leading_coefficient']=='-1'
witnesses=[]
for sign in (1,-1):
    alpha=sign*4
    first=4*alpha
    second=sign*alpha**2
    assert first==second==sign*16
    witnesses.append({'source_tangent':alpha,'common_target_tangent':first,
                       'second_map':'g_plus' if sign==1 else 'g_minus'})
record={'status':'passed','arithmetic':'exact rational and polynomial arithmetic',
        'maps':out,'witnesses':witnesses,
        'scope':'Checks explicit degree-two witnesses only. The commensurator, Kummer and all-degree containment arguments are proved in the written reproof.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
