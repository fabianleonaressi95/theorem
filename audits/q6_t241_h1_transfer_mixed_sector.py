"""T241 exact symmetry restriction of the Johnson H1 transfer image vs Q6 V11.

The T228 face triangulation need not preserve all of the T201 cube group.
This audit computes the exact stabilizer inside that group and compares
characters only on the common stabilizer. No 11=49 identification is made.
"""
from pathlib import Path
import importlib.util
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T228 = load("audits/q6_t228_nonorientable_johnson_surface.py", "t241_t228")
T201 = load("scripts/audit_q6_kernel_mixed.py", "t241_t201")
T240 = load("audits/q6_t240_integral_h1_transfer_snf.py", "t241_t240")


def permutation_sign(values):
    ordered = sorted(values)
    positions = {value: i for i, value in enumerate(ordered)}
    p = [positions[value] for value in values]
    inversions = sum(
        p[i] > p[j]
        for i in range(len(p))
        for j in range(i + 1, len(p))
    )
    return -1 if inversions % 2 else 1


def chain_trace(cells, vertex_perm):
    """Trace on oriented simplicial chains, with canonical cell orientations."""
    trace = 0
    for cell in cells:
        image = tuple(
            format(int(vertex_perm[int(v, 2)]), "06b") for v in cell
        )
        if tuple(sorted(image)) == tuple(cell):
            trace += permutation_sign(image)
    return trace


def expected_tau():
    # Simultaneously exchange coordinate positions 1<->2 and 3<->5
    # (zero-based, in the six-bit word used by T228).
    bit_perm = (0, 2, 1, 5, 4, 3)
    out = []
    for value in range(64):
        bits = format(value, "06b")
        out.append(int("".join(bits[bit_perm[i]] for i in range(6)), 2))
    return np.asarray(out, dtype=np.int64)


def multiplicities(character):
    # Group order four, elements ordered 1, c, tau, c*tau.
    out = {}
    for ec in (1, -1):
        for et in (1, -1):
            value = (
                character[0]
                + ec * character[1]
                + et * character[2]
                + ec * et * character[3]
            ) / 4
            assert abs(value - round(value)) < 1e-12
            out[f"{'+' if ec == 1 else '-'}{'+' if et == 1 else '-'}"] = int(round(value))
    return out


def audit():
    t240_result = T240.audit()
    assert t240_result["induced_transfer_rank"] == 11
    assert t240_result["image_is_primitive"] is True

    faces = {tuple(sorted(face)) for face in T228.FACES}
    vertices = {int(v, 2) for v in T228.VERTICES}
    edges = [tuple(sorted(edge)) for edge in T228.EDGES]
    faces_ordered = sorted(faces)
    assert (len(vertices), len(edges), len(faces)) == (20, 90, 60)

    # First restrict T201's order-4608 wreath-product cube group to
    # elements preserving the Johnson weight-three vertex set.
    johnson_group = []
    face_stabilizer = []
    for element in T201.gen_group():
        p = T201.vertex_perm_of(element)
        if {int(p[v]) for v in vertices} != vertices:
            continue
        johnson_group.append(p)
        image_faces = {
            tuple(sorted(format(int(p[int(v, 2)]), "06b") for v in face))
            for face in faces
        }
        if image_faces == faces:
            face_stabilizer.append(p)

    assert len(johnson_group) == 144
    assert len(face_stabilizer) == 4

    identity = np.arange(64, dtype=np.int64)
    complement = np.asarray([value ^ 63 for value in range(64)], dtype=np.int64)
    tau = expected_tau()
    complement_tau = complement[tau]
    expected = [identity, complement, tau, complement_tau]

    def same_action(a, b):
        return np.array_equal(a, b)

    ordered = []
    for target in expected:
        matches = [p for p in face_stabilizer if same_action(p, target)]
        assert len(matches) == 1
        ordered.append(matches[0])
    assert len({tuple(int(x) for x in p) for p in ordered}) == 4

    # Check that the four actions form V4 and preserve the selected faces.
    for a in ordered:
        for b in ordered:
            composition = a[b]
            assert any(same_action(composition, c) for c in ordered)
    assert same_action(complement[complement], identity)
    assert same_action(tau[tau], identity)
    assert same_action(complement[tau], tau[complement])

    # H1 character from the exact simplicial chain traces:
    # tr(H1)=tr(H0)-tr(C0)+tr(C1)-tr(C2), with H0=Q and H2=0.
    c0_cells = [(v,) for v in sorted(T228.VERTICES)]
    c1_cells = edges
    c2_cells = faces_ordered
    h1_character = []
    chain_traces = []
    v11_character = []

    for p in ordered:
        tr0 = chain_trace(c0_cells, p)
        tr1 = chain_trace(c1_cells, p)
        tr2 = chain_trace(c2_cells, p)
        chi_h1 = 1 - tr0 + tr1 - tr2
        chain_traces.append([tr0, tr1, tr2])
        h1_character.append(chi_h1)

        # V11 = U_low tensor U_high, U = sum-zero subspace of R^8.
        # For a permutation A of 8 bitstrings, tr(A|U)=fix(A)-1.
        # The four stabilizer elements preserve the two 3-bit blocks
        # separately, so chi_V11=(fix_low-1)(fix_high-1).
        low_map = [int(p[low]) & 7 for low in range(8)]
        high_map = [int(p[high << 3]) >> 3 for high in range(8)]
        for high in range(8):
            for low in range(8):
                assert int(p[(high << 3) | low]) == (
                    (high_map[high] << 3) | low_map[low]
                )
        fixed_low = sum(low_map[i] == i for i in range(8))
        fixed_high = sum(high_map[i] == i for i in range(8))
        v11_character.append((fixed_low - 1) * (fixed_high - 1))

    assert h1_character == [11, 1, -1, -3]
    assert v11_character == [49, 1, 9, 1]
    assert chain_traces == [[20, 90, 60], [0, 0, 0], [4, -2, -4], [0, -4, 0]]

    h1_mult = multiplicities(h1_character)
    v11_mult = multiplicities(v11_character)
    assert h1_mult == {"++": 2, "+-": 4, "-+": 3, "--": 2}
    assert v11_mult == {"++": 15, "+-": 10, "-+": 14, "--": 10}
    hom_dimension = sum(h1_mult[k] * v11_mult[k] for k in h1_mult)
    assert hom_dimension == 132

    return {
        "full_T201_group_order": 4608,
        "T201_group_preserving_Johnson_vertices": 144,
        "T228_face_stabilizer_inside_that_group": 4,
        "common_stabilizer": "V4 = <global_complement, simultaneous coordinate swaps (2 3)(4 6)> in one-based indexing",
        "stabilizer_element_order": ["identity", "complement", "tau", "complement_tau"],
        "chain_traces_C0_C1_C2": chain_traces,
        "H1_character": h1_character,
        "V11_character": v11_character,
        "H1_V4_irrep_multiplicities": h1_mult,
        "V11_V4_irrep_multiplicities": v11_mult,
        "dim_Hom_V4(H1, V11)": hom_dimension,
        "H1_transfer_image_dimension": t240_result["induced_transfer_rank"],
        "H1_transfer_image_primitive": t240_result["image_is_primitive"],
        "interpretation": (
            "The T228 triangulation retains only V4 inside the T201 group "
            "after restricting to the Johnson vertices. On V4, H1 and V11 "
            "have a 132-dimensional intertwiner space; this is highly "
            "non-unique and does not identify H1 with V11 or isolate the "
            "six-dimensional T201 common G-constituent."
        ),
        "status": "EXACT_CERTIFICATE for the finite symmetry restriction and character calculation",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
