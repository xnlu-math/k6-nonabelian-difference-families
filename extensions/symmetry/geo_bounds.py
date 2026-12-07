from itertools import product
from functools import lru_cache
from math import sqrt,ceil,isqrt
from collections import Counter
# z = index(-1), b = index(2).  T(r)=(r-1)/(r+1), N(r)=-r.
def transform(p,e,z,b):
    c,u,v,h=p
    return ((u-v)%e,(z+b-v)%e,(b+c-v)%e,(b+h-2*v)%e)
def negate(p,e,z):
    c,u,v,h=p
    return ((c+z)%e,(v+z)%e,(u+z)%e,h)
@lru_cache(None)
def orbit(p,e,z,b):
    o=set();q=p
    for i in range(4):
        o.add(q);o.add(negate(q,e,z));q=transform(q,e,z,b)
    return tuple(sorted(o))
# sixth roots of unity encoded as A+B*zeta_6, whose squared norm is A^2+AB+B^2.
ROOT=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
FREQ=list(product(range(6),repeat=4))[1:]
W=[(int(h[0]!=0)+int(h[1]!=0)+int(h[2]!=0)+2*int(h[3]!=0)-1) for h in FREQ]
@lru_cache(None)
def orbit_weight(O,e=6):
    if e!=6:raise NotImplementedError
    n=len(O); counter=Counter()
    for k,w in zip(FREQ,W):
        if not w:continue
        a=b=0
        for p in O:
            zeta=ROOT[sum(x*y for x,y in zip(k,p))%6]
            a+=zeta[0];b+=zeta[1]
        counter[a*a+a*b+b*b]+=w
    # rigorous rational upper bound using rational ceilings of square roots
    scale=10000
    U=sum((isqrt(m*scale*scale)+(isqrt(m*scale*scale)**2!=m*scale*scale))*w for m,w in counter.items())
    # Return U/n with integer upper bound and a sufficient q threshold.
    S=scale*n
    E=U/S
    B=ceil(((E+sqrt(E*E+4*5*6**4/n))/2)**2)
    while (S*B-5*6**4*scale)<=0 or (S*B-5*6**4*scale)**2<=U*U*B:
        B+=1
    return B, E, counter
if __name__=='__main__':
    for z in (3,0):
        print('z',z)
        for b in range(6):
            O={orbit(p,6,z,b) for p in product(range(6),repeat=4)}
            if z==0:
                # allowed sign pattern: r class even, r±1 differ by3 and r²+1 class twice u
                O={orbit((c,u,(u+3)%6,2*u%6),6,z,b) for c in [0,2,4] for u in range(6)}
            vals=[(orbit_weight(o)[0],len(o),o) for o in O]
            print(b, len(O), 'max',max(vals)[0], 'min',min(vals)[0], Counter(v[1] for v in vals))
