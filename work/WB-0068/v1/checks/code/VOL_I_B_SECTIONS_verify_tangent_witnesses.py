"""Independent exact verification of two-Hom and finite-etale witnesses.
Uses SymPy; has no input data files. This is a finite calculation, not a proof
of the open Hom or uniformization theorems used in the accompanying argument.
"""
from pathlib import Path
import sympy as S
import json
x, u = S.symbols('x u')
functions = {'belyi_2': 2*x*x-x**4, 'P':4*x/(1+x)**2,
             'Q_plus':x*x, 'Q_minus':x*x/(x*x-1)}
report={}
for name,f in functions.items():
    f=S.cancel(f); num,den=S.fraction(f)
    degree=max(S.degree(num,x),S.degree(den,x))
    fibres={str(y):S.factor(num-y*den) for y in (0,1)}
    fibres['infinity']=S.factor(den)
    critical=S.factor(S.together(S.diff(f,x)))
    boundary=[0,1,-1,S.oo]
    local={}
    if name=='belyi_2': boundary += [S.sqrt(2),-S.sqrt(2)]
    for a in boundary:
        g=S.cancel(f.subs(x,1/u if a is S.oo else a+u))
        value=S.limit(g,u,0)
        h=S.cancel(1/g if value in (S.oo,-S.oo) else g-value)
        n,d=S.fraction(h)
        def order(poly):return min(m[0] for m,c in S.Poly(poly,u).terms() if c!=0)
        e=order(n)-order(d)
        assert e>=1
        assert value in (0,1,S.oo,-S.oo)
        local[str(a)]={'value':str(value),'degree':int(e)}
    assert sum(v['degree']-1 for v in local.values())==2*degree-2
    report[name]={'function':str(f),'degree':int(degree),
                  'fibre_polynomials':{a:str(b) for a,b in fibres.items()},
                  'derivative':str(critical),'boundary':local}
assert S.limit(functions['P']/x,x,0)==4
assert S.limit(functions['Q_plus']/x**2,x,0)==1
assert S.limit(functions['Q_minus']/x**2,x,0)==-1
assert 4**2/1==16 and 4**2/(-1)==-16
assert S.limit((x**2/2)/x**2,x,0)==S.Rational(1,2)
report['common_image_tangents']={'P_Q_plus':16,'P_Q_minus':-16,'identity_square_over_2':2}
report['passed']=True
out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
