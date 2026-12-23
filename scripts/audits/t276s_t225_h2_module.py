"""Exact cellular K=S3 x S3 action on the T225 relative chain complex."""
from __future__ import annotations
import argparse, json
from fractions import Fraction
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from audits.q6_t225_relative_homology import build_relative_boundaries

N = 6
GENERATORS = {
    "L12": (1, 0, 2, 3, 4, 5), "L23": (0, 2, 1, 3, 4, 5),
    "R12": (0, 1, 2, 4, 3, 5), "R23": (0, 1, 2, 3, 5, 4),
}

def permute_vertex(v, perm):
    out = [0] * N
    for old, new in enumerate(perm): out[new] = v[old]
    return tuple(out)

def inverse_unimodular(a):
    n = len(a)
    aug = [[Fraction(int(a[i][j])) for j in range(n)] +
           [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        if pivot is None: raise ArithmeticError("singular pivot minor")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for r in range(n):
            if r != col:
                q = aug[r][col]
                if q: aug[r] = [x - q*y for x,y in zip(aug[r],aug[col])]
    inv = [row[n:] for row in aug]
    if any(x.denominator != 1 for row in inv for x in row):
        raise ArithmeticError("pivot minor is not unimodular")
    return [[int(x) for x in row] for row in inv]

def matmul(a, b):
    bt = list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]

def build_cell_actions(vertices, edges, squares):
    vi, ei = {v:i for i,v in enumerate(vertices)}, {e:i for i,e in enumerate(edges)}
    square_key = {}
    for j, cyc in enumerate(squares):
        axes = [a for a in range(N) if len({v[a] for v in cyc}) == 2]
        fixed = tuple(cyc[0][a] for a in range(N) if a not in axes)
        square_key[(tuple(axes), fixed)] = j
    result = {}
    for name, perm in GENERATORS.items():
        a0 = [(vi[permute_vertex(v,perm)],1) for v in vertices]
        a1 = []
        for a,b in edges:
            aa,bb = permute_vertex(a,perm),permute_vertex(b,perm)
            if sum(x != y for x,y in zip(aa,bb)) != 1: raise AssertionError("edge lost")
            a1.append((ei[(aa,bb)],1))
        a2 = []
        for cyc in squares:
            axes = [a for a in range(N) if len({v[a] for v in cyc}) == 2]
            mapped = [perm[a] for a in axes]
            sign = 1 if mapped[0] < mapped[1] else -1
            new_axes = tuple(sorted(mapped))
            image = [permute_vertex(v,perm) for v in cyc]
            fixed_axes = [a for a in range(N) if a not in new_axes]
            fixed = tuple(image[0][a] for a in fixed_axes)
            a2.append((square_key[(new_axes,fixed)],sign))
        result[name] = (a0,a1,a2)
    return result

def check_boundary_equivariance(d, source_action, target_action):
    # P_target*d = d*P_source, column by column.
    for j,(image_j,sign_j) in enumerate(source_action):
        lhs, rhs = {}, {}
        for i,row in enumerate(d):
            value = row[j]
            if value:
                target_i,target_sign = target_action[i]
                lhs[target_i] = lhs.get(target_i,0) + value*target_sign
            value = row[image_j]
            if value: rhs[i] = rhs.get(i,0) + sign_j*value
        if {k:v for k,v in lhs.items() if v} != {k:v for k,v in rhs.items() if v}:
            return False
    return True

def build_kernel_basis(d2):
    from audits.q6_t225_relative_homology import D2_PIVOT_COLUMNS, D2_PIVOT_ROWS
    pc, pr = list(D2_PIVOT_COLUMNS), list(D2_PIVOT_ROWS)
    free = [j for j in range(len(d2[0])) if j not in set(pc)]
    a = [[d2[i][j] for j in pc] for i in pr]
    b = [[d2[i][j] for j in free] for i in pr]
    x = matmul(inverse_unimodular(a),b)
    z = [[0]*len(free) for _ in range(len(d2[0]))]
    for r,c in enumerate(pc):
        for j in range(len(free)): z[c][j] = -x[r][j]
    for r,c in enumerate(free): z[c][r] = 1
    if any(sum(d2[i][k]*z[k][j] for k in range(len(d2[0])))
           for i in range(len(d2)) for j in range(len(free))):
        raise AssertionError("d2*Z != 0")
    return z,free

def induce_h2_action(chain_action,z,free):
    pz = [[0]*len(free) for _ in range(len(z))]
    for j,(image,sign) in enumerate(chain_action):
        for k in range(len(free)): pz[image][k] += sign*z[j][k]
    r = [pz[row][:] for row in free]
    if matmul(z,r) != pz: raise AssertionError("action does not preserve ker(d2)")
    return r

def identity(n): return [[int(i==j) for j in range(n)] for i in range(n)]

def check_group_relations(m):
    n=len(next(iter(m.values()))); I=identity(n)
    def power(a,k):
        x=I
        for _ in range(k): x=matmul(x,a)
        return x
    for a,b in (("L12","L23"),("R12","R23")):
        if power(m[a],2)!=I or power(m[b],2)!=I or power(matmul(m[a],m[b]),3)!=I:
            return False
    for a in ("L12","L23"):
        for b in ("R12","R23"):
            if matmul(m[a],m[b])!=matmul(m[b],m[a]): return False
    return True

def audit():
    vertices,edges,squares,d1,d2=build_relative_boundaries()
    actions=build_cell_actions(vertices,edges,squares)
    for name,(a0,a1,a2) in actions.items():
        if not check_boundary_equivariance(d1,a1,a0): raise AssertionError(name+": d1 equivariance")
        if not check_boundary_equivariance(d2,a2,a1): raise AssertionError(name+": d2 equivariance")
    z,free=build_kernel_basis(d2)
    h2={name:induce_h2_action(a[2],z,free) for name,a in actions.items()}
    if not check_group_relations(h2): raise AssertionError("S3 x S3 relations fail")
    return {
        "status":"EXACT_INTEGER_AUDIT","group":"S3 x S3",
        "generator_order":list(GENERATORS),
        "relative_chain_dimensions_C0_C1_C2":[len(vertices),len(edges),len(squares)],
        "boundary_equivariance":{name:True for name in GENERATORS},
        "integral_kernel_rank":len(free),"integral_kernel_basis_verified":True,
        "induced_H2_dimension":len(free),"group_relations_verified":True,
        "H2_generators":h2,
        "Lefschetz":{"status":"OPEN_NO_GEOMETRIC_RELATIVE_CLASS_SUPPLIED",
          "note":"The C4 torus operator is not automatically an operator on this relative pair."}
    }

def write_gap(path,result):
    lines=["# Generated by t276s_t225_h2_module.py","T276S_GENERATOR_NAMES := "+json.dumps(list(GENERATORS))+";","T276S_H2_MATRICES_Z := ["]
    for i,name in enumerate(GENERATORS):
        lines.append("  [")
        for row in result["H2_generators"][name]:
            lines.append("    ["+",".join(str(int(x)%2) for x in row)+"],")
        lines.append("  ]"+("," if i<len(GENERATORS)-1 else ""))
    lines.append("];")
    Path(path).write_text("\n".join(lines)+"\n",encoding="utf-8")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--json",dest="json_path"); p.add_argument("--gap",dest="gap_path")
    a=p.parse_args(); result=audit()
    if a.json_path: Path(a.json_path).write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    if a.gap_path: write_gap(a.gap_path,result)
    if not a.json_path and not a.gap_path:
        print(json.dumps({k:v for k,v in result.items() if k!="H2_generators"},indent=2))

if __name__=="__main__": main()
