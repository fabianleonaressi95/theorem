#!/usr/bin/env python3
"""Exact distribution of per-twist Fano intersection profiles.

For each of QArena's 4095 deterministic twists H_y, record the four counts
of Fano planes meeting {v:q_poly(H_y v)=1} in 0,2,4,6 points. The resulting
profile is a relative-position invariant of the quadratic target and the
fixed Desarguesian spread (up to relabeling of the 585 spread planes).

This is not a complete orbit invariant under GL(12,2), nor a full classification
of pairs (quadratic form, spread).
"""
from __future__ import annotations
import json
from collections import Counter
from audit_geom_naressi_06k_qarena_b12n70 import (
    POINTS, SEED, SplitMix64, draw_H_rows, audit_H_rows
)

KEYS = ("0", "2", "4", "6")

def audit() -> dict:
    rng = SplitMix64(SEED)
    profiles = Counter()
    minima = [585,585,585,585]
    maxima = [0,0,0,0]
    for _ in range(POINTS):
        rows = draw_H_rows(rng)
        hist = audit_H_rows(rows)["histogram"]
        profile = tuple(hist[k] for k in KEYS)
        assert sum(profile) == 585
        assert profile[1] + 2*profile[2] + 3*profile[3] == 1008
        profiles[profile] += 1
        for i,n in enumerate(profile):
            minima[i] = min(minima[i],n)
            maxima[i] = max(maxima[i],n)
    ordered = sorted(profiles.items(), key=lambda item:(-item[1], item[0]))
    return {
        "instance": "QArena b12-n70",
        "twists": POINTS,
        "planes_per_spread": 585,
        "profile_coordinates": ["planes_with_0_hits","planes_with_2_hits","planes_with_4_hits","planes_with_6_hits"],
        "distinct_profiles": len(profiles),
        "profile_count_histogram": {
            str(multiplicity): sum(1 for _,count in profiles.items() if count==multiplicity)
            for multiplicity in sorted(set(profiles.values()))
        },
        "per_coordinate_minimum": dict(zip(KEYS,minima)),
        "per_coordinate_maximum": dict(zip(KEYS,maxima)),
        "most_common_profiles": [
            {"profile":list(profile),"twists":count} for profile,count in ordered[:25]
        ],
        "all_profiles": [
            {"profile":list(profile),"twists":count} for profile,count in sorted(profiles.items())
        ],
        "scope": "relative-position profile only; not a complete GL(12,2)-orbit invariant",
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
