"""T230 exact chain map from the T229 orientation cover to the T224 two-sheet target.

The two orientation lifts of every interface face are filled separately:
positive lift in D_- and negative lift in D_+. Both lifted edge classes map
to the same shared Johnson diagonal. All chains have integral coefficients.
"""
from collections import Counter, defaultdict
from itertools import combinations

FACES = [["001101","001011","000111"],["001110","001101","001011"],["010011","001011","000111"],["010101","001101","000111"],["010110","001110","000111"],["010110","010101","000111"],["010110","010101","010011"],["011001","010101","010011"],["011010","010011","001011"],["011010","010110","001110"],["011010","011001","001011"],["011100","001110","001101"],["011100","011001","001101"],["011100","011001","010101"],["011100","011010","010110"],["100011","010011","000111"],["100101","010101","001101"],["100101","100011","000111"],["100110","001110","000111"],["100110","100101","000111"],["101001","011001","001011"],["101001","011001","001101"],["101001","100011","001011"],["101001","100101","100011"],["101010","001110","001011"],["101010","011010","001110"],["101010","100011","001011"],["101010","100110","100011"],["101100","011100","001110"],["101100","100101","001101"],["101100","100110","001110"],["101100","101001","001101"],["101100","101010","100110"],["101100","101010","101001"],["110001","011001","010011"],["110001","100011","010011"],["110001","100101","010101"],["110001","101001","100101"],["110010","010110","010011"],["110010","011010","010011"],["110010","100110","010110"],["110010","100110","100011"],["110010","101010","011010"],["110010","110001","100011"],["110100","011100","010101"],["110100","011100","010110"],["110100","100110","010110"],["110100","100110","100101"],["110100","101100","100101"],["110100","110001","010101"],["110100","110010","110001"],["111000","011010","011001"],["111000","011100","011010"],["111000","101010","101001"],["111000","101100","011100"],["111000","110001","011001"],["111000","110001","101001"],["111000","110010","101010"],["111000","110100","101100"],["111000","110100","110010"]]
BITS = tuple("".join("1" if i in s else "0" for i in range(6))
             for s in combinations(range(6), 3))

def wt(v):
    return v.count("1")

def flip(v, i):
    return v[:i] + ("0" if v[i] == "1" else "1") + v[i+1:]

def comp(v):
    return "".join("1" if x == "0" else "0" for x in v)

def ek(a, b):
    return tuple(sorted((a, b)))

def edge_chain(cycle):
    out = Counter()
    for a, b in zip(cycle, cycle[1:] + cycle[:1]):
        out[ek(a,b)] += 1 if a < b else -1
    return Counter({e:c for e,c in out.items() if c})

def add_edge_chains(*chains):
    out = Counter()
    for ch in chains:
        out.update(ch)
    return Counter({e:c for e,c in out.items() if c})

def canonical_square(x, a, b):
    i,j = sorted((a,b))
    base = list(x)
    base[i] = base[j] = "0"
    v00 = "".join(base)
    v10 = flip(v00, i)
    v01 = flip(v00, j)
    v11 = flip(v10, j)
    return (v00, v10, v11, v01)

def cycle_sign(cycle, reference):
    n=len(reference)
    for k in range(n):
        if tuple(cycle)==tuple(reference[k:]+reference[:k]):
            return 1
    rev=list(reversed(reference))
    for k in range(n):
        if tuple(cycle)==tuple(rev[k:]+rev[:k]):
            return -1
    raise AssertionError(("not the same oriented cell",cycle,reference))

def square_for_swap(start, a, b):
    path=(start, flip(start,a), flip(flip(start,a),b), flip(start,b))
    q=canonical_square(start,a,b)
    sign=cycle_sign(list(path),list(q))
    # Every square used in the lower contraction stays in the weight <= 3 side.
    assert max(map(wt,q)) <= 3
    return q,sign

def edge_contraction_squares(u,v):
    """Fill [u,v]+P(v)-P(u), where P(x) deletes 1-bits in index order."""
    diff=[i for i in range(6) if u[i]!=v[i]]
    assert len(diff)==1
    i=diff[0]
    word=[i]+[j for j in range(6) if v[j]=="1"]
    squares=[]
    if u[i]=="0":  # add i, then delete v; bubble its deletion next to its addition
        pos=word.index(i,1)
        while pos>1:
            k=pos-1
            a,b=word[k],word[k+1]
            start=u
            for z in word[:k]:
                start=flip(start,z)
            q,sgn=square_for_swap(start,a,b)
            squares.append((q,sgn))
            word[k],word[k+1]=word[k+1],word[k]
            pos-=1
        assert word[:2]==[i,i]
        assert word[2:]==[j for j in range(6) if u[j]=="1"]
    else:  # delete i, then move it to its sorted place in P(u)
        pos=0
        while pos+1<len(word) and word[pos+1]<i:
            k=pos
            a,b=word[k],word[k+1]
            start=u
            for z in word[:k]:
                start=flip(start,z)
            q,sgn=square_for_swap(start,a,b)
            squares.append((q,sgn))
            word[k],word[k+1]=word[k+1],word[k]
            pos+=1
        assert word==[j for j in range(6) if u[j]=="1"]
    return squares

