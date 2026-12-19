#!/usr/bin/env python3
"""Test 5 di C60-Q6-KINEMATIC-001 (opzione 2): partizione degli stati Q6.

Q6 = T x T con T = 8 trigrammi (3 bit). Stati = 64 coppie (a,b).

Decomposizione consolidata: 64 = 1 + 7 + 7 + 49 dove i blocchi sono
  B00 = {(0,0)}            (1)
  B10 = {(t,0): t!=0}      (7)
  B01 = {(0,t): t!=0}      (7)
  B11 = {(t,s): t,s!=0}    (49)

Ipotesi 64 = 60 + 3 + 1:
  RADIAL = {(0,0)}                        -> 1 vincolo/riferimento
  ASSI   = {(w,0): w peso-1} = {(1,0),(2,0),(4,0)}  -> 3 assi
  VERTICI = tutti gli altri               -> 60

Verifiche:
  - cardinalita' e intersezione con i 4 blocchi canonici;
  - simmetrie che preservano la partizione (perm. bit S3 x S3,
    swap dei due fattori);
  - varianti: assi nel secondo fattore, assi diagonali, assi
    weight>=2 — quale scelta e' più "pulita".
"""
import json
from itertools import combinations, permutations, product
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "audits"
OUT.mkdir(exist_ok=True)

STATES = list(product(range(8), repeat=2))


def blocks():
    return {
        "B00": {(0, 0)},
        "B10": {(t, 0) for t in range(1, 8)},
        "B01": {(0, t) for t in range(1, 8)},
        "B11": {(t, s) for t in range(1, 8) for s in range(1, 8)},
    }


def weight(t):
    return bin(t).count("1")


def bit_perm_images():
    """Le 6 permutazioni dei 3 bit (S3) agenti su un trigramma."""
    perms = []
    for p in permutations(range(3)):
        def f(t, p=p):
            out = 0
            for i in range(3):
                if t & (1 << i):
                    out |= 1 << p[i]
            return out
        perms.append(f)
    return perms


def swap_factors(state):
    return (state[1], state[0])


def transform(state, kind, param):
    a, b = state
    if kind == "bitperm1":
        return (param(a), b)
    if kind == "bitperm2":
        return (a, param(b))
    if kind == "swap":
        return swap_factors(state)
    raise ValueError


def analyze_partition(radial, axes, name):
    vertex = set(STATES) - radial - axes
    bl = blocks()
    inter = {k: len(vertex & v) for k, v in bl.items()}
    sizes = {"radial": len(radial), "axes": len(axes), "vertices": len(vertex)}
    return {
        "name": name,
        "sizes": sizes,
        "vertex_intersection_with_canonical_blocks": inter,
        "axes_states": sorted(axes),
        "radial_states": sorted(radial),
    }


def partition_preserving_maps(radial, axes):
    """Mappa stati->stati candidate che preservano la partizione."""
    vertex = set(STATES) - radial - axes
    gens = []
    for f in bit_perm_images():
        gens.append(("bitperm1", f))
        gens.append(("bitperm2", f))
    gens.append(("swap", None))
    good = []
    for kind, param in gens:
        img_radial = {transform(s, kind, param) if param else swap_factors(s)
                      for s in radial}
        img_axes = {transform(s, kind, param) if param else swap_factors(s)
                    for s in axes}
        img_vertex = {transform(s, kind, param) if param else swap_factors(s)
                      for s in vertex}
        ok = (img_radial == radial and img_axes == axes
              and img_vertex == vertex)
        if ok:
            good.append(kind if param is None else "bitperm")
    return good


def main():
    bl = blocks()
    report = {"canonical_blocks_sizes": {k: len(v) for k, v in bl.items()}}

    candidates = []
    # A: assi = weight-1 nel primo fattore, (t,0)
    axesA = {(w, 0) for w in (1, 2, 4)}
    candidates.append(analyze_partition({(0, 0)}, axesA, "axes=w1_in_first_factor"))
    # B: assi = weight-1 nel secondo fattore, (0,t)
    axesB = {(0, w) for w in (1, 2, 4)}
    candidates.append(analyze_partition({(0, 0)}, axesB, "axes=w1_in_second_factor"))
    # C: assi diagonali (w,w)
    axesC = {(w, w) for w in (1, 2, 4)}
    candidates.append(analyze_partition({(0, 0)}, axesC, "axes=w1_diagonal"))
    # D: assi = weight-1 in entrambi? (tutti e due i fattori -> 6 assi, no)
    # E: assi = weight>=2 nel primo fattore
    axesE = {(t, 0) for t in (3, 5, 6)}
    candidates.append(analyze_partition({(0, 0)}, axesE, "axes=w2_first_factor"))
    # F: nessun fattore zero: assi = (w, w) weight-1 gia' in C;
    #    assi miste (w,0),(0,w) parziale
    # G: scelta canonica A + simmetria
    for c in candidates:
        c["partition_preserving_maps"] = partition_preserving_maps(
            {(0, 0)} if c["name"] != "x" else set(),
            set(map(tuple, c["axes_states"])),
        ) if c["name"] != "axes=w1_diagonal" else partition_preserving_maps(
            {(0, 0)}, {(w, w) for w in (1, 2, 4)})

    # enum di tutte le scelte di 3 trigrammi non nulli per primo fattore:
    # quante danno lo stesso vettore di intersezione?
    intersection_vectors = {}
    for combo in combinations(range(1, 8), 3):
        axes = {(t, 0) for t in combo}
        vertex = set(STATES) - {(0, 0)} - axes
        inter = tuple(sorted(len(vertex & v) for v in bl.values()))
        intersection_vectors.setdefault(inter, []).append(combo)
    report["first_factor_intersection_vector_classes"] = {
        str(k): v for k, v in intersection_vectors.items()}

    report["candidates"] = candidates
    out = OUT / "q6_state_partition.json"
    out.write_text(json.dumps(report, indent=2, default=str))
    print(json.dumps(report, indent=2, default=str))
    print("scritto:", out)


if __name__ == "__main__":
    main()
