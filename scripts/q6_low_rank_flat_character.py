#!/usr/bin/env python3
"""Exact traces of cube-automorphism generators on low-rank flat modules."""
import sys
import json
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import q6_low_rank_flat_orbits as low
import q6_rank3_flat_orbits as high

GROUP_ORDER = 46080

def low_rank_universes():
    rank1 = {low.canon((tuple(c),))
             for c in combinations(range(64), 2) if low.connected(c)}
    return rank1, low.rank_two_flats()

def generator_maps():
    ident = tuple(range(6))
    flips = [0]*6
    flips[0] = 1
    swap = list(ident)
    swap[0], swap[1] = swap[1], swap[0]
    zero = (0,)*6
    return (("coordinate_flip", high.vertex_map(ident, tuple(flips))),
            ("coordinate_transposition", high.vertex_map(tuple(swap), zero)))

def transform_low_flat(flat, vmap):
    return low.canon(tuple(tuple(vmap[v] for v in block) for block in flat))

def main():
    rank1, rank2 = low_rank_universes()
    rank3, _ = high.rank_three_universe()
    universes = {1: rank1, 2: rank2, 3: rank3}
    result = {
        "group": "Aut(Q6)=C2^6 semidirect S6",
        "group_order": GROUP_ORDER,
        "meaning": "permutation character values chi_r(g)=# fixed rank-r flats",
        "rank_flat_counts": {str(r): len(u) for r,u in universes.items()},
        "conjugacy_classes_sampled": {},
        "status": "EXACT_CERTIFICATE_PARTIAL_CHARACTER",
        "limitations": [
            "only ranks 1, 2, 3 are included",
            "only one coordinate flip and one pure coordinate transposition are sampled",
            "no irreducible decomposition is claimed",
            "this is not the full degree-one Chow character or a Lefschetz certificate"
        ]
    }
    for name, vmap in generator_maps():
        lut = high.build_mask_lut(vmap)
        traces = {}
        for rank, universe in universes.items():
            fixed = 0
            for flat in universe:
                image_flat = (high.transform_flat(flat, lut) if rank == 3
                              else transform_low_flat(flat, vmap))
                fixed += image_flat == flat
            traces[str(rank)] = fixed
        result["conjugacy_classes_sampled"][name] = {
            "fixed_flat_counts_by_rank": traces
        }
    assert result["rank_flat_counts"] == {"1": 192, "2": 18336, "3": 1566640}
    Path("q6_low_rank_flat_character.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
