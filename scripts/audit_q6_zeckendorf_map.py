#!/usr/bin/env python3
"""Zeckendorf state->integer map for Q6 (M8 audit).

Goal: an EXPLICIT, injective, verifiable map from Q6 states to
integers, WITHOUT presupposing any correspondence between the
6/7 sector counts and Fibonacci groups.

Key counting fact tested first:
  binary strings of length L without consecutive 1s are counted
  by Fibonacci numbers:  a(L) = F_{L+2}.
  L=4 -> F_6 = 8 = |T| = |F_2^3|.   <-- the trigram count match

Construction (Candidate Z):
  - weights w = [1,2,3,5] = F_2..F_5
  - the 8 valid length-4 strings evaluate bijectively onto
    {0,...,7}  (verified)
  - trigram state s in {0..7} <-> the unique valid string with
    that Zeckendorf value
  - pair state (a,b) -> phi(a,b) = 8*va + vb  in {0,...,63}
    (va, vb the Zeckendorf values of the two trigrammi)

Audited properties:
  1. injectivity of phi on all 64 states
  2. Zeckendorf weight/value profile per ANOVA sector
     {1, 7_L, 7_R, 49}
  3. obstruction: does phi intertwine F_2^3 XOR-sum with
     integer/Zeckendorf addition?  (expected NO -- documented)
  4. comparison with plain binary encoding n = a*8+b+1

Output: audits/Q6_ZECKENDORF_MAP.json
"""
import itertools
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_ZECKENDORF_MAP.json"

# ---------------- Zeckendorf machinery --------------------------------
FIB = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]


def zeck_rep(n):
    """Zeckendorf representation: list of Fibonacci VALUES."""
    out = []
    for f in reversed(FIB[2:]):       # F_3=2 .. upward, F_2=1 last
        if f <= n:
            out.append(f)
            n -= f
    return out


def zeck_weight(n):
    return len(zeck_rep(n))


def zeck_str(n):
    """bit string over weights [1,2,3,5,8,...] (Zeckendorf digits)."""
    rep = set(zeck_rep(n))
    return tuple(1 if f in rep else 0 for f in FIB[1:])


# ---------------- valid strings ----------------------------------------
def valid_strings(L):
    """binary strings length L without consecutive 1s."""
    out = []
    for bits in itertools.product([0, 1], repeat=L):
        if all(not (bits[i] and bits[i + 1])
               for i in range(L - 1)):
            out.append(bits)
    return out


def count_check():
    res = {}
    for L in range(1, 9):
        res[L] = {"count": len(valid_strings(L)),
                  "F_{L+2}": FIB[L + 2]}
    return res


# ---------------- Candidate Z -------------------------------------------
W4 = [1, 2, 3, 5]                     # F_2..F_5 weights, L=4


def eval_string(s):
    return sum(w * b for w, b in zip(W4, s))


def build_trigram_map():
    """trigram state int s in 0..7 -> valid string -> value.
    Returns dict s -> (string, value) and checks bijectivity.

    IMPORTANT (honesty note): assigning to state s the string
    whose Zeckendorf VALUE is s makes V the identity -- the
    'Zeckendorf map' then collapses to the plain binary
    positional encoding phi = 8a + b.  The Zeckendorf content
    of this candidate is therefore TAUTOLOGICAL; what survives
    is the positional sector shadow documented below."""
    strs = valid_strings(4)
    by_val = {}
    for s in strs:
        by_val[eval_string(s)] = s
    vals = sorted(by_val)
    bijective = vals == list(range(8))
    return {s: by_val[s] for s in range(8)}, bijective, strs


def phi_Z(a, b, tmap):
    """pair state -> integer in 0..63 via Zeckendorf values."""
    va = eval_string(tmap[a])
    vb = eval_string(tmap[b])
    return 8 * va + vb


def lex_trigram_map():
    """NON-tautological variant: state s -> s-th valid string in
    LEXICOGRAPHIC order; V'(s) = its Zeckendorf value (a genuine
    permutation of 0..7, not identity)."""
    strs = sorted(valid_strings(4))
    return {s: strs[s] for s in range(8)}


def phi_lex(a, b, lmap):
    va = eval_string(lmap[a])
    vb = eval_string(lmap[b])
    return 8 * va + vb


# ---------------- sector membership --------------------------------------
def sector_of(a, b):
    """a,b are 3-bit ints; sector by deviation from reference 0."""
    da, db = a != 0, b != 0
    if not da and not db:
        return "1"
    if da and not db:
        return "7_L"
    if not da and db:
        return "7_R"
    return "49"