def add_cell(chain, cycle, coeff=1):
    """Normalize an oriented triangle/square into its canonical cell generator."""
    cycle=tuple(cycle)
    if len(cycle)==3:
        ref=tuple(sorted(cycle))
        sign=cycle_sign(list(cycle),list(ref))
        key=("tri",ref)
    elif len(cycle)==4:
        varying=[i for i in range(6) if len({v[i] for v in cycle})>1]
        assert len(varying)==2
        q=canonical_square(cycle[0],varying[0],varying[1])
        ref=tuple(q)
        sign=cycle_sign(list(cycle),list(ref))
        key=("sq",tuple(sorted(cycle)))
    else:
        raise AssertionError("only 2-cells are allowed")
    chain[key]+=coeff*sign
    if chain[key]==0:
        del chain[key]

def chain_boundary(chain):
    out=Counter()
    for (kind,_),coeff in chain.items():
        if kind=="tri":
            a,b,c=_
            for e,value in edge_chain((a,b,c)).items():
                out[e] += value*coeff
        else:
            q=canonical_square_from_set(_)
            for e,value in edge_chain(q).items():
                out[e] += value*coeff
    return Counter({e:c for e,c in out.items() if c})

def canonical_square_from_set(vertices):
    verts=list(vertices)
    varying=[i for i in range(6) if len({v[i] for v in verts})>1]
    assert len(varying)==2
    i,j=sorted(varying)
    base=list(verts[0]); base[i]=base[j]="0"
    v00="".join(base); v10=flip(v00,i); v01=flip(v00,j); v11=flip(v10,j)
    assert set((v00,v10,v11,v01))==set(verts)
    return (v00,v10,v11,v01)

def lower_fill(face_cycle):
    """Integral filling of a Johnson triangle entirely inside D_-."""
    chain=Counter()
    loop=[]
    for u,v in zip(face_cycle,face_cycle[1:]+face_cycle[:1]):
        assert wt(u)==wt(v)==3 and sum(a!=b for a,b in zip(u,v))==2
        low="".join("1" if a==b=="1" else "0" for a,b in zip(u,v))
        assert wt(low)==2
        add_cell(chain,(low,u,v),1)
        if not loop:
            loop=[u,low,v]
        else:
            assert loop[-1]==u
            loop.extend((low,v))
    assert loop[0]==loop[-1]
    for u,v in zip(loop,loop[1:]):
        for q,sgn in edge_contraction_squares(u,v):
            add_cell(chain,q,sgn)
    assert chain_boundary(chain)==edge_chain(face_cycle)
    # All cells are genuinely in the lower T224 sheet.
    for (kind,verts),coeff in chain.items():
        if kind=="tri":
            assert sorted(map(wt,verts))==[2,3,3]
        else:
            assert max(map(wt,verts))<=3
    return chain

def upper_fill(face_cycle):
    """Complement-conjugate filling, entirely inside D_+."""
    lower=lower_fill([comp(v) for v in face_cycle])
    out=Counter()
    for (kind,verts),coeff in lower.items():
        reference=tuple(verts) if kind=="tri" else canonical_square_from_set(verts)
        transformed=tuple(comp(v) for v in reference)
        add_cell(out,transformed,coeff)
    assert chain_boundary(out)==edge_chain(face_cycle)
    for (kind,verts),coeff in out.items():
        if kind=="tri":
            assert sorted(map(wt,verts))==[3,3,4]
        else:
            assert min(map(wt,verts))>=3
    return out

class DSU:
    def __init__(self): self.p={}
    def find(self,x):
        self.p.setdefault(x,x)
        if self.p[x]!=x: self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b: self.p[b]=a

