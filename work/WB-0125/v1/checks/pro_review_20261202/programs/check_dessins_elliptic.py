#!/usr/bin/env python3
"""Exact new degree9/19/171 and elliptic fixtures for Theorem B.
Permutations compose left-to-right, exactly as declared in the paper.
"""
import collections, hashlib, itertools, json, pathlib, time
import sympy as sp
HERE=pathlib.Path(__file__).resolve().parent
def mul(a,b):return tuple(b[i] for i in a)
def inv(a):
    b=[0]*len(a)
    for i,j in enumerate(a):b[j]=i
    return tuple(b)
def power(a,n):
    z=tuple(range(len(a)))
    if n<0:return power(inv(a),-n)
    while n:
        if n&1:z=mul(z,a)
        a=mul(a,a);n//=2
    return z
def comm(a,b):return mul(mul(mul(a,b),inv(a)),inv(b))
def conj(a,f):return mul(mul(inv(f),a),f)
def group(a,b):
    one=tuple(range(len(a)));seen={one};todo=collections.deque([one])
    while todo:
        g=todo.popleft()
        for h in (a,b):
            gh=mul(g,h)
            if gh not in seen:seen.add(gh);todo.append(gh)
    return seen
def cycles(a):
    seen=set();sizes=[]
    for i in range(len(a)):
        if i in seen:continue
        j=i;n=0
        while j not in seen:seen.add(j);n+=1;j=a[j]
        sizes.append(n)
    return sorted(sizes)
def canon(a,b):
    candidates=[];degree=len(a)
    for root in range(degree):
        order=[root];label={root:0}
        for v in order:
            for h in (a,b):
                w=h[v]
                if w not in label:label[w]=len(order);order.append(w)
        assert len(order)==degree
        candidates.append(tuple(label[h[v]] for h in (a,b) for v in order))
    return min(candidates)
def drawing(d):
    return (tuple(3*((i+1)%3)+j for i in range(3) for j in range(3)),
            tuple(3*((i+1)%3)+(j+d[i])%3 for i in range(3) for j in range(3)))
def product(a,b):return tuple(i*len(b)+j for i in a for j in b)

def permutation_tests():
    ds=[(1,0,0),(2,2,0),(1,1,2)]
    pairs=[drawing(d) for d in ds];cs=[canon(*p) for p in pairs]
    assert len(set(cs))==3
    all_d=[d for d in itertools.product(range(3),repeat=3) if sum(d)%3==1]
    assert len(all_d)==9 and {canon(*drawing(d)) for d in all_d}==set(cs)
    records=[]
    for d,(x,y) in zip(ds,pairs):
        w=comm(x,y);u=comm(w,x);v=comm(w,y)
        assert u==v and cycles(u)==[3,3,3]
        assert cycles(x)==[3,3,3] and cycles(y)==cycles(mul(x,y))==[9]
        assert len(group(x,y))==81
        k=cs.index(canon(x,conj(y,w)))
        assert k!=ds.index(d)
        # All allowable finite pairs preserve the same three classes.
        images=set()
        for lam in [1,2,4,5,7,8]:
            for j in range(3):
                for ell in range(3):
                    f=mul(power(w,j),power(u,ell))
                    images.add(canon(power(x,lam),conj(power(y,lam),f)))
        assert images==set(cs)
        records.append(dict(d=d,monodromy_order=81,cycle_types=[cycles(x),cycles(y),cycles(mul(x,y))],genus=3,fake_image_index=k))
    # Genuine multipliers via m(m+1)/6; choose odd lambda units modulo9.
    actions={}
    for m in [0,2,3,5,6,8]:
        lam=2*m+1;k=m*(m+1)//6;image=[]
        for x,y in pairs:image.append(cs.index(canon(power(x,lam),conj(power(y,lam),power(comm(x,y),k)))))
        actions[str(lam%9)]=image
    assert actions['1']==actions['8']==[0,1,2]
    assert len({tuple(a) for a in actions.values()})==3
    es=[a for a in range(1,19) if pow(a,9,19)==1 and pow(a,3,19)!=1]
    nineteen=[(tuple(e*t%19 for t in range(19)),tuple((t+1)%19 for t in range(19))) for e in es]
    assert len(es)==6 and len({canon(*p) for p in nineteen})==6
    assert all(len(group(*p))==171 for p in nineteen)
    products=[(product(x,X),product(y,Y)) for x,y in pairs for X,Y in nineteen]
    prodcanon=[canon(*p) for p in products];assert len(set(prodcanon))==18
    X,Y=products[0];GG=group(X,Y);assert len(GG)==4617
    # Explicit simultaneous lift f=w^19 fixes the degree19 factor.
    fake=[]
    for X,Y in products:fake.append(prodcanon.index(canon(X,conj(Y,power(comm(X,Y),19)))))
    assert all(fake[fake[fake[i]]]==i and fake[i]!=i for i in range(18))
    genuine=[]
    # On a product, f's degree19 component is translation and commutes with Y.
    for m in [0,2,3,5,6,8]:
        lam=2*m+1
        if lam%19==0:raise AssertionError
        k=m*(m+1)//6
        p=canon(power(X0:=products[0][0],lam),conj(power(Y0:=products[0][1],lam),power(comm(X0,Y0),k)))
        genuine.append(prodcanon.index(p))
    assert len(set(genuine))==6
    orbit=set(genuine)
    for i in list(orbit):orbit.update([fake[i],fake[fake[i]]])
    assert len(orbit)==18
    return {'degree9':records,'unit_mod9_actions':actions,'degree19_parameters':es,
            'degree19_monodromy_order':171,'degree171_distinct_pairs':18,
            'degree171_monodromy_order':len(GG),'genuine_product_images':genuine,
            'fake_product_action':fake,'combined_orbit':len(orbit),
            'all_finite_degree9_pair_checks':3*6*3*3}

