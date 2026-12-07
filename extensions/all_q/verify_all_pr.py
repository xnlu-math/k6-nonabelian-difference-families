"""Verify the full auxiliary-family spectrum q = 1 mod 60."""
from pathlib import Path
from itertools import permutations,product
from collections import Counter
import csv,json,math,sys

base=Path(__file__).resolve().parent
for parent in (base.parent,):
    if (parent/'verify_certificates.py').exists():
        sys.path.insert(0,str(parent))
        break
from verify_certificates import Field

LIMIT=20952263

def sieve(n):
    a=bytearray(b'\x01')*(n+1);a[0:2]=b'\0\0'
    for p in range(2,math.isqrt(n)+1):
        if a[p]:a[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    return a

def verify_bound():
    es=(6,6,2,6);degrees=(1,1,1,2)
    N=math.prod(es)
    U=sum(sum(d for d,j in zip(degrees,h) if j)-1
          for h in product(*(range(e) for e in es)) if any(h))
    assert (N,U)==(432,1225)
    assert LIMIT-5*N>0 and (LIMIT-5*N)**2>U*U*LIMIT
    perms=list(permutations((2,4,6,8)))
    U=0
    for h in product(range(10),repeat=4):
        if not any(h):continue
        count=Counter(sum(x*y for x,y in zip(h,p))%10 for p in perms)
        assert len({count[2*j] for j in range(1,5)})==1
        U+=abs(count[0]-count[2])*(sum(x!=0 for x in h)-1)
    assert U==109848
    assert 24*LIMIT-40000>0 and (24*LIMIT-40000)**2>U*U*LIMIT

def field_for(p,g,w):
    return Field(dict(p=p,k=1,q=p,modulus=None,scalar_generator=g,w=w))

def verify_mix(F,x):
    c=F.character(6);w=F.w_powers
    J={c(F.mul(F.mul(2,w[-a%3]),x[a])) for a in range(3)}
    assert len(J)==3
    M={c(F.mul(w[-a%3],op(x[(a+1)%3],x[a])))
       for a in range(3) for op in (F.add,F.sub)}
    assert M==set(range(6))
    return J

def verify_special(F,x,v):
    J=verify_mix(F,x)
    chi=F.character(10)
    w=F.w_powers
    D=[F.mul(z,t) for z in (1,v) for t in w]
    # Check the ordinary differences themselves, not the search's conditions.
    counts=Counter(chi(F.sub(b,a)) for a,b in permutations(D,2))
    assert len(counts)==5 and set(counts.values())=={6}
    assert len({j%2 for j in counts})==1
    assert {i%2 for i in J}=={1-next(iter(counts))%2}

def verify_original(F,x,y):
    J=verify_mix(F,x)
    chi=F.character(30)
    counts=Counter(chi(F.sub(b,a)) for a,b in permutations(y,2))
    assert counts==Counter({j:2 for j in range(30) if j%6 not in J})

def verify_prime_fields(primes):
    exceptions={int(row[0]):list(map(int,row)) for row in csv.reader((base/'pr_exception_certificates.csv').open())}
    # q=541 uses a non-geometric mixed block and the two cube-root orbits.
    checked=set()
    for row in csv.reader((base/'pr_prime_certificates.csv').open()):
        q,g,w,r,v,s=map(int,row)
        assert q not in checked and primes[q] and q%60==1
        checked.add(q)
        if q==541:
            F=field_for(q,g,w)
            verify_special(F,[2,6,70],525)
        elif not (r and v):
            _,g,w,x0,x1,x2,*y=exceptions.pop(q)
            F=field_for(q,g,w)
            verify_original(F,[x0,x1,x2],y)
        else:
            # The prime-field checks avoid constructing a polynomial-basis field.
            assert pow(w,3,q)==1 and w!=1
            c6={pow(g,(q-1)//6*i,q):i for i in range(6)}
            c10={pow(g,(q-1)//10*i,q):i for i in range(10)}
            assert len(c6)==6 and len(c10)==10
            x=[s,s*r%q,s*r*r%q]
            J={c6[pow(2*pow(w,-a%3,q)*x[a]%q,(q-1)//6,q)] for a in range(3)}
            assert len(J)==3
            M={c6[pow(pow(w,-a%3,q)*(x[(a+1)%3]+sign*x[a])%q,(q-1)//6,q)]
               for a in range(3) for sign in (-1,1)}
            assert M==set(range(6))
            D=[z*pow(w,a,q)%q for z in (1,v) for a in range(3)]
            # Six representatives of each of five classes; every ordinary difference counted.
            C=Counter(c10[pow((b-a)%q,(q-1)//10,q)] for a,b in permutations(D,2))
            assert len(C)==5 and set(C.values())=={6}
            assert len({i%2 for i in C})==1 and {i%2 for i in J}=={1-next(iter(C))%2}
    assert not exceptions
    assert checked=={p for p in range(61,LIMIT+1,60) if primes[p]}
    print('Verified prime fields:',len(checked),flush=True)

def verify_power_fields(primes):
    exceptions={r['q']:r for r in json.loads((base/'pr_power_exception_certificates.json').read_text())}
    orbit_exceptions={r['q']:r for r in json.loads((base/'pr_w_orbit_certificates.json').read_text())}
    checked=set()
    for row in json.loads((base/'pr_power_certificates.json').read_text()):
        p,k,q=row['p'],row['k'],row['q']
        assert primes[p] and q==p**k and q%60==1 and q<=LIMIT
        assert all(pow(p,i,60)!=1 for i in range(1,k))
        assert q not in checked
        checked.add(q)
        F=Field(dict(row,scalar_generator=row['g']))
        if row['r'] and row['v']:
            r,s=row['r'],row['s']
            verify_special(F,[s,F.mul(s,r),F.mul(s,F.mul(r,r))],row['v'])
        elif q in exceptions:
            e=exceptions.pop(q);verify_original(F,e['x'],e['y'])
        else:
            e=orbit_exceptions.pop(q)
            # Expand using one representative from each coset of <w> in C_0^(40).
            scalar_set=sorted({F.power(F.generator,40*i) for i in range((q-1)//40)})
            remaining=set(scalar_set);reps=[]
            while remaining:
                m=min(remaining);reps.append(m)
                remaining.difference_update(F.mul(m,w) for w in F.w_powers)
            counts=Counter()
            for B in e['blocks']:
                for m in reps:
                    for (a,x),(b,y) in permutations(B,2):
                        counts[((b-a)%3,F.mul(F.w_powers[-a%3],F.mul(m,F.sub(y,x))))]+=1
            assert counts==Counter({(a,x):1 for a in range(3) for x in range(1,q)})
    assert not exceptions and not orbit_exceptions
    expected=set()
    for p in range(7,math.isqrt(LIMIT)+1):
        if not primes[p]:continue
        k=1
        while pow(p,k,60)!=1:k+=1
        if k>1 and p**k<=LIMIT:expected.add(p**k)
    assert checked==expected
    print('Verified minimal proper prime powers:',len(checked),flush=True)

if __name__=='__main__':
    verify_bound()
    primes=sieve(LIMIT)
    verify_prime_fields(primes)
    verify_power_fields(primes)
    print('All certificates and both character-sum bounds verified.')
