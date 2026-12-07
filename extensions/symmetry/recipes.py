from pathlib import Path
import csv
BASE=Path(__file__).resolve().parent
GEO_PROJ=((0,0,1,4,6,14),(0,0,2,5,9,12),(0,0,7,9,11,14))
CUBIC_PROJ=((0,4,8),(0,3,9),(0,1,2,3,5,10))

def read_recipes():
    geo={}
    for row in csv.reader((BASE/'geo_orbit8_recipes.csv').open()):
        j,b,z,b2,n,kind,*a=map(int,row)
        geo.setdefault((j,b),{})[n]=(tuple(a[:4]),a[4],tuple(a[5:]))
    cubic={}
    rows=list(csv.reader((BASE/'cubic_nonzero_recipes.csv').open()))
    for row in rows[1:]:
        j,b,*a=map(int,row)
        rec=[]
        for i,B in enumerate((a[:6],a[6:12])):
            c,u,s,*p=B
            c=c if c%2==0 else c+3
            u=u if u%2==0 else u+3
            s=s if s%2==i else s+3
            rec.append(((c,u,(u+3)%6,2*u%6),s,tuple(p)))
        B=a[12:]
        rec.append((tuple(B[:4]),B[4],tuple(B[5:])))
        cubic[j,b]=rec
    return geo,cubic
geo,cubic=read_recipes()

def selected(q,j,b):
    return [geo[j,b][i] for i in range(3)] if q%12==7 else cubic[j%3,b%3]

def orbit_tag(target,e,z,b):
    c,u,v,h=target; out={}
    for k in range(4):
        out[c,u,v,h]=(k,0)
        out[(c+z)%e,(v+z)%e,(u+z)%e,h]=(k,1)
        c,u,v,h=(u-v)%e,(z+b-v)%e,(b+c-v)%e,(b+h-2*v)%e
    return out
