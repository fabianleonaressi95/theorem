"""T238: exact genus-11 Johnson orientation-cover PSU collar.

The finite CW model is S_tilde x L x I_t, where S_tilde is the
explicit T229 simplicial orientation cover, L is a three-vertex radial
interval split at the throat, and I_t is a time interval.

No metric, embedding, or Lorentzian field equation is asserted.
"""
from collections import defaultdict
from itertools import combinations

from audits.q6_t229_orientation_double_cover import FACES, audit as t229_audit


def _cover_cells():
    """Reconstruct T229 lifted vertices, edges and oriented triangles."""
    class DSU:
        def __init__(self):
            self.p = {}

        def find(self, x):
            self.p.setdefault(x, x)
            if self.p[x] != x:
                self.p[x] = self.find(self.p[x])
            return self.p[x]

        def union(self, a, b):
            a, b = self.find(a), self.find(b)
            if a != b:
                self.p[b] = a

    def ek(a, b):
        return tuple(sorted((a, b)))

    incidence = defaultdict(list)
    for fi, face in enumerate(FACES):
        a, b, c = sorted(face)
        for edge, coeff in ((ek(b, c), 1), (ek(a, c), -1), (ek(a, b), 1)):
            incidence[edge].append((fi, coeff))

    dsu = DSU()
    for fi, face in enumerate(FACES):
        for sign in (-1, 1):
            for v in face:
                dsu.find((fi, sign, v))
    for edge, inc in incidence.items():
        (f, cf), (g, cg) = inc
        transition = -cf * cg
        for sign in (-1, 1):
            for v in edge:
                dsu.union((f, sign, v), (g, sign * transition, v))

    roots = sorted(
        {dsu.find((fi, s, v))
         for fi, face in enumerate(FACES)
         for s in (-1, 1) for v in face},
        key=repr,
    )
    vertex_id = {root: i for i, root in enumerate(roots)}
    triangles = []
    for fi, face in enumerate(FACES):
        ordered = tuple(sorted(face))
        for sign in (-1, 1):
            tri = tuple(vertex_id[dsu.find((fi, sign, v))] for v in ordered)
            triangles.append(tri)

    edges = sorted({
        tuple(sorted((tri[i], tri[j])))
        for tri in triangles for i, j in ((0, 1), (0, 2), (1, 2))
    })
    vertices = [(v,) for v in range(len(roots))]
    return {0: vertices, 1: edges, 2: triangles}


def _add(out, cell, coeff):
    if coeff:
        out[cell] = out.get(cell, 0) + coeff
        if out[cell] == 0:
            del out[cell]


def _simplex_boundary(cell):
    if len(cell) == 1:
        return {}
    out = {}
    for i in range(len(cell)):
        face = cell[:i] + cell[i + 1:]
        _add(out, face, (-1) ** i)
    return out


L_CELLS = {
    0: [("vm",), ("v0",), ("vp",)],
    1: [("em",), ("ep",)],
}
I_CELLS = {
    0: [("t0",), ("t1",)],
    1: [("dt",)],
}
L_BOUNDARY = {
    ("em",): {("v0",): 1, ("vm",): -1},
    ("ep",): {("vp",): 1, ("v0",): -1},
}
I_BOUNDARY = {("dt",): {("t1",): 1, ("t0",): -1}}


def _factor_boundary(cell, factor):
    if factor == 0:
        return _simplex_boundary(cell)
    if factor == 1:
        return L_BOUNDARY.get(cell, {})
    return I_BOUNDARY.get(cell, {})


def _degree(cell):
    return sum(len(x) - 1 if i == 0 else
               (1 if x in (("em",), ("ep",), ("dt",)) else 0)
               for i, x in enumerate(cell))


def _product_cells(surface):
    out = {n: [] for n in range(5)}
    for ds, ss in surface.items():
        for dl, ls in L_CELLS.items():
            for dt, ts in I_CELLS.items():
                for s in ss:
                    for l in ls:
                        for t in ts:
                            out[ds + dl + dt].append((s, l, t))
    return out


def _boundary(cell):
    out = {}
    prefix = 0
    for k, factor_cell in enumerate(cell):
        factor_degree = (len(factor_cell) - 1) if k == 0 else (
            1 if factor_cell in (("em",), ("ep",), ("dt",)) else 0
        )
        for face, coeff in _factor_boundary(factor_cell, k).items():
            image = list(cell)
            image[k] = face
            _add(out, tuple(image), ((-1) ** prefix) * coeff)
        prefix += factor_degree
    return out


