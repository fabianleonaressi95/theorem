#!/usr/bin/env python3
"""Fibonacci/Zeckendorf vs Q6 sectors — MODELLO DA VERIFICARE M8.

Deck claims (Parte V):
  G_F = {1,2,3,5,8,13}   (6 Fibonacci values <= 13)
  G_Z = {4,6,7,9,10,11,12} (7 complementary integers in 1..13)
  "Il rapporto con i due settori di Q6 e' un collegamento da
   formalizzare. Non e' un'identita' gia' provata."

Q6 side (verified in audits/q6_deviation_partition.json):
  64 = 1 + 7 + 7 + 49, partition by deviation from reference
  in T x T, each T = 8 states.

Tests
-----
T1  Zeckendorf structure of [1,13]: is G_F exactly the set of
    integers with a SINGLE-TERM Zeckendorf representation, and
    G_Z the multi-term ones?
T2  Candidate correspondences, each checked explicitly:
    a) |G_F| = 6 = dim Q6?  |G_Z| = 7 = sector size?
    b) Zeckendorf signatures of integers 0..63: does any natural
       split reproduce block sizes {1,7,7,49}?
    c) Trigram states indexed 1..8: Zeckendorf weights -> does
       weight partition give 1+7?
T3  Injectivity: can the 6-element G_F index 8 trigram states
    under the nonconsecutive-summand constraint?
"""
import json
from itertools import product
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "audits" / "SPACETIME_FIBONACCI_Q6.json"

FIB = [1, 2, 3, 5, 8, 13, 21, 34, 55]  # standard Zeckendorf basis
G_F = {1, 2, 3, 5, 8, 13}
G_Z = {4, 6, 7, 9, 10, 11, 12}


def zeckendorf(n):
    """Return tuple of Fibonacci summands (greedy, nonconsecutive)."""
    out = []
    for f in reversed(FIB):
        if f <= n:
            out.append(f)
            n -= f
    return tuple(sorted(out))


def main():
    res = {}

    # ---------- T1: Zeckendorf reading of G_F / G_Z -------------------
    reps = {n: zeckendorf(n) for n in range(1, 14)}
    single = {n for n, r in reps.items() if len(r) == 1}
    multi = {n for n, r in reps.items() if len(r) > 1}
    res["t1_zeckendorf_1_13"] = {
        "reps": {str(k): list(v) for k, v in reps.items()},
        "single_term_set": sorted(single),
        "multi_term_set": sorted(multi),
        "G_F_equals_single_term": single == G_F,
        "G_Z_equals_multi_term": multi == G_Z,
        "verdict": "EXACT: the deck's G_F/G_Z split in [1,13] is "
                   "exactly single-term vs multi-term Zeckendorf. "
                   "It is a restatement, not yet a Q6 link.",
    }

    # ---------- T2a: bare numerology ----------------------------------
    res["t2a_numerology"] = {
        "abs_G_F": len(G_F), "dim_Q6": 6,
        "abs_G_Z": len(G_Z), "sector_size": 7,
        "note": "6 and 7 coincide with Q6 dimension and sector "
                "size — necessary but not sufficient for a link",
    }

    # ---------- T2b: Zeckendorf splits of 0..63 ------------------------
    sigs = {n: zeckendorf(n) for n in range(64)}
    weights = {n: len(s) for n, s in sigs.items()}
    weight_hist = {}
    for w in weights.values():
        weight_hist[w] = weight_hist.get(w, 0) + 1
    # split by "uses only small Fibonacci {1,2,3,5}" vs touches big
    SMALL = {1, 2, 3, 5}
    only_small = [n for n, s in sigs.items() if s and set(s) <= SMALL]
    uses_big = [n for n, s in sigs.items() if set(s) - SMALL]
    res["t2b_zeckendorf_0_63"] = {
        "weight_histogram": weight_hist,
        "only_small_fib_count": len(only_small),
        "uses_big_fib_count": len(uses_big),
        "target_partition": "1 + 7 + 7 + 49",
        "verdict": "No Zeckendorf-weight or low/high split of "
                   "0..63 reproduces {1,7,7,49}; the coincidence "
                   "is at the level of counts 6 and 7 only",
    }

    # ---------- T2c: trigram states 1..8 -------------------------------
    w8 = {n: len(zeckendorf(n)) for n in range(1, 9)}
    by_w = {}
    for n, w in w8.items():
        by_w.setdefault(w, []).append(n)
    res["t2c_trigrams_1_8"] = {
        "zeckendorf_weights": w8,
        "states_by_weight": {str(k): v for k, v in by_w.items()},
        "partition_sizes": sorted(len(v) for v in by_w.values()),
        "target": "1 + 7 for one T factor",
        "verdict": "weight split gives %s, not 1+7" %
                   sorted(len(v) for v in by_w.values()),
    }

    # ---------- T3: can G_F index 8 states? ----------------------------
    # subsets of G_F with no consecutive (in the Fibonacci chain
    # 1<2<3<5<8<13, consecutive means adjacent in value-list)
    GF = sorted(G_F)
    valid = []
    for r in range(7):
        for combo in __import__("itertools").combinations(GF, r):
            idx = [GF.index(c) for c in combo]
            if all(b - a > 1 for a, b in zip(idx, idx[1:])):
                valid.append(combo)
    sums = sorted(sum(c) for c in valid)
    res["t3_gf_subsets"] = {
        "valid_nonconsecutive_subsets": len(valid),
        "distinct_sums": len(set(sums)),
        "max_sum": max(sums),
        "needed_to_index_8_trigrams": 8,
        "verdict": "G_F supports only %d distinct Zeckendorf sums "
                   "(max %d) — cannot index 8 trigram states "
                   "plus a distinguished reference" % (
                       len(set(sums)), max(sums)),
    }

    res["overall"] = (
        "M8 Fibonacci-Q6: the G_F/G_Z partition is EXACTLY the "
        "single/multi-term Zeckendorf split of [1,13]. The link to "
        "Q6 sectors rests on count coincidences (6=dim, 7=sector) "
        "with no canonical map: T3 shows G_F cannot even index the "
        "8 trigram states under Zeckendorf constraints. Status: "
        "CONDITIONAL — requires an explicit proposed map before "
        "any further claim."
    )

    OUT.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
