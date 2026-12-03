import pickle, itertools
n,S,T=pickle.load(open('gt1458.pkl','rb'))
def mul(p,q): return tuple(q[i] for i in p)
def pinv(p):
    r=[0]*n
    for i,j in enumerate(p): r[j]=i
    return tuple(r)
ONE=tuple(range(n))
def pw(p,e):
    if e<0: p=pinv(p); e=-e
    r=ONE
    while e:
        if e&1: r=mul(r,p)
        p=mul(p,p); e>>=1
    return r
def prod(*a):
    r=ONE
    for p in a: r=mul(r,p)
    return r
s1,s2=S,T
x,y=mul(s1,s1),mul(s2,s2)
D=prod(s1,s2,s1); c=mul(D,D)
w=prod(x,y,pinv(x),pinv(y))
def order(p):
    k,q=1,p
    while q!=ONE: q=mul(q,p); k+=1
    return k
print("orders x,y,c,w:",order(x),order(y),order(c),order(w), "full twist trivial:", c==ONE)
def closure(gens):
    seen={0}; st=[0]
    while st:
        i=st.pop()
        for g in gens:
            j=g[i]
            if j not in seen: seen.add(j); st.append(j)
    return len(seen)
print("|F_2 image|:",closure([x,y,pinv(x),pinv(y)]))
sh=[]
for m in range(9):
    e=2*m+1
    if e%3==0: continue
    for a in range(3):
        f=pw(w,a); fi=pinv(f)
        l1=prod(pw(s1,e),fi,pw(s2,e),f); r1=prod(fi,s1,s2,pw(x,-m),pw(c,m))
        l2=prod(fi,pw(s2,e),f,pw(s1,e)); r2=prod(s2,s1,pw(y,-m),pw(c,m),f)
        t1=pw(s1,e); t2=prod(fi,pw(s2,e),f)
        if l1==r1 and l2==r2 and closure([t1,t2,pinv(t1),pinv(t2)])==n: sh.append((m,a))
print("shadows:",len(sh),sh)
# normal form model of F_2/N_F2 : (a,b,k) ; independent of the permutations
def mm(u,v): return ((u[0]+v[0])%9,(u[1]+v[1])%9,(u[2]+v[2]-u[1]*v[0])%3)
def mi(u):
    a,b,k=u
    # inverse: (-a,-b, k' ) with u*u' = 1 : k + k' - b*(-a)=0 -> k' = -k - a*b
    return ((-a)%9,(-b)%9,(-k-a*b)%3)
def pww(u,e):
    if e<0: u=mi(u); e=-e
    r=(0,0,0)
    while e:
        if e&1: r=mm(r,u)
        u=mm(u,u); e>>=1
    return r
X=(1,0,0);Y=(0,1,0); W=mm(mm(mm(X,Y),mi(X)),mi(Y))
print("normal-form W:",W)
def hom(u,Xi,Yi):
    Wi=mm(mm(mm(Xi,Yi),mi(Xi)),mi(Yi))
    r=pww(Xi,u[0]); r=mm(r,pww(Yi,u[1])); return mm(r,pww(Wi,u[2]))
els=[(a,b,k) for a in range(9) for b in range(9) for k in range(3)]
theta=lambda u: hom(u,Y,X)
Z=mi(mm(X,Y))                       # y^-1 x^-1
tau=lambda u: hom(u,Y,Z)
# check homomorphisms
import random
random.seed(0)
for _ in range(200):
    u,v=random.choice(els),random.choice(els)
    assert theta(mm(u,v))==mm(theta(u),theta(v)); assert tau(mm(u,v))==mm(tau(u),tau(v))
first={mm(mi(theta(g)),g) for g in els}
second={mm(mi(tau(h)),h) for h in els}
third={mm(mm(mm(mi(tau(h)),X),Y),h) for h in els}
good=[]; first_ok=0
for (m,a) in sh:
    f=pww(W,a); ok1=f in first
    fx=mm(f,pww(X,m)); ok2=fx in (second if (2*m+1)%3==1 else third)
    first_ok+=ok1
    if ok1 and ok2: good.append((m,a))
print("first condition holds for",first_ok,"of",len(sh),"; Lochak-Schneps both:",len(good),good)
print("expected alpha = m(m+1)/6 mod 3:",[(m,a) for (m,a) in sh if a==(m*(m+1)//6)%3 ])
