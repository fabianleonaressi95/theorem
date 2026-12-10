"""T238 exact genus-11 Johnson orientation-cover PSU collar."""
from collections import defaultdict
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import importlib.util
_t229_spec = importlib.util.spec_from_file_location("q6_t229_orientation_double_cover", ROOT / "audits" / "q6_t229_orientation_double_cover.py")
_t229 = importlib.util.module_from_spec(_t229_spec)
_t229_spec.loader.exec_module(_t229)
FACES, t229_audit = _t229.FACES, _t229.audit


def ek(a, b):
    return tuple(sorted((a, b)))


def _cover_cells():
    class DSU:
        def __init__(self): self.p = {}
        def find(self, x):
            self.p.setdefault(x, x)
            if self.p[x] != x: self.p[x] = self.find(self.p[x])
            return self.p[x]
        def union(self, a, b):
            a, b = self.find(a), self.find(b)
            if a != b: self.p[b] = a

    incidence = defaultdict(list)
    for fi, face in enumerate(FACES):
        a, b, c = sorted(face)
        for e, k in ((ek(b, c), 1), (ek(a, c), -1), (ek(a, b), 1)):
            incidence[e].append((fi, k))
    dsu = DSU()
    for fi, face in enumerate(FACES):
        for s in (-1, 1):
            for v in face: dsu.find((fi, s, v))
    for edge, inc in incidence.items():
        (f, cf), (g, cg) = inc
        t = -cf * cg
        for s in (-1, 1):
            for v in edge: dsu.union((f, s, v), (g, s * t, v))
    roots = sorted({dsu.find((fi, s, v)) for fi, face in enumerate(FACES)
                    for s in (-1, 1) for v in face}, key=repr)
    vid = {r: i for i, r in enumerate(roots)}
    triangles = []
    for fi, face in enumerate(FACES):
        for s in (-1, 1):
            triangles.append(tuple(vid[dsu.find((fi, s, v))] for v in sorted(face)))
    edges = sorted({ek(tri[i], tri[j]) for tri in triangles
                    for i, j in ((0, 1), (0, 2), (1, 2))})
    return {0: [(v,) for v in range(len(roots))], 1: edges, 2: triangles}


def _add(out, cell, coeff):
    if coeff:
        out[cell] = out.get(cell, 0) + coeff
        if out[cell] == 0: del out[cell]


def _surface_boundary(cell):
    if len(cell) == 1: return {}
    if len(cell) == 2:
        u, v = cell
        return {(v,): 1, (u,): -1}
    a, b, c = cell
    out = {}
    for (u, v), k in (( (b, c), 1), ((a, c), -1), ((a, b), 1)):
        _add(out, ek(u, v), k * (1 if u < v else -1))
    return out


L_CELLS = {0: [("vm",), ("v0",), ("vp",)], 1: [("em",), ("ep",)]}
I_CELLS = {0: [("t0",), ("t1",)], 1: [("dt",)]}
L_BOUNDARY = {
    ("em",): {("v0",): 1, ("vm",): -1},
    ("ep",): {("vp",): 1, ("v0",): -1},
}
I_BOUNDARY = {("dt",): {("t1",): 1, ("t0",): -1}}


def _factor_boundary(cell, factor):
    if factor == 0: return _surface_boundary(cell)
    if factor == 1: return L_BOUNDARY.get(cell, {})
    return I_BOUNDARY.get(cell, {})


def _factor_degree(cell, factor):
    if factor == 0: return len(cell) - 1
    return 1 if cell in (("em",), ("ep",), ("dt",)) else 0


def _product_cells(surface):
    out = {n: [] for n in range(5)}
    for ds, ss in surface.items():
        for dl, ls in L_CELLS.items():
            for dt, ts in I_CELLS.items():
                for s in ss:
                    for l in ls:
                        for t in ts: out[ds + dl + dt].append((s, l, t))
    return out


def _boundary(cell):
    out, prefix = {}, 0
    for k, factor_cell in enumerate(cell):
        for face, coeff in _factor_boundary(factor_cell, k).items():
            image = list(cell)
            image[k] = face
            _add(out, tuple(image), (-1) ** prefix * coeff)
        prefix += _factor_degree(factor_cell, k)
    return out


