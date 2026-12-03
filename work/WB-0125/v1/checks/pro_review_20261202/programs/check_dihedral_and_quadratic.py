"""Exact new current-run fixtures; not an unidentified historical-code replay."""
from collections import deque
from math import gcd,isqrt
from pathlib import Path
import json, hashlib, sys

def dihedral(n):
    one=((0,0),)*3
    def mul(a,b):return tuple(((x+(-1 if e else 1)*y)%n,(e+f)%2) for (x,e),(y,f) in zip(a,b))
    def inv(a):return tuple(((-(-1 if e else 1)*x)%n,e) for x,e in a)
    def power(a,m):
        if m<0:return power(inv(a),-m)
        z=one
        while m:
            if m&1:z=mul(z,a)
            a=mul(a,a);m//=2
        return z
    X=((1,0),(0,1),(0,1));Y=((1,1),(1,0),(1,1));Z=inv(mul(X,Y))
    def closure(gens):
        found={one};q=deque([one])
        while q:
            a=q.popleft()
            for b in gens:
                c=mul(a,b)
                if c not in found:found.add(c);q.append(c)
        return found
    H=closure([X,Y]);w=mul(mul(mul(X,Y),inv(X)),inv(Y))
    comm=closure([mul(mul(h,w),inv(h)) for h in H])
    assert len(H)%len(comm)==0
    def automorphism(images):
        values={one:one};q=deque([one])
        while q:
            a=q.popleft()
            for b,c in zip([X,Y],images):
                ab=mul(a,b);image=mul(values[a],c)
                if ab in values:assert values[ab]==image
                else:values[ab]=image;q.append(ab)
        assert len(values)==len(H) and len(set(values.values()))==len(H)
        return values
    theta=automorphism([Y,X]);tau=automorphism([Y,Z]);tau2={h:tau[tau[h]] for h in H}
    shadows=[];pairs=[]
    for m in range(n):
        lam=2*m+1
        if gcd(lam,n)>1:continue
        for f in comm:
            if mul(f,theta[f])!=one:continue
            v=one
            for a in [power(X,m),tau2[f],power(Z,m),tau[f],power(Y,m),f]:v=mul(v,a)
            if v!=one:continue
            assert closure([power(X,lam),mul(mul(inv(f),power(Y,lam)),f)])==H
            assert f[0][1]==0 and f[0][0]%2==0
            k=(f[0][0]//2)%(n//2)
            shadows.append((m,f));pairs.append((lam%(2*n),k))
    assert len(set(pairs))==len(shadows)
    phi=sum(gcd(a,2*n)==1 for a in range(2*n))
    expected=(n//(4 if n%4==0 else 2))*phi
    assert len(shadows)==expected
    # For 4|n, the sqrt(2) subfield imposes the mod-2 Kummer character.
    if n%4==0:
        for lam,k in pairs:assert k%2==(0 if lam%8 in (1,7) else 1)
    return {'n':n,'F2_quotient_order':len(H),'commutator_order':len(comm),'shadow_order':len(shadows),'expected_order':expected,'lambda_k_pairs':sorted(pairs),'all_hexagons_and_generation':'PASS','sqrt2_parity':'PASS' if n%4==0 else 'not applicable'}

def reduced_forms(D):
    # Reduced quadratic irrationals (b+sqrt(D))/(2a)>1, conjugate in(-1,0).
    S=set()
    for a in range(1,isqrt(D)+1):
        for b in range(1,isqrt(D)+1):
            if (b*b-D)%(4*a):continue
            c=(b*b-D)//(4*a)
            if c>=0 or gcd(gcd(a,b),-c)!=1:continue
            if (2*a+b)**2>D and (2*a-b<0 or (2*a-b)**2<D):S.add((a,b,c))
    def step(v):
        a,b,c=v;q=(b+isqrt(D))//(2*a)
        # q=floor((b+sqrt(D))/(2a)) exactly, since D is nonsquare.
        assert (2*a*q-b<=0 or (2*a*q-b)**2<D)
        assert (2*a*(q+1)-b)>0 and (2*a*(q+1)-b)**2>D
        bp=2*a*q-b;ap=(D-bp*bp)//(4*a)
        assert (D-bp*bp)%(4*a)==0
        return ap,bp,-a
    assert {step(v) for v in S}==S
    cycles=[];left=set(S)
    while left:
        start=min(left);v=start;cyc=[]
        while v not in cyc:
            assert v in left;left.remove(v);cyc.append(v);v=step(v)
        assert v==start;cycles.append(cyc)
    pell={229:(15,1,2),257:(16,1,1),401:(20,1,1)}[D]
    u,v,den=pell;assert u*u-D*v*v==-den*den
    return {'D':D,'forms_count':len(S),'cycle_count':len(cycles),'cycles':cycles,'negative_norm_unit':[u,v,den],'comparison_target_class_number':{229:3,257:3,401:5}[D]}

def main():
    rows=[dihedral(n) for n in (4,6,8)]
    forms=[reduced_forms(D) for D in (229,257,401)]
    for row in forms:assert row['cycle_count']==row['comparison_target_class_number']
    report={'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dihedral':rows,'quadratic_reduction':forms,'status':'PASS','qualification':'New exact group enumeration and reduced-form fixtures. Class-number interpretation is independently certified by PARI in a separate receipt.'}
    out=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('dihedral_quadratic_results.json')
    out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'status':'PASS','dihedral':[(r['n'],r['shadow_order']) for r in rows],'quadratic_cycles':[(r['D'],r['cycle_count']) for r in forms]}))
if __name__=='__main__':main()
