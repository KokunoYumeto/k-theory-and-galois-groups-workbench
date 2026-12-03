#!/usr/bin/env python3
"""New explicit A/B fixtures; not a replay of unavailable historical programs.

Class-two multiplication is collected in x^a y^b w^c, [x,y]=xyx^-1y^-1.
Class-three model uses the truncated associative algebra F3<X,Y>/degree>3,
further quotienting the central degree-three relation [[X,Y],X]-[[X,Y],Y].
Its generated unit group supplies a faithful finite witness for the presented
order729 quotient, independent of merely multiplying asserted normal-form sizes.
"""
import collections, hashlib, itertools, json, math, pathlib, time

HERE=pathlib.Path(__file__).resolve().parent
def power(mul,one,a,n):
    if n<0: raise ValueError(n)
    z=one
    while n:
        if n&1:z=mul(z,a)
        a=mul(a,a);n//=2
    return z
def closure(mul,one,gens):
    seen={one};todo=collections.deque([one])
    while todo:
        a=todo.popleft()
        for g in gens:
            b=mul(a,g)
            if b not in seen:seen.add(b);todo.append(b)
    return seen

class ClassTwo:
    def __init__(self,d,diagonal=False):self.d=d;self.diagonal=diagonal;self.one=(0,0,0)
    def mul(self,g,h):
        a,b,c=g;A,B,C=h
        aa=a+A;bb=b+B;cc=c+C-b*A
        if self.diagonal:aa+=3*(bb//3);bb%=3
        return aa%9,bb%9,cc%self.d
    def pow(self,a,n):return power(self.mul,self.one,a,n%9)
    def inv(self,a):return self.pow(a,8)
    def comm(self,a,b):return self.mul(self.mul(self.mul(a,b),self.inv(a)),self.inv(b))

def class_two_tests():
    out=[]
    for d,diagonal,expected in [(3,True,81),(3,False,243),(9,False,729)]:
        G=ClassTwo(d,diagonal);x=(1,0,0);y=(0,1,0);w=G.comm(x,y)
        c=G.pow(x,3) if diagonal else G.one
        group=closure(G.mul,G.one,[x,y]);assert len(group)==expected
        assert w==(0,0,1) and G.pow(x,9)==G.pow(y,9)==G.one
        # Check the braid-conjugation images preserve the exact collection model.
        s1y=G.mul(G.mul(G.inv(y),G.inv(x)),c)
        s2x=G.mul(G.mul(G.inv(x),G.inv(y)),c)
        for X,Y in [(x,s1y),(s2x,y)]:
            W=G.comm(X,Y)
            assert len(closure(G.mul,G.one,[X,Y]))==expected
            assert G.pow(W,d)==G.one
            if diagonal:assert G.pow(X,3)==G.pow(Y,3)==c
            else:assert G.pow(X,9)==G.pow(Y,9)==G.one
        z=G.inv(G.mul(x,y));hexagons=[]
        for m in range(9):
            if math.gcd(2*m+1,9)>1:continue
            for k in range(d):
                f=lambda a,b:G.pow(G.comm(a,b),k)
                h1=G.mul(f(x,y),f(y,x))
                h2=G.one
                for a in [G.pow(x,m),f(z,x),G.pow(z,m),f(y,z),G.pow(y,m),f(x,y)]:h2=G.mul(h2,a)
                if h1==h2==G.one:
                    assert len(closure(G.mul,G.one,[G.pow(x,2*m+1),G.pow(y,2*m+1)]))==expected
                    hexagons.append((m,k))
        genuine=set()
        for M in range(math.lcm(9,6*d)):
            if math.gcd(2*M+1,3)>1:continue
            assert M*(M+1)%6==0
            genuine.add((M%9,(M*(M+1)//6)%d))
        assert genuine<=set(hexagons)
        assert len(hexagons)==18 and len(genuine)==(18 if d==9 else 6)
        # Direct necessary-condition test, BDHP v3 Corollary1.8,p7.
        # These explicit fixtures are theta/tau invariant, so g,h can be
        # exhausted in the finite F2 quotient itself.
        def image(g,X,Y):
            a,b,c=g
            return G.mul(G.mul(G.pow(X,a),G.pow(Y,b)),G.pow(G.comm(X,Y),c))
        theta={g:image(g,y,x) for g in group};tau={g:image(g,y,z) for g in group}
        assert len(set(theta.values()))==len(set(tau.values()))==expected
        S0={G.mul(G.inv(theta[g]),g) for g in group}
        S1={G.mul(G.inv(tau[h]),h) for h in group}
        S2={G.mul(G.mul(G.inv(tau[h]),G.mul(x,y)),h) for h in group}
        lochak_schneps={(m,k) for m,k in hexagons if G.pow(w,k) in S0
                       and G.mul(G.pow(w,k),G.pow(x,m)) in (S1 if (2*m+1)%3==1 else S2)}
        assert lochak_schneps==genuine
        out.append(dict(B3_quotient_order=6*expected,PB3_order=expected,
            presentation='class2; w^%s=1; x^9=y^9=1; '%d+('x^3=y^3=c' if diagonal else 'c=1'),
            N_ord=9,commutator_order=d,hexagon_pairs=hexagons,genuine_pairs=sorted(genuine),
            lochak_schneps_pairs=sorted(lochak_schneps)))
    return out

WORDS=[()]+[(i,) for i in range(2)]+list(itertools.product(range(2),repeat=2))+list(itertools.product(range(2),repeat=3))
INDEX={w:i for i,w in enumerate(WORDS)}
# u-v = 2XYX-YXX-XXY-XYY+2YXY-YYX; coefficient of XXY is -1.
REL={INDEX[(0,1,0)]:2,INDEX[(1,0,0)]:-1,INDEX[(0,0,1)]:-1,
     INDEX[(0,1,1)]:-1,INDEX[(1,0,1)]:2,INDEX[(1,1,0)]:-1}
PIVOT=INDEX[(0,0,1)]
PAIRS=[(i,j,INDEX[a+b]) for i,a in enumerate(WORDS) for j,b in enumerate(WORDS) if len(a+b)<=3]
def canonical(v):
    t=v[PIVOT]%3
    for k,c in REL.items():v[k]+=t*c
    return tuple(x%3 for x in v)
def amul(a,b):
    v=[0]*15
    for i,j,k in PAIRS:v[k]+=a[i]*b[j]
    return canonical(v)
ONE=(1,)+(0,)*14
def gen(letter):
    v=list(ONE);v[INDEX[(letter,)]]=1;return tuple(v)
def apow(g,n):return power(amul,ONE,g,n)
def ainv(g):return apow(g,8)
def comm(a,b):return amul(amul(amul(a,b),ainv(a)),ainv(b))
def automorphism_check(x,y,X,Y):
    images={ONE:ONE};todo=collections.deque([ONE])
    while todo:
        a=todo.popleft()
        for b,B in [(x,X),(y,Y)]:
            ab=amul(a,b);AB=amul(images[a],B)
            if ab in images:assert images[ab]==AB
            else:images[ab]=AB;todo.append(ab)
    assert len(images)==len(set(images.values()))==729
    return images
def class_three_tests():
    x=gen(0);y=gen(1);w=comm(x,y);u=comm(w,x);v=comm(w,y)
    assert u==v and u!=ONE and w!=ONE
    assert apow(w,3)==apow(u,3)==apow(x,9)==apow(y,9)==ONE
    assert all(comm(g,h)==ONE for g in [u,v] for h in [x,y])
    group=closure(amul,ONE,[x,y]);assert len(group)==729
    assert all(apow(g,9)==ONE for g in group)
    theta=automorphism_check(x,y,y,x)
    tau=automorphism_check(x,y,y,ainv(amul(x,y)))
    assert amul(w,theta[w])==ONE
    assert amul(amul(tau[tau[w]],tau[w]),w)==ONE
    a=automorphism_check(x,y,x,amul(amul(ainv(w),y),w))
    assert all(a[a[a[g]]]==g for g in group)
    return dict(order=len(group),x_order=9,y_order=9,w_order=3,u_order=3,
                theta_tau_automorphisms=True,shadow_0w=True,shadow_cube_identity=True)

def main():
    start=time.monotonic();result={'classification':'new explicit replacement experiments',
      'class_two':class_two_tests(),'class_three':class_three_tests(),
      'historical_1946_kernel_search_replayed':False}
    result['elapsed_seconds']=time.monotonic()-start
    result['source_sha256']=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    (HERE/'ab_group_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='class_two'},indent=2))
    print('class-two (B3 order, hexagons, genuine):',[(r['B3_quotient_order'],len(r['hexagon_pairs']),len(r['genuine_pairs'])) for r in result['class_two']])
if __name__=='__main__':main()