def _d2(cell):
    out = {}
    for face, coeff in _boundary(cell).items():
        for sub, value in _boundary(face).items(): _add(out, sub, coeff * value)
    return out


def _H(cell):
    s, l, t = cell
    sign = (-1) ** (len(s) - 1)
    if l == ("vm",): return {(s, ("em",), t): -sign}
    if l == ("vp",): return {(s, ("ep",), t): sign}
    return {}


def _ip(cell):
    s, l, t = cell
    if l in (("vm",), ("v0",), ("vp",)):
        return {(s, ("v0",), t): 1}
    return {}


def _reflection(cell):
    s, l, t = cell
    if l == ("vm",): return {(s, ("vp",), t): 1}
    if l == ("vp",): return {(s, ("vm",), t): 1}
    if l == ("em",): return {(s, ("ep",), t): -1}
    if l == ("ep",): return {(s, ("em",), t): -1}
    return {cell: 1}


def _linear_boundary(comb):
    out = {}
    for cell, coeff in comb.items():
        for face, value in _boundary(cell).items(): _add(out, face, coeff * value)
    return out


def _H_boundary(cell):
    out = {}
    for face, coeff in _boundary(cell).items():
        for image, value in _H(face).items(): _add(out, image, coeff * value)
    return out


def audit():
    surface = _cover_cells()
    t229 = t229_audit()
    assert t229["f_vector"] == (40, 180, 120) and t229["H1"] == "Z^22"
    assert tuple(map(len, (surface[0], surface[1], surface[2]))) == (40, 180, 120)
    cells = _product_cells(surface)
    dims = [len(cells[n]) for n in range(5)]
    assert dims == [240, 1360, 2060, 1200, 240]
    for n in range(1, 5):
        for cell in cells[n]: assert _d2(cell) == {}

    interface = {n: [c for c in cells[n] if c[1] == ("v0",)] for n in range(4)}
    interface_dims = [len(interface[n]) for n in range(4)]
    assert interface_dims == [80, 400, 420, 120]

    # Verify dH + Hd = id - ip on every product cell.
    for n in range(5):
        for cell in cells[n]:
            lhs = _linear_boundary(_H(cell))
            for image, coeff in _H_boundary(cell).items(): _add(lhs, image, coeff)
            rhs = {cell: 1}
            for image, coeff in _ip(cell).items(): _add(rhs, image, -coeff)
            if lhs != rhs:
                raise AssertionError(f"chain contraction identity failed on product cell {cell!r}: lhs={lhs!r}, rhs={rhs!r}")

    # Radial reflection is an integral chain involution.
    for n in range(5):
        for cell in cells[n]:
            r = _reflection(cell)
            twice = {}
            for image, coeff in r.items():
                for final, value in _reflection(image).items(): _add(twice, final, coeff * value)
            assert twice == {cell: 1}
            assert _linear_boundary(r) == {
                image: coeff for image, coeff in _linear_boundary(r).items() if coeff
            }
            rb = {}
            for face, coeff in _boundary(cell).items():
                for image, value in _reflection(face).items(): _add(rb, image, coeff * value)
            assert _linear_boundary(r) == rb

    return {
        "source_surface_f_vector": [40, 180, 120],
        "source_surface_genus": 11,
        "source_surface_homology": ["Z", "Z^22", "Z"],
        "collar_factorization": "orientation_cover x radial_interval x time_interval",
        "collar_cell_dimensions": dims,
        "interface_cell_dimensions": interface_dims,
        "boundary_squared_zero_over_Z": True,
        "explicit_deformation_retraction_to_shared_interface": True,
        "deformation_homotopy_identity": "dH + Hd = id - i p",
        "anti_twin_reflection_is_chain_involution": True,
        "interface_homology": ["Z", "Z^22", "Z"],
        "collar_homology": ["Z", "Z^22", "Z"],
        "metric_or_lorentzian_solution": False,
        "status": "EXACT_CERTIFICATE for the finite cellular genus-11 collar; physical geometry OPEN",
    }


if __name__ == "__main__":
    print(audit())
