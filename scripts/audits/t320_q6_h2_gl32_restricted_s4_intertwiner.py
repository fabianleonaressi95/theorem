#!/usr/bin/env python3
"""T320: explicit rational intertwiner from concrete cubical Q6 H2 to T316 GL(3,2) model.

Reuses the exact T319 cubical S4 action and the explicit rational GL(3,2)
models from T316/T318. Restricts the latter to the same embedded S4 and
constructs an invertible intertwiner by exact Reynolds averaging on each
S4-isotypic block.

The result is an S4-intertwiner between the concrete cubical H2 module and
the restriction of the abstract GL(3,2)-module. It does NOT assert that
GL(3,2) acts on the cubical complex.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import runpy

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts" / "audits"

def load(name):
    return runpy.run_path(str(SCRIPTS / name))

def block_diagonal(matrices):
    sizes = [len(m) for m in matrices]
    n = sum(sizes)
    out = [[F(0) for _ in range(n)] for _ in range(n)]
    offset = 0
    for m in matrices:
        d = len(m)
        for i in range(d):
            for j in range(d):
                out[offset+i][offset+j] = F(m[i][j])
        offset += d
    return out

def submatrix(a, r0, r1, c0, c1):
    return [[a[i][j] for j in range(c0,c1)] for i in range(r0,r1)]

def block_actions(actions, basis, offsets, t319):
    inv = t319["inverse"](basis)
    result = []
    for a in actions:
        conjugated = t319["matmul"](inv, t319["matmul"](a, basis))
        result.append([
            submatrix(conjugated, lo, hi, lo, hi)
            for lo,hi in offsets
        ])
    return result

def s4_inverse(g):
    return tuple(g.index(i) for i in range(4))

def canonical_matrix(matrix):
    return [[str(F(x)) for x in row] for row in matrix]

def build_gl32_representations(t318, t7, t8):
    group = t318["all_gl32"]()
    assert len(group) == 168
    inverses = t318["inverse_table"](group)
    classes = t318["conjugacy_classes"](group, inverses)
    class_of = {g:i for i,(_,cls) in enumerate(classes) for g in cls}

    # Rational 6A: augmentation module of the natural seven-point action.
    rep6a = {g:t318["natural_six_matrix"](g) for g in group}

    # Rational 6B = 3 + conjugate(3): central image in Q[G/C3].
    rep6b, extraction = t318["coset_pair_module"](group, classes, class_of)
    assert extraction["projector_rank"] == 6

    # Rational 7D: augmentation module on the eight cosets of 7:3.
    a7,b3 = t7["A7"],t7["B3"]
    subgroup21 = t7["closure"]((a7,b3))
    assert len(subgroup21)==21
    cosets7 = t7["left_cosets"](subgroup21)
    assert len(cosets7)==8
    index7 = {frozenset(c):i for i,c in enumerate(cosets7)}
    rep7 = {g:t7["representation_matrix"](g,cosets7,index7) for g in group}

    # Rational 8D: central character image in Q[G/S3].
    subgroup3 = t8["closure"]((t8["S3_INVOLUTION"],t8["S3_THREE_CYCLE"]))
    assert len(subgroup3)==6
    cosets8 = t8["left_cosets"](subgroup3,group)
    assert len(cosets8)==28
    index8 = {frozenset(c):i for i,c in enumerate(cosets8)}
    perms8 = {g:t8["coset_permutation"](g,cosets8,index8) for g in group}
    chi8 = {}
    for i,(_,cls) in enumerate(classes):
        for g in cls: chi8[g]=t8["CHI8"][i]
    numerator = [[0]*28 for _ in range(28)]
    for g in group:
        w=chi8[g]
        if w:
            for j,i in enumerate(perms8[g]): numerator[i][j]+=w
    assert t8["rank_over_q"](numerator)==8
    assert t8["matmul"](numerator,numerator)==tuple(
        tuple(21*numerator[i][j] for j in range(28)) for i in range(28))
    columns=t8["independent_column_indices"](numerator,8)
    basis8=tuple(tuple(numerator[i][j] for j in columns) for i in range(28))
    pivot_rows=t8["independent_column_indices"](
        tuple(tuple(basis8[i][j] for i in range(28)) for j in range(8)),8)
    pivot_basis=tuple(basis8[i] for i in pivot_rows)
    pivot_inverse=t8["inverse_matrix"](pivot_basis)
    rep8={}
    for g in group:
        moved=[[F(0)]*8 for _ in range(28)]
        for old,target in enumerate(perms8[g]):
            moved[target]=[F(x) for x in basis8[old]]
        moved_pivot=tuple(tuple(moved[i]) for i in pivot_rows)
        matrix=t8["matmul"](pivot_inverse,moved_pivot)
        assert t8["matmul"](basis8,matrix)==tuple(tuple(row) for row in moved)
        rep8[g]=matrix

    # Check each complete GL(3,2) representation law before restricting.
    for rep in (rep6a,rep6b,rep7,rep8):
        for g in group:
            for h in group:
                assert t318["matrix_equal"](
                    rep[t318["compose"](g,h)],
                    t318["matmul"](rep[g],rep[h]))
    return group, rep6a, rep6b, rep7, rep8


def independent_columns_fast(a):
    """Incremental exact column basis; avoids recomputing a full rank per column."""
    n=len(a); m=len(a[0]); echelon={}; selected=[]
    for j in range(m):
        v=[F(a[i][j]) for i in range(n)]
        for p in sorted(echelon):
            q=v[p]
            if q:
                b=echelon[p]
                v=[x-q*y for x,y in zip(v,b)]
        pivot=next((i for i,x in enumerate(v) if x),None)
        if pivot is None: continue
        q=v[pivot]; v=[x/q for x in v]
        for oldp,b in list(echelon.items()):
            q=b[pivot]
            if q:
                echelon[oldp]=[x-q*y for x,y in zip(b,v)]
        echelon[pivot]=v
        selected.append(j)
    return [[a[i][j] for j in selected] for i in range(n)]

def projector_image_fast(actions, character, degree, t319):
    d=len(actions[0]); p=[[F(0) for _ in range(d)] for _ in range(d)]
    for g,a in zip(t319["S4"],actions):
        w=F(degree*character[t319["class_index"](g)],24)
        if w:
            for i in range(d):
                for j in range(d):
                    if a[i][j]: p[i][j]+=w*a[i][j]
    return independent_columns_fast(p)

def block_actions_fast(actions, parts, t319):
    """Restrict actions to invariant column spaces using exact pivot rows."""
    result=[[] for _ in parts]
    for part_index,B in enumerate(parts):
        selected=[]; current=[]; target=len(B[0])
        for i in range(len(B)):
            trial=current+[B[i]]
            transposed=[[trial[k][j] for k in range(len(trial))]
                        for j in range(target)]
            if len(independent_columns_fast(transposed)[0])>len(selected):
                selected.append(i); current=trial
            if len(selected)==target: break
        assert len(selected)==target
        square=[B[i] for i in selected]
        square_inv=t319["inverse"](square)
        for A in actions:
            moved=t319["matmul"](A,B)
            moved_pivots=[moved[i] for i in selected]
            coords=t319["matmul"](square_inv,moved_pivots)
            assert t319["matmul"](B,coords)==moved
            result[part_index].append(coords)
    return result

def build_audit():
    t319=load("t319_q6_h2_s4_isotypic_basis.py")
    t318=load("t320_dep_gl32_six_dimensional_modules.py")
    t7=load("t320_dep_gl32_seven_dimensional_module.py")
    t8=load("t320_dep_gl32_eight_dimensional_module.py")

    group,rep6a,rep6b,rep7,rep8=build_gl32_representations(t318,t7,t8)
    s4=t319["S4"]
    embedding={g:t7["s4_matrix"](g) for g in s4}
    assert len(set(embedding.values()))==24

    # Concrete cubical H2 representation from the exact T319 chain complex.
    boundary=t319["boundary"]()
    kernel,pivots,free=t319["rref_nullspace"](boundary)
    assert len(pivots)==129 and len(kernel)==111
    H=[t319["action_on_kernel"](g,free,kernel) for g in s4]

    # The abstract GL(3,2) model from T316/T318: 4*6B + 1*6A + 7*7D + 4*8D.
    model=[]
    for g in s4:
        x=embedding[g]
        blocks=[rep6b[x] for _ in range(4)]+[rep6a[x]]
        blocks += [rep7[x] for _ in range(7)]
        blocks += [rep8[x] for _ in range(4)]
        M=block_diagonal(blocks)
        assert len(M)==111
        model.append(M)

    # Character check on the five S4 conjugacy classes.
    expected=(111,-13,3,-13,1)
    for cls in t319["CLASSES"]:
        representative=next(g for g in s4 if t319["ctype"](g)==cls)
        i=s4.index(representative)
        assert sum(H[i][j][j] for j in range(111))==expected[t319["CLASSES"].index(cls)]
        assert sum(model[i][j][j] for j in range(111))==expected[t319["CLASSES"].index(cls)]

    specs=(("trivial",1,1),("sign",1,7),("two_dimensional",2,10),
           ("standard_3",3,36),("sign_twist_3",3,57))
    PH=[]; PD=[]; offsets=[]; offset=0
    for name,degree,size in specs:
        bh=projector_image_fast(H,t319["CHARS"][name],degree,t319)
        bd=projector_image_fast(model,t319["CHARS"][name],degree,t319)
        assert len(bh[0])==size and len(bd[0])==size
        PH.append(bh); PD.append(bd)
        offsets.append((offset,offset+size)); offset+=size
    assert offset==111

    def concatenate(parts):
        out=[[F(0) for _ in range(111)] for _ in range(111)]
        col=0
        for part in parts:
            width=len(part[0])
            for j in range(width):
                for i in range(111): out[i][col]=part[i][j]
                col+=1
        assert col==111
        return out

    P_H=concatenate(PH); P_D=concatenate(PD)
    assert len(independent_columns_fast(P_H)[0])==111
    assert len(independent_columns_fast(P_D)[0])==111
    H_blocks=block_actions_fast(H,PH,t319)
    D_blocks=block_actions_fast(model,PD,t319)

    # Exact Reynolds averaging on each matching isotypic component.
    # Phi(X)=1/24 sum_g rho_H(g) X rho_D(g)^(-1).
    inv_lookup={g:s4.index(s4_inverse(g)) for g in s4}
    intertwiners=[]
    seed_used=[]
    for block_index,(_,_,size) in enumerate(specs):
        hb=[a[block_index] for a in H_blocks]
        db=[a[block_index] for a in D_blocks]
        found=None
        for seed in range(1,81):
            X=[[F(((i*17+j*31+seed*13+(i*j)%11)%7)-3)
                for j in range(size)] for i in range(size)]
            B=[[F(0) for _ in range(size)] for _ in range(size)]
            for k,g in enumerate(s4):
                term=t319["matmul"](t319["matmul"](hb[k],X),db[inv_lookup[g]])
                for i in range(size):
                    for j in range(size): B[i][j]+=term[i][j]/24
            if t319["rank"](B)==size:
                found=B; seed_used.append(seed); break
        assert found is not None, ("no full-rank averaged intertwiner",block_index)
        for k in range(24):
            assert t319["matmul"](hb[k],found)==t319["matmul"](found,db[k])
        intertwiners.append(found)

    C=block_diagonal(intertwiners)
    T=t319["matmul"](t319["matmul"](P_H,C),t319["inverse"](P_D))
    # Invertibility follows from invertible isotypic bases and full-rank blocks.
    assert len(independent_columns_fast(T)[0])==111

    payload={
        "label":"EXACT_CERTIFICATE",
        "scope":"S4-equivariant isomorphism; not a cubical GL(3,2) action",
        "rows":111,"columns":111,"rank":111,
        "equation":"H(g) T = T D(g) for all 24 g in S4",
        "isotypic_block_dimensions":[1,7,10,36,57],
        "reynolds_seeds":seed_used,
        "matrix":canonical_matrix(T),
    }
    encoded=json.dumps(payload,sort_keys=True,separators=(",",":")).encode()
    digest=hashlib.sha256(encoded).hexdigest()
    out=ROOT/"artifacts"/"t320_q6_h2_gl32_restricted_s4_intertwiner.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    return {
        "status":"PASS",
        "GL32_group_order":len(group),
        "GL32_module_dimensions":"4*6B + 1*6A + 7*7D + 4*8D = 111",
        "concrete_cubical_H2_dimension":111,
        "intertwiner_shape":[111,111],
        "intertwiner_rank":111,
        "all_24_equations":"PASS: H(g)T=T D(g)",
        "isotypic_blocks":[1,7,10,36,57],
        "deterministic_reynolds_seeds":seed_used,
        "matrix_sha256":digest,
        "matrix_file":str(out.relative_to(ROOT)),
        "scope":"S4 restriction only; no GL(3,2) cubical symmetry; no continuous HEUREKA kinematics",
    }

if __name__=="__main__":
    for key,value in build_audit().items():
        print(f"{key}: {value}")
