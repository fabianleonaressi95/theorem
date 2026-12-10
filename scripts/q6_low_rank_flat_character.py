#!/usr/bin/env python3
"""Exact traces of cube-automorphism generators on low-rank flat modules.

For each rank r=1,2,3 this computes the permutation character values
#Fix(g on F_r) for one coordinate flip and one coordinate transposition.
These are representative elements of the two indicated conjugacy classes
in Aut(Q6)=C2^6 semidirect S6. This is a partial character certificate,
not a decomposition into irreducibles and not the full Chow representation.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import q6_low_rank_flat_orbits as low
import q6_rank3_flat_orbits as high

NVERT = 64
GROUP_ORDER = 46080

def low_rank_universes():
    rank1 = {low.canon((tuple(c),))
             for c in __import__("itertools").combinations(range(NVERT), 2)
             if low.connected(c)}
    rank2 = low.rank_two_flats()
    return rank1, rank2

def generator_maps():
    ident = tuple(range(6))
    flips = [0]*6
    flips[0] = 1
    swap = list(ident)
    swap[0], swap[1] = swap[1], swap[0]
    zero = (0,)*6
    return (("coordinate_flip", high.vertex_map(ident, tuple(flips))),
            ("coordinate_transposition", high.vertex_map(tuple(swap), zero)))

def lut_for(vmap):
    return high.build_mask_lut(vmap)

def low_image(flat, vmap):
    return low.image(flat, tuple(
        next(i for i, x in enumerate(vmap) if x == (v ^ 0)) for v in range(64)
    ), (0,)*6)

def main():
    rank1, rank2 = low_rank_universes()
    rank3, _ = high.rank_three_universe()
    universes = {1: rank1, 2: rank2, 3: rank3}
    maps = generator_maps()
    result = {
        "group": "Aut(Q6)=C2^6 semidirect S6",
        "group_order": GROUP_ORDER,
        "meaning": "permutation character values on the sets of rank-r proper flats",
        "conjugacy_classes_sampled": {},
        "rank_flat_counts": {str(r): len(u) for r,u in universes.items()},
        "status": "EXACT_CERTIFICATE_PARTIAL_CHARACTER",
        "limitations": [
            "only ranks 1, 2, 3 are included",
            "only the coordinate-flip and coordinate-transposition conjugacy classes are sampled",
            "no irreducible decomposition is claimed",
            "this is not the full degree-one Chow character or a Lefschetz certificate"
        ]
    }
    for name, vmap in maps:
        lut = lut_for(vmap)
        traces = {}
        for r, universe in universes.items():
            fixed = 0
            for key in universe:
                if r == 1:
                    blocks = low.unpack(key) if isinstance(key, int) else key
                    # rank-one keys in the low module are tuples of vertex blocks
                    image_key = low.image(blocks, tuple(
                        next(i for i, x in enumerate(vmap) if x == v)
                        for v in range(64)), (0,)*6)
                elif r == 2:
                    image_key = low.image(key, tuple(
                        next(i for i, x in enumerate(vmap) if x == v)
                        for v in range(64)), (0,)*6)
                else:
                    image_key = high.transform_flat(key, lut)
                fixed += (image_key == key)
            traces[str(r)] = fixed
        result["conjugacy_classes_sampled"][name] = {
            "fixed_flat_counts_by_rank": traces
        }
    assert result["rank_flat_counts"] == {"1": 192, "2": 18336, "3": 1566640}
    Path("q6_low_rank_flat_character.json").write_text(__import__("json").dumps(result, indent=2)+"\n")
    print(__import__("json").dumps(result, indent=2))

if __name__ == "__main__":
    main()