def audit():
    faces=[tuple(sorted(f)) for f in FACES]
    assert len(faces)==60 and len(set(faces))==60
    edge_inc=defaultdict(list)
    for fi,(a,b,c) in enumerate(faces):
        for e,k in ((ek(b,c),1),(ek(a,c),-1),(ek(a,b),1)):
            edge_inc[e].append((fi,k))
    assert len(edge_inc)==90 and all(len(x)==2 for x in edge_inc.values())
    assert set(edge_inc)=={ek(a,b) for a,b in combinations(BITS,2)
                           if sum(x!=y for x,y in zip(a,b))==2}

    # T229 orientation-cover corner quotient.
    corners=DSU()
    for fi,f in enumerate(faces):
        for s in (-1,1):
            for v in f: corners.find((fi,s,v))
    edge_germs=DSU()
    for e,inc in edge_inc.items():
        (f,cf),(g,cg)=inc
        t=-cf*cg
        for s in (-1,1):
            for v in e: corners.union((f,s,v),(g,s*t,v))
            edge_germs.union((f,s,e),(g,s*t,e))
    vertex_roots={corners.find((fi,s,v)) for fi,f in enumerate(faces)
                  for s in (-1,1) for v in f}
    edge_roots={edge_germs.find((fi,s,e)) for e,inc in edge_inc.items()
                for fi,_ in inc for s in (-1,1)}
    assert len(vertex_roots)==40 and len(edge_roots)==180
    edge_projection=defaultdict(set)
    for e,inc in edge_inc.items():
        for fi,_ in inc:
            for s in (-1,1):
                edge_projection[edge_germs.find((fi,s,e))].add(e)
    assert all(len(x)==1 for x in edge_projection.values())
    assert len({next(iter(x)) for x in edge_projection.values()})==90
    multiplicity=Counter(next(iter(x)) for x in edge_projection.values())
    assert set(multiplicity.values())=={2}

    # T224 target: 20 interface vertices, 90 shared diagonals.
    interface=set(edge_inc)
    assert len(interface)==90 and len({v for e in interface for v in e})==20
    lower_fillings={}; upper_fillings={}
    lower_total=Counter(); upper_total=Counter()
    for fi,f in enumerate(faces):
        fm=lower_fill(f)
        fp=upper_fill(f)
        lower_fillings[fi]=fm; upper_fillings[fi]=fp
        lower_total.update(fm); upper_total.update(fp)
    lower_total=Counter({k:v for k,v in lower_total.items() if v})
    upper_total=Counter({k:v for k,v in upper_total.items() if v})

    # Define the cellular chain map on lifted cells:
    # vertices -> common interface vertices; both edge lifts -> shared diagonal;
    # + face lift -> lower filling, - face lift -> upper filling.
    face_map_checks=0
    for fi,f in enumerate(faces):
        base_boundary=edge_chain(f)
        for s in (-1,1):
            mapped_boundary=Counter()
            for e,inc in edge_inc.items():
                if any(j==fi for j,_ in inc):
                    # This is the lifted edge germ on the chosen face lift.
                    germ=edge_germs.find((fi,s,e))
                    assert next(iter(edge_projection[germ]))==e
                    if e in base_boundary:
                        mapped_boundary[e]+=base_boundary[e]
            mapped_boundary=Counter({e:c for e,c in mapped_boundary.items() if c})
            assert mapped_boundary==base_boundary
            face_image=lower_fillings[fi] if s==1 else upper_fillings[fi]
            assert chain_boundary(face_image)==mapped_boundary
            face_map_checks+=1
    assert face_map_checks==120

    # Orientation-cover fundamental cycle maps to the signed difference of sheet fillings.
    image_fundamental=Counter()
    for fi in range(len(faces)):
        image_fundamental.update(lower_fillings[fi])
        image_fundamental.subtract(upper_fillings[fi])
    image_fundamental=Counter({k:v for k,v in image_fundamental.items() if v})
    assert chain_boundary(image_fundamental)=={}
    # A0 contains lower original squares, but no new interface triangles and no upper cells.
    relative_image={k:v for k,v in image_fundamental.items()
                    if not (k[0]=="sq" and max(map(wt,k[1]))<=3)}
    assert relative_image, "the relative image of the orientation class must be nonzero"
    # Since D is 2-dimensional, C3(D,A0)=0: a nonzero relative 2-cycle is nonzero in H2.
    relative_l1=sum(abs(v) for v in relative_image.values())
    relative_support=len(relative_image)

    # Sheet separation and boundary agreement.
    assert all(all(wt(v)<=3 for v in verts) for (kind,verts),c in lower_total.items())
    assert all(all(wt(v)>=3 for v in verts) for (kind,verts),c in upper_total.items())
    assert all(chain_boundary(lower_fillings[i])==chain_boundary(upper_fillings[i])
               for i in range(60))

    return {
        "base_surface_faces":60,
        "orientation_cover_f_vector":(40,180,120),
        "lifted_vertices":40,"lifted_edges":180,"lifted_faces":120,
        "interface_graph":"J(6,3)","interface_vertices":20,"shared_diagonals":90,
        "each_diagonal_has_two_lifted_edges":True,
        "lifted_face_chain_map_checks":face_map_checks,
        "positive_lifts_fill_in":"D_minus","negative_lifts_fill_in":"D_plus",
        "all_fillings_integral":True,
        "all_lower_fill_cells_in_D_minus":True,
        "all_upper_fill_cells_in_D_plus":True,
        "orientation_fundamental_image_is_cycle":True,
        "relative_orientation_class_nonzero":True,
        "relative_image_support_cells":relative_support,
        "relative_image_l1_norm":relative_l1,
        "relative_target":"(D,A0)",
        "relative_H2_nonzero_witness":"nonzero 2-cycle; target has no 3-cells",
    }

if __name__=="__main__": print(audit())
