#!/usr/bin/env python3
"""T321: lift the T320 S4 bridge into the 240 oriented Q6 square coordinates.

Let E: Q^111 -> C_2(Q6) be the exact cycle-basis embedding constructed by
T319 and T: Q^111 -> Q^111 the T320 intertwiner.  T321 writes Y=E*T as a
240x111 matrix whose columns are explicit cubical 2-cycles.

It verifies:
  (1) d2*E=0, hence every column of Y is a cubical 2-cycle;
  (2) rank(E)=rank(T)=rank(Y)=111 (the free-square rows of E are I);
  (3) the signed square action satisfies P_g E = E H(g);
  (4) T320 supplies H(g)T=T D(g), so P_g Y=Y D(g).

The group action is only the common S4 subgroup. No GL(3,2) cubical
symmetry is asserted.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import runpy

ROOT=Path(__file__).resolve().parents[2]
SCRIPTS=ROOT/"scripts"/"audits"

def load(name):
    return runpy.run_path(str(SCRIPTS/name))

def block_diagonal(matrices):
    n=sum(len(m) for m in matrices)
    out=[[F(0) for _ in range(n)] for _ in range(n)]
    offset=0
    for m in matrices:
        d=len(m)
        for i in range(d):
            for j in range(d): out[offset+i][offset+j]=F(m[i][j])
        offset+=d
    return out

def matrix_strings(a):
    return [[str(F(x)) for x in row] for row in a]

def build_model_actions(t319,t320,t318,t7,t8):
    group,rep6a,rep6b,rep7,rep8=t320["build_gl32_representations"](t318,t7,t8)
    s4=t319["S4"]
    embedding={g:t7["s4_matrix"](g) for g in s4}
    assert len(set(embedding.values()))==24
    model=[]
    for g in s4:
        x=embedding[g]
        blocks=[rep6b[x] for _ in range(4)]+[rep6a[x]]
        blocks += [rep7[x] for _ in range(7)]
        blocks += [rep8[x] for _ in range(4)]
        model.append(block_diagonal(blocks))
    return model

def apply_square_action(action,E):
    out=[[F(0) for _ in range(len(E[0]))] for _ in range(len(E))]
    for old,(new,sgn) in enumerate(action):
        if sgn==1:
            out[new]=[F(x) for x in E[old]]
        else:
            out[new]=[-F(x) for x in E[old]]
    return out

def build_audit():
    t319=load("t319_q6_h2_s4_isotypic_basis.py")
    t320=load("t320_q6_h2_gl32_restricted_s4_intertwiner.py")
    t318=load("t320_dep_gl32_six_dimensional_modules.py")
    t7=load("t320_dep_gl32_seven_dimensional_module.py")
    t8=load("t320_dep_gl32_eight_dimensional_module.py")

    # Rebuild the tested T320 certificate and read its exact rational matrix.
    summary=t320["build_audit"]()
    cert_path=ROOT/"artifacts"/"t320_q6_h2_gl32_restricted_s4_intertwiner.json"
    cert=json.loads(cert_path.read_text(encoding="utf-8"))
    T=[[F(x) for x in row] for row in cert["matrix"]]
    assert len(T)==111 and all(len(row)==111 for row in T)
    assert t319["rank"](T)==111

    boundary=t319["boundary"]()
    kernel,pivots,free=t319["rref_nullspace"](boundary)
    assert len(boundary)==192 and len(boundary[0])==240
    assert len(pivots)==129 and len(kernel)==111 and len(free)==111

    # E has the 111 nullspace basis vectors as columns in the original
    # 240-dimensional oriented-square chain basis.
    E=[[F(kernel[j][i]) for j in range(111)] for i in range(240)]
    assert all(E[free[i]][j]==F(int(i==j))
               for i in range(111) for j in range(111))
    assert t319["rank"](E)==111

    # Verify the full cubical boundary vanishes on the embedded basis.
    BE=t319["matmul"](boundary,E)
    assert all(x==0 for row in BE for x in row)

    # Compose with T: each abstract model basis vector becomes an explicit
    # 2-cycle in the original 240-square coordinates.
    Y=t319["matmul"](E,T)
    assert len(Y)==240 and all(len(row)==111 for row in Y)
    assert all(Y[free[i]][j]==T[i][j]
               for i in range(111) for j in range(111))
    BY=t319["matmul"](boundary,Y)
    assert all(x==0 for row in BY for x in row)

    H=[t319["action_on_kernel"](g,free,kernel) for g in t319["S4"]]
    model=build_model_actions(t319,t320,t318,t7,t8)
    square_actions={g:t319["square_action"](g) for g in t319["S4"]}

    # Exact geometric equivariance of the cycle-basis embedding.
    for k,g in enumerate(t319["S4"]):
        lhs=apply_square_action(square_actions[g],E)
        rhs=t319["matmul"](E,H[k])
        assert lhs==rhs, ("square action does not intertwine E",g)
        assert t319["matmul"](H[k],T)==t319["matmul"](T,model[k]), (
            "T320 intertwiner relation failed",g)

    # The columns of Y are independent because their restriction to the 111
    # free-square coordinates is exactly T, already proved invertible.
    assert t319["rank"]([[Y[i][j] for j in range(111)] for i in free])==111

    block_dims=cert["isotypic_block_dimensions"]
    labels=[]
    for name,size in zip(("trivial","sign","two_dimensional",
                          "standard_3","sign_twist_3"),block_dims):
        labels.extend([name]*size)
    payload={
        "label":"EXACT_CERTIFICATE",
        "scope":"S4-equivariant embedding of the T316/T318 abstract module into cubical H2; no GL(3,2) cubical action",
        "chain_group":"C2(Q6;Q), oriented square basis",
        "rows":240,"columns":111,"rank":111,
        "boundary_matrix_shape":[192,240],
        "boundary_rank":129,
        "equation_1":"d2 * Y = 0",
        "equation_2":"P_g * Y = Y * D(g) for all 24 g in S4",
        "factorization":"Y = E * T, where E is the T319 cycle embedding and T is the T320 intertwiner",
        "isotypic_block_dimensions":block_dims,
        "column_isotypic_labels":labels,
        "matrix":matrix_strings(Y),
    }
    encoded=json.dumps(payload,sort_keys=True,separators=(",",":")).encode()
    digest=hashlib.sha256(encoded).hexdigest()
    out=ROOT/"artifacts"/"t321_q6_h2_abstract_module_in_cubical_cycles.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    return {
        "status":"PASS",
        "cubical_chain_coordinates":[240,111],
        "boundary_shape":[192,240],
        "boundary_rank":129,
        "cycle_condition":"PASS: d2*Y=0 exactly",
        "rank":"111 exactly (free-square minor equals T)",
        "S4_equivariance":"PASS: P_g*Y=Y*D(g) for all 24 elements, by exact factor identities",
        "isotypic_blocks":block_dims,
        "matrix_sha256":digest,
        "matrix_file":str(out.relative_to(ROOT)),
        "T320_status":summary["status"],
        "scope":"S4 restriction only; no cubical GL(3,2) symmetry; no HEUREKA kinematics",
    }

if __name__=="__main__":
    for key,value in build_audit().items():
        print(f"{key}: {value}")
