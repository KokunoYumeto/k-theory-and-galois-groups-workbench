#!/usr/bin/env python3
"""GPT-6 Astra Pro: new exact checks of Theorems E/F, not historical-code replay.
Python standard library only. All matrices use exact integer residue arithmetic.
"""
from pathlib import Path
from math import gcd
from collections import deque
import json, time, hashlib

class MatrixGroup:
    def __init__(self,p,projective=False): self.p=p;self.projective=projective;self.one=self.key((1,0,0,1))
    def key(self,a):
        a=tuple(x%self.p for x in a)
        return min(a,tuple(-x%self.p for x in a)) if self.projective else a
    def mul(self,a,b):
        return self.key((a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
    def inv(self,a):
        d=pow((a[0]*a[3]-a[1]*a[2])%self.p,-1,self.p)
        return self.key((d*a[3],-d*a[1],-d*a[2],d*a[0]))
    def power(self,a,n):
        if n<0:return self.power(self.inv(a),-n)
        r=self.one
        while n:
            if n&1:r=self.mul(r,a)
            a=self.mul(a,a);n//=2
        return r
    def prod(self,*a):
        r=self.one
        for x in a:r=self.mul(r,x)
        return r
    def order(self,a):
        r=self.one
        for n in range(1,self.p*(self.p*self.p-1)+1):
            r=self.mul(r,a)
            if r==self.one:return n
        raise AssertionError('order bound')
    def generated(self,*gs):
        found={self.one};todo=deque([self.one])
        while todo:
            a=todo.popleft()
            for b in gs:
                c=self.mul(a,b)
                if c not in found:found.add(c);todo.append(c)
        return found
    def sl(self):
        p=self.p
        return sorted({self.key((a,b,c,d)) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a*d-b*c)%p==1})

def check_modular(q):
    g=MatrixGroup(q);U=g.key((1,1,0,1));V=g.key((1,0,-1,1));SL=g.generated(U,V)
    assert len(SL)==q*(q*q-1)
    assert len(g.generated(g.power(U,2),g.power(V,2)))==len(SL)
    delta=g.prod(U,V,U);solutions=[];by=[]
    for m in range(2*q):
        lam=2*m+1
        if gcd(lam,2*q)!=1:continue
        count=0
        for f in sorted(SL):
            T1=g.power(U,lam);T2=g.prod(g.inv(f),g.power(V,lam),f)
            # The two original braid hexagons, with their central signs retained.
            if g.prod(g.inv(f),U,V,g.power(U,-2*m),g.power(g.key((-1,0,0,-1)),m))!=g.mul(T1,T2):continue
            if g.prod(V,U,g.power(V,-2*m),f,g.power(g.key((-1,0,0,-1)),m))!=g.mul(T2,T1):continue
            assert g.prod(T1,T2,T1)==g.prod(T2,T1,T2)
            assert g.power(g.mul(T1,T2),3)==g.key((-1,0,0,-1))
            assert g.prod(T1,T2,T1)==g.prod(g.inv(f),delta,g.power(g.key((-1,0,0,-1)),m))
            fi=g.inv(f);v1,v2=fi[1],fi[3];assert v2
            beta=v1*pow(v2,-1,q)%q;D=g.key((lam,beta,0,1))
            assert T1==g.prod(D,U,g.inv(D)) and T2==g.prod(D,V,g.inv(D))
            assert len(g.generated(g.power(T1,2),g.power(T2,2)))==len(SL)
            # Compare directly with the printed Nakamura formula, including sign.
            rho=beta*pow(8,-1,q)%q;li=pow(lam,-1,q)
            F=g.key((li,-8*rho*li,-8*rho*li,lam+64*rho*rho*li))
            sign=1 if lam%4==1 else -1
            assert f==g.key(tuple(sign*x for x in F))
            solutions.append({'m':m,'lambda_mod_4q':lam,'beta':beta,'rho':rho,'f':f});count+=1
        assert count==q;by.append({'m':m,'count':count})
    phi=sum(gcd(a,4*q)==1 for a in range(4*q));assert len(solutions)==q*phi
    return {'q':q,'SL2_order':len(SL),'candidates':len(SL)*len(by),'shadows':len(solutions),'by_multiplier':by,'solutions':solutions}

def triple(p,k):
    """All product-trace squares; retain one actual generating pair per invariant."""
    g=MatrixGroup(p,True);S=g.key((0,-1,1,0));by={}
    for t in range(p):
        # A trace-zero and a trace-one SL2 lift with tr(SR)=t.
        found=None
        for a in range(p):
            for c in range(p):
                b=(c+t)%p
                if (a*(1-a)-b*c)%p==1:
                    R=g.key((a,b,c,1-a));found=R;break
            if found is not None:break
        assert found is not None
        R=found;A=g.inv(g.mul(S,R));B=g.mul(g.inv(A),R)
        assert g.order(S)==2 and g.order(R)==3
        assert g.prod(A,B,A)==g.prod(B,A,B)==S
        assert g.power(g.mul(A,B),3)==g.one
        if g.order(A)!=k:continue
        if t*t%p in by:continue
        whole=g.generated(A,B);assert len(whole)==p*(p*p-1)//2
        pure=g.generated(g.power(A,2),g.power(B,2));assert pure==whole
        by[t*t%p]={'trace':t,'trace_square':t*t%p,'sigma1':A,'sigma2':B,'s':S,'r':R,'group_order':len(whole)}
    phi=sum(gcd(a,k)==1 for a in range(k));assert len(by)==phi//2
    return {'p':p,'k':k,'object_count':len(by),'representatives':[by[t] for t in sorted(by)]}

def weakened_counterexample(record):
    p=41;lam=3;g=MatrixGroup(p,True)
    phi=record['representatives'][0];A=tuple(phi['sigma1']);B=tuple(phi['sigma2']);S=tuple(phi['s']);C=g.power(A,lam)
    found=None
    # Find psi with its first braid generator exactly A^3, rather than merely same order.
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if (-a*a-b*c)%p!=1:continue
                S1=g.key((a,b,c,-a));R1=g.mul(g.inv(S1),g.inv(C))
                if g.order(R1)!=3:continue
                B1=g.mul(g.inv(C),R1)
                if len(g.generated(C,B1))==p*(p*p-1)//2:
                    found=(S1,R1,B1);break
            if found:break
        if found:break
    assert found
    S1,R1,B1=found;f=g.mul(S,g.inv(S1));m=1
    assert g.prod(g.inv(f),g.power(B,lam),f)==B1
    assert g.prod(g.inv(f),A,B,g.power(A,-2*m))==g.mul(C,B1)
    assert g.prod(B,A,g.power(B,-2*m),f)==g.mul(B1,C)
    assert g.order(A)==21 and g.order(C)==7
    # Exact certificate for the distinct simple quotient maps on six pure generators.
    # This is the finite input to the subdirect-product/Goursat argument, not
    # enumeration of the astronomically larger product PSL2(41)^4.
    def pure_images(a,b):return {(0,1):g.power(a,2),(0,2):g.prod(b,g.power(a,2),g.inv(b)),(1,2):g.power(b,2)}
    pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
    def forget_maps(a,b):
        base=pure_images(a,b);ans=[]
        for deleted in range(4):
            keep=[i for i in range(4) if i!=deleted];index={v:i for i,v in enumerate(keep)}
            ans.append([g.one if deleted in ij else base[(index[ij[0]],index[ij[1]])] for ij in pairs])
        for row in ans:assert len(g.generated(*row))==p*(p*p-1)//2
        witnesses=[]
        for i in range(4):
            for j in range(i+1,4):
                z=next(z for z in range(6) if (ans[i][z]==g.one)!=(ans[j][z]==g.one))
                witnesses.append({'maps':[i,j],'pure_generator':pairs[z]})
        return ans,witnesses
    old,oldw=forget_maps(A,B);new,neww=forget_maps(C,B1)
    return {'p':p,'lambda':lam,'m':m,'source_generator_order':21,'powered_generator_order':7,'phi_sigma1':A,'phi_sigma2':B,'psi_sigma1':C,'psi_sigma2':B1,'f':f,'hexagons':True,'pure_generator_pairs':pairs,'four_old_projections':old,'four_new_projections':new,'old_kernel_distinguishing_witnesses':oldw,'new_kernel_distinguishing_witnesses':neww,'PB4_image_order_by_simple_subdirect_argument':(p*(p*p-1)//2)**4,'PB2_image_index':gcd(lam,21),'PB3_abelian_quotient_image_index':gcd(lam,21)**3}

def main():
    t=time.perf_counter();r={'provenance':'New exact implementation from the submitted formulas; original historical scripts not recovered.','modular':[check_modular(q) for q in (5,7)]}
    r['PSL2']=[triple(13,7),triple(41,21),triple(41,7)]
    r['weakened_surjectivity']=weakened_counterexample(r['PSL2'][1]);r['status']='PASS';r['elapsed_seconds']=time.perf_counter()-t
    out=Path(__file__).with_name('matrix_targets_results.json');out.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'status':r['status'],'modular_counts':[(a['q'],a['shadows']) for a in r['modular']],'PSL2_object_counts':[(a['p'],a['k'],a['object_count']) for a in r['PSL2']],'elapsed_seconds':r['elapsed_seconds']},indent=2))
if __name__=='__main__':main()