def main():
    res = {"fibonacci_counts": count_check()}

    tmap, bij, strs = build_trigram_map()
    res["trigram_bijection"] = {
        "valid_strings_L4": len(strs),
        "values_covered": sorted(set(eval_string(s) for s in strs)),
        "bijective_onto_0_7": bij,
        "tautology_warning": "V(s)=s by construction; phi_Z "
                             "reduces to binary encoding 8a+b",
        "map": {str(s): {"string": "".join(map(str, tmap[s])),
                         "value": eval_string(tmap[s])}
                for s in range(8)},
    }

    # NON-tautological lex variant
    lmap = lex_trigram_map()
    lex_vals = sorted(eval_string(lmap[s]) for s in range(8))
    res["lex_variant"] = {
        "V_prime_is_permutation": lex_vals == list(range(8)),
        "V_prime": {str(s): eval_string(lmap[s]) for s in range(8)},
        "note": "genuine relabeling; sector shadow persists "
                "(interval structure is a property of the "
                "product encoding 8f(a)+g(b), not of Zeckendorf)",
    }

    # phi on all 64 states
    phi = {}
    for a in range(8):
        for b in range(8):
            phi[(a, b)] = phi_Z(a, b, tmap)
    res["phi_injective"] = len(set(phi.values())) == 64

    # sector -> phi values
    sec_vals = {"1": [], "7_L": [], "7_R": [], "49": []}
    for (a, b), v in phi.items():
        sec_vals[sector_of(a, b)].append(v)
    res["sector_phi_values"] = {
        k: sorted(v) for k, v in sec_vals.items()}
    res["sector_sizes"] = {k: len(v) for k, v in sec_vals.items()}

    # Zeckendorf profile per sector (of phi+1, the 1-based code)
    prof = {}
    for k, vals in sec_vals.items():
        ws = [zeck_weight(v + 1) for v in vals]
        prof[k] = {"mean_weight": float(np_mean(ws)),
                   "min": min(ws), "max": max(ws),
                   "weights_hist": {str(w): ws.count(w)
                                    for w in sorted(set(ws))}}
    res["zeckendorf_weight_by_sector"] = prof

    # plain binary encoding comparison: n = a*8+b+1
    # NOTE: identical to phi_Z + 1, so profiles MUST coincide --
    # recorded to make the tautology explicit.
    res["tautology_check"] = (
        "phi_Z(a,b)+1 == a*8+b+1 for all (a,b): the two "
        "'encodings' are literally the same map")
    sec_bin = {"1": [], "7_L": [], "7_R": [], "49": []}
    for a in range(8):
        for b in range(8):
            sec_bin[sector_of(a, b)].append(a * 8 + b + 1)
    prof_bin = {}
    for k, vals in sec_bin.items():
        ws = [zeck_weight(v) for v in vals]
        prof_bin[k] = {"mean_weight": float(np_mean(ws)),
                       "min": min(ws), "max": max(ws)}
    res["zeckendorf_weight_by_sector_binary_encoding"] = prof_bin

    # sector shadow under the positional encoding (the REAL finding):
    # phi=8a+b =>  b==0 iff 8|phi ;  a==0 iff phi<8
    res["positional_sector_shadow"] = {
        "rule": "under n = 8a+b: sector 1 -> {0}; "
                "7_R -> {1..7}; 7_L -> {8,16,...,56} "
                "(multiples of 8); 49 -> non-multiples of 8 "
                "in 8..63",
        "meaning": "the deviation partition has an exact "
                   "arithmetic shadow in binary positional "
                   "encoding: 'second factor at reference' "
                   "<=> divisible by 8; 'first factor at "
                   "reference' <=> n < 8",
        "caveat": "property of ANY product encoding 8f(a)+g(b); "
                  "not specific to Zeckendorf",
    }

    # obstruction: does phi respect XOR?  test phi(a^c,b^d)
    # vs phi(a,b)+phi(c,d) type relations -- count exact hits
    xor_test = {"additive_hits": 0, "trials": 0}
    states = [(a, b) for a in range(8) for b in range(8)]
    for s1 in states[:16]:
        for s2 in states[:16]:
            xor_test["trials"] += 1
            a1, b1 = s1
            a2, b2 = s2
            lhs = phi[(a1 ^ a2, b1 ^ b2)]
            rhs = (phi[s1] + phi[s2]) % 64
            if lhs == rhs:
                xor_test["additive_hits"] += 1
    res["xor_addition_obstruction"] = xor_test

    res["verdict"] = {
        "counting_match": "F_6 = 8 = |T| is EXACT (strings of "
                          "length 4 without consecutive 1s); "
                          "no Fibonacci number equals 64 so "
                          "T x T admits no single-string "
                          "Zeckendorf code",
        "explicit_map": "injective maps T x T -> {0..63} exist "
                        "trivially; the Zeckendorf-value "
                        "labeling collapses to binary "
                        "positional encoding (tautology)",
        "real_finding": "positional sector shadow: under "
                        "n=8a+b the deviation partition reads "
                        "arithmetically -- b=0 iff 8|n, "
                        "a=0 iff n<8. Exact but encoding-generic",
        "zeckendorf_weight": "NOT a sector invariant "
                             "(weights 1-4 spread across all "
                             "sectors)",
        "xor_obstruction": "F_2^3 XOR vs integer addition "
                           "incompatible (partial hits only, "
                           "no homomorphism possible: F_2^3 "
                           "exponent 2 vs Z_64 exponent 64)",
        "status": "M8: explicit injective map EXISTS "
                  "(positional); a CANONICAL Zeckendorf-based "
                  "coding respecting the group law or the "
                  "sector partition non-trivially remains OPEN",
    }
    OUT.write_text(json.dumps(res, indent=2, default=str))
    print(json.dumps(res, indent=2, default=str))


def np_mean(xs):
    return sum(xs) / len(xs) if xs else 0.0


if __name__ == "__main__":
    main()
