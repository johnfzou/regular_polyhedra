"""Infinite polyhedra whose faces are infinite (helices, zigzags): translations and tiling out.

A face is cut into its 3-edge pieces (a, v, b, c). Two consecutive edges of a face (a corner) lie in no other face,
so the pieces join up again into whole faces, and pieces can be moved by the polyhedron's translations.
Also: align(), the isometry that puts one patch onto another with the same skeleton."""
import itertools, math
def sub(a,b): return [a[0]-b[0],a[1]-b[1],a[2]-b[2]]
def add(a,b): return [a[0]+b[0],a[1]+b[1],a[2]+b[2]]
def norm(a): return math.sqrt(a[0]**2+a[1]**2+a[2]**2)
def key(p): return tuple(round(x*100) for x in p)

def verts(d): return [d['V'][i:i+3] for i in range(0,len(d['V']),3)]
def pieces(d):
    out=[]
    for f in d['F']:
        v=f['v']; n=len(v)
        if f['c']: out+= [tuple(v[(k+j)%n] for j in range(4)) for k in range(n)]
        else: out+= [tuple(v[k:k+4]) for k in range(n-3)]
    return out
def degree(d):
    deg=[0]*(len(d['V'])//3)
    for k in range(0,len(d['E']),2): deg[d['E'][k]]+=1; deg[d['E'][k+1]]+=1
    return deg
def piece_trust(d):
    """radius inside which every vertex has all its edges and lies in all its faces"""
    V=verts(d); deg=degree(d); q=max(deg)
    cnt=[0]*len(V)
    for f in d['F']:
        for x in f['v']: cnt[x]+=1
    qf=max(cnt)
    return min([norm(V[j]) for j in range(len(V)) if deg[j]<q or cnt[j]<qf] or [99])

class Points:
    def __init__(s): s.V=[]; s.grid={}
    def add(s,p):
        c=tuple(math.floor(x*10) for x in p)
        for d in itertools.product((-1,0,1),repeat=3):
            for i in s.grid.get((c[0]+d[0],c[1]+d[1],c[2]+d[2]),()):
                if norm(sub(s.V[i],p))<0.02: return i
        s.V.append(list(p)); s.grid.setdefault(c,[]).append(len(s.V)-1); return len(s.V)-1

def translations(d, trust):
    V=verts(d); P=pieces(d)
    have={tuple(key(V[i]) for i in p) for p in P}; have|={t[::-1] for t in have}
    src=[[V[i] for i in p] for p in P if all(norm(V[i])<=trust for i in p)]
    cands=sorted({tuple(v) for v in V if 0.5<norm(v)<=3.0}, key=lambda t:(round(norm(t),4),t))
    good=[]
    for T in cands:
        hits=0; ok=True
        for pts in src:
            q=[add(p,list(T)) for p in pts]
            if max(norm(x) for x in q)>trust: continue
            if tuple(key(x) for x in q) in have: hits+=1
            else: ok=False; break
        if ok and hits>=6: good.append(list(T))
    basis=[]
    for T in good:
        M=basis+[T]
        if len(M)==1: basis.append(T); continue
        if len(M)==2:
            c=[M[0][1]*T[2]-M[0][2]*T[1],M[0][2]*T[0]-M[0][0]*T[2],M[0][0]*T[1]-M[0][1]*T[0]]
            if norm(c)>1e-3*norm(T)*norm(M[0]): basis.append(T)
        elif len(M)==3:
            a,b=basis; det=a[0]*(b[1]*T[2]-b[2]*T[1])-a[1]*(b[0]*T[2]-b[2]*T[0])+a[2]*(b[0]*T[1]-b[1]*T[0])
            if abs(det)>1e-3: basis.append(T)
    return basis

def tile(d, basis, trust, R):
    """faces (vertex lists, closed flag) out to radius R (pieces touching the R-ball), joined from moved pieces"""
    V=verts(d); src=[[V[i] for i in p] for p in pieces(d) if all(norm(V[i])<=trust for i in p)]
    pts=Points(); seen=set(); pcs=[]
    lim=R+trust+1
    rng=[range(-(int(lim/norm(b))+2), int(lim/norm(b))+3) for b in basis]
    for ns in itertools.product(*rng):
        T=[0,0,0]
        for n,b in zip(ns,basis): T=add(T,[n*x for x in b])
        if norm(T)>lim: continue
        for p in src:
            q=[add(x,T) for x in p]
            if min(norm(x) for x in q)>R: continue
            idx=tuple(pts.add(x) for x in q)
            k=min(idx,idx[::-1])
            if k in seen: continue
            seen.add(k); pcs.append(idx)
    start={}
    for i,p in enumerate(pcs):
        start.setdefault(p[:3],[]).append((i,p)); start.setdefault(p[::-1][:3],[]).append((i,p[::-1]))
    used=set(); faces=[]
    for i,p in enumerate(pcs):
        if i in used: continue
        used.add(i); seq=list(p); closed=False
        while True:                                   # forward
            nx=[x for x in start.get(tuple(seq[-3:]),()) if x[0]!=i or len(seq)>4]
            nx=[x for x in nx if x[0] not in used or (x[0]==i)]
            if not nx: break
            j,q=nx[0]
            if j==i: closed=True; break
            used.add(j); seq.append(q[3])
        if closed:
            seq=seq[:-3] if seq[-3:]==seq[:3] else seq
        else:
            while True:                               # backward
                nx=[x for x in start.get(tuple(seq[:3][::-1]),()) if x[0] not in used]
                if not nx: break
                j,q=nx[0]; used.add(j); seq.insert(0,q[3])
        faces.append((seq,closed))
    return pts.V, faces

def check(V, faces, deg_q, r):
    """every vertex within r has deg_q edges, every edge with both ends within r lies in exactly 2 faces"""
    E={}
    for seq,closed in faces:
        n=len(seq)
        for k in range(n if closed else n-1):
            a,b=seq[k],seq[(k+1)%n]; E.setdefault((min(a,b),max(a,b)),0); E[(min(a,b),max(a,b))]+=1
    deg=[0]*len(V)
    for (a,b) in E: deg[a]+=1; deg[b]+=1
    bad=sum(1 for i,v in enumerate(V) if norm(v)<=r and deg[i]!=deg_q)
    bad+=sum(1 for (a,b),c in E.items() if norm(V[a])<=r and norm(V[b])<=r and c!=2)
    return bad

def _inv(m):
    a,b,c=m[0];d,e,f=m[1];g,h,i=m[2]
    det=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    if abs(det)<1e-6: return None
    return [[(e*i-f*h)/det,(c*h-b*i)/det,(b*f-c*e)/det],[(f*g-d*i)/det,(a*i-c*g)/det,(c*d-a*f)/det],[(d*h-e*g)/det,(b*g-a*h)/det,(a*e-b*d)/det]]

def align(d, ref, r=2.9):
    """isometry (3x3, maybe a reflection) taking d's vertices onto ref's (both centred on their base vertex at the
    origin), or None. Fixed by three non-coplanar vertices near the origin, matched by distances."""
    A=[v for v in verts(d) if norm(v)<=r]; B=[v for v in verts(ref) if norm(v)<=r]
    if len(A)!=len(B): return None
    near=sorted((v for v in A if norm(v)>1e-6), key=norm)
    tri=None
    for t in itertools.combinations(near[:12],3):
        if _inv([[t[j][i] for j in range(3)] for i in range(3)]): tri=t; break
    if tri is None: return None
    cand=[[w for w in B if abs(norm(w)-norm(v))<0.01] for v in tri]
    dist=lambda p,q: norm(sub(p,q))
    Bp=Points()
    for v in B: Bp.add(v)
    def onto(v):
        n0=len(Bp.V); i=Bp.add(v)
        if i==n0:
            Bp.V.pop(); Bp.grid[tuple(math.floor(x*10) for x in v)].remove(i); return False
        return True
    Xi=_inv([[tri[j][i] for j in range(3)] for i in range(3)])
    for w0 in cand[0]:
        for w1 in cand[1]:
            if abs(dist(w0,w1)-dist(tri[0],tri[1]))>0.01: continue
            for w2 in cand[2]:
                if abs(dist(w0,w2)-dist(tri[0],tri[2]))>0.01 or abs(dist(w1,w2)-dist(tri[1],tri[2]))>0.01: continue
                Y=[[(w0,w1,w2)[j][i] for j in range(3)] for i in range(3)]
                M=[[sum(Y[i][k]*Xi[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
                mv=lambda v: [sum(M[i][k]*v[k] for k in range(3)) for i in range(3)]
                if all(onto(mv(v)) for v in A): return M
    return None
