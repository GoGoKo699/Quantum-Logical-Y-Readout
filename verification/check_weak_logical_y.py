"""Check logical flips by binary elimination, and coarse vertex incidence directly."""
from collections import defaultdict, deque

def checks(L, parity):
    for r in range(L-1):
        for c in range(-1,L):
            if (r+c)%2 == parity:
                yield (r,c), {(i,j) for i in (r,r+1) for j in (c,c+1) if 0<=j<L}

def transpose(sites):
    return {(j,i) for i,j in sites}

def singles(L):
    def mask(sites, pauli):
        return sum(1<<(L*i+j) for i,j in sites
                   if (i>=j if pauli=="X" else j>=i))
    basis = {}
    def reduce_vector(v):
        while v and v.bit_length() in basis:
            v ^= basis[v.bit_length()]
        return v
    for p in (0,1):
        for _,sites in checks(L,p):
            v = reduce_vector(mask(transpose(sites),"Z") if p else mask(sites,"X"))
            if v:
                basis[v.bit_length()] = v
    # One X logical row flips the corner. Stabilizers translate within a support.
    found = {divmod(i,L) for i in range(L*L) if not reduce_vector(1^(1<<i))}
    assert found == {(0,0),(0,1),(1,0),(2,0)}
    print("single logical flips", L, sorted(found))

def graph(L,s,p):
    H=L//s
    def idx(x):
        return min(max(0,x)//s,H-1)
    raw = defaultdict(set)
    inc = defaultdict(set)
    for (r,c),sites in checks(L,p):
        vertex = idx(r),idx(c)
        if vertex[1]-vertex[0]>=2:
            raw[vertex] ^= sites
            for site in sites:
                inc[site] ^= {vertex}
    for j in range(1,L):
        inc[0,j]
    classes = defaultdict(set)
    for (i,j),ends in inc.items():
        if ends or i==0:
            assert i<j
            assert (i%s==0 and i//s<H) or (j%s==0 and j//s<H)
            classes[idx(i),idx(j),i==0,tuple(sorted(ends))].add((i,j))
    top,free,neighbors = set(),set(),defaultdict(set)
    vertex_sets = defaultdict(set)
    arm = set()
    for (_,_,is_top,ends),sites in classes.items():
        for v in ends:
            vertex_sets[v].update(sites)
        if is_top:
            arm.update(sites)
            if ends:
                assert len(ends)==1 and ends[0][0]==0
                top.add(ends[0])
            else:
                assert all(idx(j)<=2 for i,j in sites)
        elif len(ends)==1:
            v, = ends
            assert v[1]-v[0]<=3
            free.add(v)
        else:
            u,v = ends
            assert max(abs(x-y) for x,y in zip(u,v)) <= 1
            neighbors[u].add(v)
            neighbors[v].add(u)
    assert arm == {(0,j) for j in range(1,L)}
    assert raw == vertex_sets
    dist = dict.fromkeys(free,1)
    queue = deque(free)
    while queue:
        v = queue.popleft()
        for u in neighbors[v]:
            if u not in dist:
                dist[u] = dist[v]+1
                queue.append(u)
    assert all(v[1] <= 3+2*(dist[v]+1) for v in top if v in dist)
    return set().union(*classes.values())

for size in (5,7,11,31):
    singles(size)
for size,step in ((31,3),(63,4),(101,12),(129,13),(193,16)):
    left = graph(size,step,0)
    right = transpose(graph(size,step,1))
    assert not left & right
    assert (0,0) not in left | right
print("Both wedges, exact check products, disjoint signs and boundary distances passed.")