def _compose_boundary_twice(cell):
    out = {}
    for face, coeff in _boundary(cell).items():
        for subface, subcoeff in _boundary(face).items():
            _add(out, subface, coeff * subcoeff)
    return out


def _homotopy(cell):
    """Degree +1 contraction of L onto v0, with product Koszul sign."""
    surface_cell, radial_cell, time_cell = cell
    ds = len(surface_cell) - 1
    if radial_cell == ("vm",):
        return {(surface_cell, ("em",), time_cell): -((-1) ** ds)}
    if radial_cell == ("vp",):
        return {(surface_cell, ("ep",), time_cell): (-1) ** ds}
    return {}


def _projection_inclusion(cell):
    surface_cell, radial_cell, time_cell = cell
    if radial_cell == ("vm",) or radial_cell == ("vp",):
        return {}
    if radial_cell == ("v0",):
        return {cell: 1}
    return {}


def _radial_reflection(cell):
    surface_cell, radial_cell, time_cell = cell
    if radial_cell == ("vm",):
        return {(surface_cell, ("vp",), time_cell): 1}
    if radial_cell == ("vp",):
        return {(surface_cell, ("vm",), time_cell): 1}
    if radial_cell == ("em",):
        return {(surface_cell, ("ep",), time_cell): -1}
    if radial_cell == ("ep",):
        return {(surface_cell, ("em",), time_cell): -1}
    return {cell: 1}


def _linear_boundary_of_combination(combination):
    out = {}
    for cell, coeff in combination.items():
        for face, value in _boundary(cell).items():
            _add(out, face, coeff * value)
    return out


def _linear_homotopy_of_boundary(cell):
    out = {}
    for face, coeff in _boundary(cell).items():
        for image, value in _homotopy(face).items():
            _add(out, image, coeff * value)
    return out


def _linear_boundary_of_homotopy(cell):
    return _linear_boundary_of_combination(_homotopy(cell))


def _linear_reflection_boundary(cell):
    return _linear_boundary_of_combination(_radial_reflection(cell))


def _linear_boundary_reflection(cell):
    out = {}
    for face, coeff in _boundary(cell).items():
        for image, value in _radial_reflection(face).items():
            _add(out, image, coeff * value)
    return out


def audit():
    source = _cover_cells()
    t229 = t229_audit()
    assert t229["f_vector"] == (40, 180, 120)
    assert t229["H1"] == "Z^22"
    assert (len(source[0]), len(source[1]), len(source[2])) == (40, 180, 120)

    cells = _product_cells(source)
    dims = [len(cells[n]) for n in range(5)]
    assert dims == [240, 1360, 2060, 1200, 240]

    # Every cellular boundary squares to zero over Z.
    for n in range(1, 5):
        for cell in cells[n]:
            assert _compose_boundary_twice(cell) == {}

    # Shared genus-11 worldtube: S_tilde x {l=0} x I_t.
    interface = {
        n: [c for c in cells[n] if c[1] == ("v0",)]
        for n in range(4)
    }
    interface_dims = [len(interface[n]) for n in range(4)]
    assert interface_dims == [80, 400, 420, 120]

    # Explicit chain contraction: dH + Hd = id - i p.
    for n in range(5):
        for cell in cells[n]:
            lhs = _linear_boundary_of_homotopy(cell)
            for image, coeff in _linear_homotopy_of_boundary(cell).items():
                _add(lhs, image, coeff)
            rhs = {cell: 1}
            for image, coeff in _projection_inclusion(cell).items():
                _add(rhs, image, -coeff)
            assert lhs == rhs

    # Radial Anti-Twin reflection is an integral chain involution.
    for n in range(5):
        for cell in cells[n]:
            reflected = _radial_reflection(cell)
            twice = {}
            for image, coeff in reflected.items():
                for final, value in _radial_reflection(image).items():
                    _add(twice, final, coeff * value)
            assert twice == {cell: 1}
            assert _linear_reflection_boundary(cell) == _linear_boundary_reflection(cell)

    # The interface is connected and has the T229 homology by the explicit
    # product contraction; T229 supplies the integral SNF certificate.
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
