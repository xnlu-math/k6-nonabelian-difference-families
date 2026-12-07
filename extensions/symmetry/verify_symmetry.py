"""Independent certificates and class calculations for the improved auxiliary families."""
from collections import Counter
from itertools import permutations, product
from math import isqrt
from pathlib import Path
import csv
import json
import sys

from recipes import GEO_PROJ,CUBIC_PROJ,geo,cubic,selected,orbit_tag

BASE=Path(__file__).resolve().parent
for d in (BASE.parent,):
    if (d/'verify_certificates.py').exists():
        sys.path.insert(0,str(d));break
from verify_certificates import Field,differences

BOUND_PR=1282258
BOUND_1R=2296675

def sieve(n):
    a=bytearray(b'\x01')*(n+1);a[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    return a

class PrimeField:
    """Class markers need only generate the required quotient of the multiplicative group."""
    def __init__(self,q,g,w):
        self.q=q;self.p=q;self.degree=1;self.generator=g;self.w=w
        assert w!=1 and pow(w,3,q)==1
        self.w_powers=[1,w,w*w%q]
    def add(self,x,y):return (x+y)%self.q
    def sub(self,x,y):return (x-y)%self.q
    def mul(self,x,y):return x*y%self.q
    def power(self,x,n):return pow(x,n,self.q)
    def character(self,e):
        roots={pow(self.generator,(self.q-1)//e*i,self.q):i for i in range(e)}
        assert len(roots)==e
        def chi(z):
            assert z!=0
            return roots[pow(z,(self.q-1)//e,self.q)]
        return chi

def generic_values(F,r):
    r2=F.mul(r,r)
    return [1,F.sub(0,1),r,F.sub(0,r),r2,F.sub(0,r2)]

def sign_block(F,Q,r,s,perm):
    v=generic_values(F,r)
    m=F.power(F.generator,s)
    return [(t,F.mul(m,v[2*i+eps])) for t,i in zip(Q,perm) for eps in (0,1)]

def generic_block(F,P,r,s,perm):
    v=generic_values(F,r)
    m=F.power(F.generator,s)
    return [(t,F.mul(m,v[i])) for t,i in zip(P,perm)]

def verify_1r_blocks(F,blocks,e=6):
    # step=1: full scalar subgroup of index e;
    # step=2: one representative from each opposite-scalar pair of index e;
    # step=3: full subgroup of index e/2.
    chi=F.character(e)
    counts=Counter()
    sign=Counter()
    for B,step in blocks:
        diff=differences(F,15,B)
        assert len(diff)==30 and len(set(diff))==30
        if step==2:
            assert e%2==0 and chi(F.sub(0,1))==0
            assert all((d,F.sub(0,z)) in diff for d,z in diff)
        for d,z in diff:
            c=chi(z)
            if step==1:counts[d,c]+=1
            elif step==2:sign[d,c]+=1
            else:
                assert step==3 and e%2==0
                counts[d,c]+=1;counts[d,(c+e//2)%e]+=1
    for (d,c),n in sign.items():
        assert n%2==0
        counts[d,c]+=n//2
    assert counts==Counter({(d,c):1 for d in range(15) for c in range(e)})

def verify_geo(F,ratios):
    q=F.q;chi=F.character(6);j=chi(F.w);b=chi(2)
    recipes=selected(q,j,b);assert len(recipes)==len(ratios)==3
    B=[]
    for i,(r,(target,s,perm)) in enumerate(zip(ratios,recipes)):
        assert r
        e=3 if q%12==1 and i==2 else 6
        assert tuple(chi(z)%e for z in (r,F.sub(r,1),F.add(r,1),F.add(F.mul(r,r),1)))==target
        if q%12==7:B.append((generic_block(F,GEO_PROJ[i],r,s,perm),1))
        elif i<2:B.append((sign_block(F,CUBIC_PROJ[i],r,s,perm),2))
        else:B.append((generic_block(F,CUBIC_PROJ[i],r,s,perm),3))
    verify_1r_blocks(F,B)

def class_difference(i,k,c,b,z,e):
    # The class of y_k-y_i in y=(1,-1,r,-r,r^2,-r^2).
    a,i_sign=divmod(i,2);d,k_sign=divmod(k,2)
    t,u,v,h=c
    if a==d:
        return (b+a*t+(z if k_sign else 0))%e
    if a>d:return (class_difference(k,i,c,b,z,e)+z)%e
    p=(u+(v if d-a==2 else 0)) if i_sign==k_sign else (h if d-a==2 else v)
    return (a*t+p+(z if k_sign else 0))%e

def verify_symbolic_geo():
    for z in (3,0):
        for j in (0,2,4):
            for b in range(6):
                # Use residue representatives to select the appropriate case.
                p=13 if z==0 else 19
                recipes=selected(p,j,b);M=Counter();S=Counter()
                for n,(c,s,indices) in enumerate(recipes):
                    e=3 if z==0 and n==2 else 6
                    assert sorted(indices)==list(range(len(indices)))
                    if z==0 and n<2:
                        assert c[0] in (2,4) and (c[2]-c[1])%6==3 and c[3]==2*c[1]%6
                        assert len(orbit_tag(c,6,0,b))==8
                        P=[t for t in CUBIC_PROJ[n] for _ in range(2)]
                        indices=[2*i+eps for i in indices for eps in (0,1)]
                    else:
                        P=(GEO_PROJ if z==3 else CUBIC_PROJ)[n]
                        if z==3:assert len(orbit_tag(c,6,3,b))==8
                    for i,k in permutations(range(6),2):
                        d=(P[k]-P[i])%15
                        a=(class_difference(indices[i],indices[k],c,b%e,z%e,e)+s-j*P[i])%e
                        if z==0 and n<2:S[d,a]+=1
                        elif e==3:
                            M[d,a]+=1;M[d,a+3]+=1
                        else:M[d,a]+=1
                for key,v in S.items():
                    assert v%2==0;M[key]+=v//2
                assert M==Counter({(d,a):1 for d in range(15) for a in range(6)}),(z,j,b)
    print('All geometric class prescriptions, including the eight-element orbits, verified.',flush=True)

def verify_1r(primes):
    seen=set();N=0
    for row in csv.reader((BASE/'one_r_prime_certificates.csv').open()):
        q,g,w,*r=map(int,row)
        assert primes[q] and q%6==1 and 13<=q<=BOUND_1R and q not in seen
        verify_geo(PrimeField(q,g,w),r);seen.add(q);N+=1
    proper=set();powers=0
    rows=json.load((BASE/'one_r_power_certificates.json').open())
    for row in rows:
        q,p=row['q'],row['p'];r=row['r']
        assert primes[p] and p%6==5 and p*p==q<=BOUND_1R
        if not all(r):continue
        F=Field(dict(row,scalar_generator=row['g']))
        assert F.generator==row['g']
        verify_geo(F,r);proper.add(q);powers+=1
    def record(F):
        q=F.q
        if F.degree==1:assert q not in seen and primes[q] and q%6==1;seen.add(q)
        else:assert q not in proper;proper.add(q)
    for row in json.load((BASE/'one_r_previous_exceptions.json').open()):
        q=row['q'];g=row['scalar_generator'];w=row['w']
        F=PrimeField(q,g,w) if row['k']==1 else Field(row)
        B=[]
        if 'special' in row:
            for labels,xs in row['special']:B.append(([(t,z) for t,x in zip(labels,xs) for z in (x,F.sub(0,x))],2))
            tmp=row['generic']
        else:tmp=zip(row['quotient'],row['y'])
        for P,xs in tmp:B.append((list(zip(P,xs)),1))
        verify_1r_blocks(F,B,row['e']);record(F)
    for row in csv.reader((BASE/'one_r_new_exceptions.csv').open()):
        q,p,k,c0,c1,g,w,*x=map(int,row)
        F=PrimeField(q,g,w) if k==1 else Field(dict(q=q,p=p,k=2,modulus=[c0,c1,1],scalar_generator=g,w=w))
        if q%12==7:
            B=[(list(zip(P,x[i*6:(i+1)*6])),1) for i,P in enumerate(GEO_PROJ)]
        else:
            B=[]
            for i,P in enumerate(((0,2,8),(0,7,12))):
                B.append(([(t,z) for t,v in zip(P,x[3*i:3*i+3]) for z in (v,F.sub(0,v))],2))
            for i,P in enumerate(((0,1,2,4,5,11),(0,4,10,11,13,14))):
                B.append((list(zip(P,x[6+6*i:12+6*i])),1))
        verify_1r_blocks(F,B);record(F)
    assert seen=={p for p in range(13,BOUND_1R+1,6) if primes[p]}
    assert proper=={p*p for p in range(5,isqrt(BOUND_1R)+1,6) if primes[p]}|{49,343}
    print('1R: verified',len(seen),'prime fields and',len(proper)-2,'minimal proper prime powers, plus 49 and 343.',flush=True)
    print('Of these, geometric recipes cover',N,'prime fields and',powers,'proper prime powers.',flush=True)

def w_orbit_blocks(F,r,s,typ):
    v=F.power(F.generator,s);w=F.w_powers
    if typ==0:return [(a,F.mul(v,F.mul(z,x))) for a,z in [(0,1),(1,r)] for x in w]
    return [(a,F.mul(v,F.mul(z,w[(2*a)%3]))) for a in range(3) for z in (1,r)]

def verify_pr31(primes):
    seen=set()
    def verify(q,g,w,data):
        F=PrimeField(q,g,w);chi=F.character(10);C=Counter()
        for typ,(r,s) in zip((0,0,1),data):
            b=w_orbit_blocks(F,r,s,typ)
            diff=differences(F,3,b)
            assert len(diff)==len(set(diff))==30
            D=set(diff)
            assert all((a,F.mul(z,w)) in D for a,z in diff)
            C.update((a,chi(z)) for a,z in diff)
        assert C==Counter({(a,c):3 for a in range(3) for c in range(10)})
        assert q not in seen and q%60==31 and primes[q]
        seen.add(q)
    for row in csv.reader((BASE/'pr31_certificates.csv').open()):
        q,g,w,r,s,t=map(int,row);verify(q,g,w,[(r,0),(r,s),(r,t)])
    for row in csv.reader((BASE/'pr31_exception_certificates.csv').open()):
        q,g,w,*data=map(int,row);verify(q,g,w,list(zip(data[::2],data[1::2])))
    F=PrimeField(31,3,25);C=Counter()
    for row in csv.reader((BASE/'pr31_small_blocks.csv').open()):
        x=[int(x) for x in row if x!='']
        B=list(zip(x[1::2],x[::2]))
        C.update(differences(F,3,B))
    assert C==Counter({(a,z):1 for a in range(3) for z in range(1,31)})
    seen.add(31)
    assert seen=={p for p in range(31,BOUND_PR+1,60) if primes[p]}
    print('PR q=31 mod 60: verified',len(seen),'prime fields.',flush=True)

def verify_bounds():
    # PR: all three cyclic orders of the 32 admissible class tuples.
    A=set()
    for c in (1,3,7,9):
        for eps,a,b in product((0,1),(0,5),(0,5)):
            u,v=(2*c,4*c) if eps==0 else (4*c,2*c)
            t=((3*c+5*eps)%10,(u+a)%10,(v+b)%10)
            # Check that the unrotated tuple gives admissible scalar shifts.
            I=set(t);J={5,(5+c)%10,t[2],(t[1]+5)%10}
            assert len(I)==3 and len(J)==4
            assert any(len(I|{(x+s)%10 for x in I}|{(x+k)%10 for x in J})==10
                       and len({0,c%5,s%5,(c+s)%5,(t[0]+k)%5})==5
                       for s in range(10) for k in range(10))
            for i in range(3):A.add((c,)+t[i:]+t[:i])
    assert len(A)==96
    U=0
    for h in product(range(10),repeat=4):
        if not any(h):continue
        counts=Counter(sum(x*y for x,y in zip(h,t))%10 for t in A)
        assert len({counts[i] for i in (1,3,7,9)})==1
        assert len({counts[i] for i in (2,4,6,8)})==1
        a=counts[0]-counts[5]+counts[1]-counts[2]
        U+=abs(a)*(sum(bool(x) for x in h)-1)
    assert U==108672
    assert 96*BOUND_PR-40000>0 and (96*BOUND_PR-40000)**2>U*U*BOUND_PR
    # For the geometric block prescriptions, apply Cauchy Schwarz to the Fourier coefficients.
    degrees=(1,1,1,2)
    weights=[sum(d for d,i in zip(degrees,h) if i)-1 for h in product(range(6),repeat=4) if any(h)]
    assert sum(x*x for x in weights)==14255
    assert BOUND_1R-810>0 and (BOUND_1R-810)**2>161*14255*BOUND_1R
    U3=sum(sum(d for d,i in zip(degrees,h) if i)-1 for h in product(range(3),repeat=4) if any(h))
    assert U3==190
    assert (BOUND_1R-5*81)**2>U3**2*BOUND_1R
    # Sharpen the Cauchy--Schwarz estimate by evaluating the Fourier coefficients
    # of the actual eight-element orbits. Bound all square roots from above
    # rationally, so this numerical assertion does not depend on floating point.
    from geo_bounds import orbit, orbit_weight
    orbits=set()
    for (j,b),rows in geo.items():
        for target,*_ in rows.values():
            orbits.add(orbit(target,6,3,b))
    for (j,b),rows in cubic.items():
        for b6 in (b,b+3):
            for target,*_ in rows[:2]:
                orbits.add(orbit(target,6,0,b6))
    scale=10000
    for O in orbits:
        assert len(O)==8
        _,_,weights=orbit_weight(O)
        upper=0
        for sq,weight in weights.items():
            u=isqrt(sq*scale*scale)
            upper+=(u+(u*u!=sq*scale*scale))*weight
        assert upper<1182*len(O)*scale
    sharper=1398744
    assert sharper-810>0 and (sharper-810)**2>1182**2*sharper
    print('Exact Fourier bound: q >= 1,398,744 for all geometric prescriptions.',flush=True)
    print('Both theoretical bounds verified by exact arithmetic.',flush=True)

if __name__=='__main__':
    verify_bounds()
    verify_symbolic_geo()
    prime=sieve(BOUND_1R)
    verify_pr31(prime)
    verify_1r(prime)
    print('All class prescriptions and finite certificates passed.',flush=True)
