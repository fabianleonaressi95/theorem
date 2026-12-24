"""T231: exact integral coordinates of the T230 orientation class.

The relative quotient is taken before applying the inverse subdivision map.

The T224 subdivision map identifies each original relative square with either
one upper square or the pair of lower/upper triangles of a crossing square.
This script pulls the T230 cycle back to the canonical T225 cubical basis,
then expresses it in the unimodular-pivot basis of ker(d2).
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.q6_t230_orientation_cover_two_sheet_map import (
    FACES, lower_fill, upper_fill, add_cell, wt
)

N = 6
D2_PIVOT_ROWS = [
    0,1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,25,
    26,27,28,29,30,31,33,34,35,36,38,41,42,43,44,45,46,47,48,49,50,
    52,53,54,55,56,57,58,60,61,62,63,65,68,69,70,71,72,73,74,76,77,
    78,79,81,84,85,87,89,92
]
D2_PIVOT_COLUMNS = list(range(59)) + [66,67,68,69,77,78,79,80,88,89,90,91,99,110,121]


def determinant_bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1] if n else 1


def bitword(v):
    return "".join(map(str, v))


def build_source_relative_complex():
    vertices = list(product((0, 1), repeat=N))
    in_a = {v for v in vertices if sum(v) <= 3}
    rel_vertices = [v for v in vertices if v not in in_a]
    edges = []
    for v in vertices:
        for axis in range(N):
            if v[axis] == 0:
                u = list(v); u[axis] = 1; u = tuple(u)
                if not (v in in_a and u in in_a):
                    edges.append((v, u))
    e_index = {e:i for i,e in enumerate(edges)}
    squares = []
    for axes in combinations(range(N), 2):
        fixed_axes = [i for i in range(N) if i not in axes]
        for fixed in product((0,1), repeat=N-2):
            q = {}
            for a,b in product((0,1), repeat=2):
                v = [0]*N
                v[axes[0]],v[axes[1]]=a,b
                for axis,bit in zip(fixed_axes,fixed): v[axis]=bit
                q[a,b]=tuple(v)
            cycle=[q[0,0],q[1,0],q[1,1],q[0,1]]
            if not all(v in in_a for v in cycle): squares.append(cycle)
    d2 = [[0]*len(squares) for _ in edges]
    for j,cycle in enumerate(squares):
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            if a in in_a and b in in_a: continue
            if sum(x==0 and y==1 for x,y in zip(a,b))==1:
                edge=(a,b); coeff=1
            else:
                edge=(b,a); coeff=-1
            d2[e_index[edge]][j]+=coeff
    return edges,squares,d2


def t230_fundamental_image():
    image=Counter()
    for face in map(lambda f: tuple(sorted(f)), FACES):
        image.update(lower_fill(list(face)))
        image.subtract(upper_fill(list(face)))
    return Counter({k:v for k,v in image.items() if v})


def subdivision_images(squares):
    cell_to_square = {}
    square_kind = []
    for j,q in enumerate(squares):
        q_words=[bitword(v) for v in q]
        weights=list(map(sum,q))
        image=Counter()
        if max(weights) <= 3:
            raise AssertionError("relative square unexpectedly lies in A")
        if min(weights) >= 3:
            add_cell(image,q_words,1)
            kind="upper-square"
        else:
            assert sorted(weights)==[2,3,3,4]
            v00,v10,v11,v01=q_words
            add_cell(image,(v00,v10,v01),1)
            add_cell(image,(v10,v11,v01),1)
            kind="crossing-square"
        for cell,coeff in image.items():
            assert cell not in cell_to_square, ("subdivision cells overlap",cell)
            cell_to_square[cell]=(j,coeff)
        square_kind.append(kind)
    return cell_to_square,square_kind


def audit():
    edges,squares,d2=build_source_relative_complex()
    assert (len(edges),len(squares))==(96,165)
    z=Counter({k:v for k,v in t230_fundamental_image().items()
               if not (k[0]=="sq" and max(map(wt,k[1]))<=3)})
    cell_to_square,kinds=subdivision_images(squares)

    # Pull back by the inverse of the explicit T224 subdivision chain map.
    x=[0]*len(squares)
    used=set()
    for cell,(j,subdivision_coeff) in cell_to_square.items():
        zcoeff=z.get(cell,0)
        assert zcoeff % subdivision_coeff == 0
        x[j]=zcoeff//subdivision_coeff
        if zcoeff: used.add(cell)
    assert set(z).issubset(set(cell_to_square)), (
        "T230 cycle has cells outside the subdivision image",
        set(z)-set(cell_to_square)
    )
    # Each source square maps to a disjoint cell set, so this is an exact inverse.
    reconstructed=Counter()
    for j,q in enumerate(squares):
        q_words=[bitword(v) for v in q]
        if kinds[j]=="upper-square":
            add_cell(reconstructed,q_words,x[j])
        else:
            v00,v10,v11,v01=q_words
            add_cell(reconstructed,(v00,v10,v01),x[j])
            add_cell(reconstructed,(v10,v11,v01),x[j])
    assert reconstructed==z

    # Verify the pulled-back chain is an integral 2-cycle in the T225 complex.
    assert all(sum(d2[i][j]*x[j] for j in range(len(x)))==0
               for i in range(len(edges)))

    free_columns=[j for j in range(165) if j not in set(D2_PIVOT_COLUMNS)]
    assert len(D2_PIVOT_ROWS)==len(D2_PIVOT_COLUMNS)==74
    pivot_minor=[[d2[i][j] for j in D2_PIVOT_COLUMNS]
                 for i in D2_PIVOT_ROWS]
    pivot_det=determinant_bareiss(pivot_minor)
    assert pivot_det==1

    # Because the pivot block is unimodular, the 91 free cubical coefficients
    # are the coordinates in the integral kernel basis with identity free block.
    coordinates=[x[j] for j in free_columns]
    assert len(coordinates)==91

    crossing=[j for j,k in enumerate(kinds) if k=="crossing-square"]
    upper=[j for j,k in enumerate(kinds) if k=="upper-square"]
    wall_period=sum(x[j] for j in crossing)
    return {
        "relative_chain_dimensions":(22,96,165),
        "t230_relative_chain_support":len(z),
        "t230_relative_chain_l1":sum(abs(v) for v in z.values()),
        "inverse_subdivision_exact":True,
        "source_cycle_nonzero_coefficients":sum(v!=0 for v in x),
        "source_cycle_l1":sum(abs(v) for v in x),
        "kernel_rank":91,
        "pivot_minor_determinant":pivot_det,
        "free_columns":free_columns,
        "kernel_coordinates":coordinates,
        "crossing_square_period_pairing_alpha_W":wall_period,
        "crossing_square_count":len(crossing),
        "upper_square_count":len(upper),
    }


if __name__=="__main__":
    print(audit())
