"""Verify the finite part of the auxiliary-family theorem q = 13 mod 24."""
from collections import Counter
from pathlib import Path
from itertools import permutations
from math import comb
import csv
from verify_all_pr import sieve

LIMIT=7938049
P=((0,0,1,2,5,9),(0,0,2,3,6,10))

def verify():
    U=sum(comb(5,h)*3**h*(h-1) for h in range(1,6))
    assert U==2817
    # Positive root condition for Buratti--Pasotti's Q(4,5).
    assert LIMIT-5*4**4>0 and (LIMIT-5*4**4)**2>U*U*LIMIT
    primes=sieve(LIMIT)
    seen=set()
    source=Path(__file__).with_name('one_r_index4_certificates.csv')
    for row in csv.reader(source.open()):
        q,g,w,*x=map(int,row)
        assert primes[q] and q%24==13 and q not in seen and len(x)==12
        seen.add(q)
        assert w!=1 and pow(w,3,q)==1
        roots={pow(g,(q-1)//4*i,q):i for i in range(4)}
        assert len(roots)==4
        counts=Counter()
        for labels,coords in zip(P,(x[:6],x[6:])):
            for j,k in permutations(range(6),2):
                d=(labels[k]-labels[j])%15
                z=pow(w,-labels[j]%3,q)*(coords[k]-coords[j])%q
                counts[d,roots[pow(z,(q-1)//4,q)]]+=1
        assert counts==Counter({(d,i):1 for d in range(15) for i in range(4)})
    assert seen=={p for p in range(13,LIMIT+1,24) if primes[p]}
    print('Verified prime fields q = 13 mod 24:',len(seen))

if __name__=='__main__':
    verify()
