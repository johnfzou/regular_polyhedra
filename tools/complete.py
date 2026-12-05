"""Extend closed-face infinite polyhedra by their own translation symmetry."""
import itertools, math
def sub(a,b): return [a[0]-b[0],a[1]-b[1],a[2]-b[2]]
def add(a,b): return [a[0]+b[0],a[1]+b[1],a[2]+b[2]]
def norm(a): return math.sqrt(a[0]**2+a[1]**2+a[2]**2)
def key(p): return tuple(round(x*200) for x in p)   # 0.005 grid

def translations(d, trust):
    V=[d['V'][i:i+3] for i in range(0,len(d['V']),3)]
    vk={key(v) for v in V}
    E={frozenset((key(V[d['E'][k]]),key(V[d['E'][k+1]]))) for k in range(0,len(d['E']),2)}
    Fk={frozenset(key(V[x]) for x in f['v']) for f in d['F']}
    allf=[(f,[V[x] for x in f['v']]) for f in d['F']]
    cands=sorted({tuple(V[j]) for j in range(len(V)) if 0.5<norm(V[j])<=2.6}, key=lambda t:(round(norm(t),4),t))
    good=[]
    for T in cands:
        ok=True; hits=0
        for f,P in allf:
            pts=[add(p,list(T)) for p in P]
            k=frozenset(key(p) for p in pts)
            if k in Fk: hits+=1
            elif max(norm(p) for p in pts)<=trust and max(norm(p) for p in P)<=trust+5: ok=False; break
        if ok and hits>=3:
            # overlay test: data faces plus shifted faces must never put an edge in more than 2 faces
            cnt={}
            faces={frozenset(key(p) for p in P): P for f,P in allf}
            for f,P in allf:
                Q=[add(p,list(T)) for p in P]; faces.setdefault(frozenset(key(p) for p in Q), Q)
            for k,P in faces.items():
                n=len(P)
                for i in range(n):
                    e=frozenset((key(P[i]),key(P[(i+1)%n])))
                    cnt[e]=cnt.get(e,0)+1
            if max(cnt.values())<=2: good.append(list(T))
    basis=[]
    for T in good:
        if len(basis)==0: basis.append(T)
        elif len(basis)==1:
            c=[basis[0][1]*T[2]-basis[0][2]*T[1],basis[0][2]*T[0]-basis[0][0]*T[2],basis[0][0]*T[1]-basis[0][1]*T[0]]
            if norm(c)>1e-3*norm(T)*norm(basis[0]): basis.append(T)
        elif len(basis)==2:
            a,b=basis; det=a[0]*(b[1]*T[2]-b[2]*T[1])-a[1]*(b[0]*T[2]-b[2]*T[0])+a[2]*(b[0]*T[1]-b[1]*T[0])
            if abs(det)>1e-3: basis.append(T)
    return basis

def extend(d, R, trust):
    """Return number of faces added so that every face touching the R-ball exists."""
    V=[d['V'][i:i+3] for i in range(0,len(d['V']),3)]
    basis=translations(d, trust)
    src=[f for f in d['F'] if all(norm(V[x])<=trust for x in f['v'])]
    grid={}
    def cell(p): return tuple(int(math.floor(x/0.1)) for x in p)
    def find(p):
        c=cell(p)
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                for dz in (-1,0,1):
                    for i in grid.get((c[0]+dx,c[1]+dy,c[2]+dz),()):
                        if norm(sub(V[i],p))<0.02: return i
        return None
    def addv(p):
        i=find(p)
        if i is None:
            i=len(V); V.append([round(x,3) for x in p]); grid.setdefault(cell(p),[]).append(i)
        return i
    for i,v in enumerate(V): grid.setdefault(cell(v),[]).append(i)
    have={frozenset(f['v']) for f in d['F']}
    added=0
    rngs=[range(-m, m+1) for m in (int((R+trust+1)/norm(b))+2 for b in basis)]
    for ns in itertools.product(*rngs):
        T=[0,0,0]
        for n,b in zip(ns,basis): T=add(T,[n*x for x in b])
        if norm(T)>R+trust+1: continue
        for f in src:
            pts=[add(V[x],T) for x in f['v']]
            if min(norm(p) for p in pts)>R+1e-6: continue
            idx=[find(p) for p in pts]
            if None not in idx and frozenset(idx) in have: continue
            nv=[addv(p) for p in pts]
            if frozenset(nv) in have: continue
            have.add(frozenset(nv))
            g=dict(f); g['v']=nv
            if 'ins' in f: g['ins']=[round(x+T[c%3],3) for c,x in enumerate(f['ins'])]
            d['F'].append(g); added+=1
    d['V']=[x for v in V for x in v]
    es=set()
    for f in d['F']:
        n=len(f['v'])
        for i in range(n if f['c'] else n-1):
            a,b=f['v'][i],f['v'][(i+1)%n]; es.add((min(a,b),max(a,b)))
    d['E']=[x for e in sorted(es) for x in e]
    return basis, added

def face_trust(d):
    """Radius inside which every vertex already has its full set of faces."""
    V=[d['V'][i:i+3] for i in range(0,len(d['V']),3)]
    cnt=[0]*len(V)
    for f in d['F']:
        for x in f['v']: cnt[x]+=1
    q=max(cnt)
    return min([norm(V[j]) for j in range(len(V)) if cnt[j]<q] or [99]), q

def check(d, R):
    V=[d['V'][i:i+3] for i in range(0,len(d['V']),3)]
    cnt=[0]*len(V)
    for f in d['F']:
        for x in f['v']: cnt[x]+=1
    q=max(cnt)
    return sum(1 for j in range(len(V)) if norm(V[j])<=R+1e-6 and cnt[j]<q)