def elliptic_tests():
    x,y,t=sp.symbols('x y t')
    F=y**3-3*y**2-6*y-1
    assert sp.discriminant(F,y)==3**6 and sp.Poly(F,y).is_irreducible
    # psi_3, psi_4 and x-coordinate of [3] on y²+y=x³.
    psi2sq=4*x**3+1;psi3=3*x*(x**3+1);psi4overpsi2=2*x**6+10*x**3-1
    phi3=sp.expand(x*psi3**2-psi2sq*psi4overpsi2)
    assert phi3==x**9-24*x**6+3*x**3+1
    factor=sp.factor(phi3.subs(x**3,y*y+y))
    assert sp.expand(factor-F*(y**3+6*y**2+3*y-1))==0
    # Actual tripling distinguishes (0,0) from (0,-1).
    GB=sp.groebner([x**3-y*y-y,F],x,y)
    def is_unit(expr):
        # This quotient is NOT a field: the x division polynomial factors.
        # The unit-ideal test proves nonvanishing at EVERY one of the nine points.
        return list(sp.groebner([x**3-y*y-y,F,expr],x,y))==[1]
    def reduce_fraction(expr):
        num,den=sp.fraction(sp.cancel(expr));nr=GB.reduce(num)[1];dr=GB.reduce(den)[1]
        assert is_unit(dr)
        return sp.cancel(nr/dr)
    slope=3*x*x/(2*y+1);xx=reduce_fraction(slope*slope-2*x)
    yy=reduce_fraction(-y-1+slope*(x-xx))
    slope3=reduce_fraction((yy-y)/(xx-x))
    xxx=reduce_fraction(slope3*slope3-x-xx)
    yyy=reduce_fraction(-y-1+slope3*(x-xxx))
    assert xxx==yyy==0
    # h_P(X,Y)=X²+A X+B(Y+1); triple contact at P and simple zero at Q.
    A=x*(2*x**3-1)/(x**3+1);B=-(2*y+1)**3/(3*x*(x**3+1))
    assert reduce_fraction(x*x+A*x+B*(y+1))==0
    assert reduce_fraction(2*x+A+B*3*x*x/(2*y+1))==0
    assert reduce_fraction(2+B*6*x*(x**3+1)/(2*y+1)**3)==0
    assert is_unit(sp.fraction(reduce_fraction(A))[0])
    # All indicated poles/denominators are nonzero at these nine points.
    for expr in [x,2*y+1,x**3+1,2*x**3-1]:assert is_unit(expr)
    # Explicit identification with the real ninth-cyclotomic field.
    cycl=t**3-3*t+1
    embeddings=[]
    for a,b in itertools.product(range(-3,4),repeat=2):
        expr=a*t*t+b*t+1-2*a
        if sp.rem(F.subs(y,expr),cycl,t)==0:embeddings.append(sp.sstr(expr))
    assert len(embeddings)==3
    return dict(cubic=sp.sstr(F),discriminant=729,irreducible_over_Q=True,
                tripling_numerator=sp.sstr(phi3),tripling_target=[0,0],
                h_P_coefficients={'A':sp.sstr(A),'B':sp.sstr(B)},
                h_P_zero_and_first_two_derivatives=True,
                every_denominator_checked_by_unit_ideal=True,
                real_cyclotomic_minimal_polynomial=sp.sstr(cycl),roots_in_real_cyclotomic_field=embeddings)

def main():
    start=time.monotonic();r={'classification':'new explicit replacement experiments',
       'permutations':permutation_tests(),'elliptic':elliptic_tests()}
    r['elapsed_seconds']=time.monotonic()-start
    r['source_sha256']=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    (HERE/'dessins_elliptic_results.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
if __name__=='__main__':main()
