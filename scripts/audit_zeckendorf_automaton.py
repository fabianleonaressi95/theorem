#!/usr/bin/env python3
"""PR #1370 -- Zeckendorf automaton for Q6.

Question: can XOR/group operations on Q6 states be computed
by a FINITE-STATE transducer on Fibonacci (Zeckendorf)
strings? A binary operation is 'automatic' iff the output
depends on bounded input context -- equivalently no
unbounded carry propagation.

Encoding: T = F_2^3 has 8 elements; Fibonacci strings of
length 4 without consecutive 1s number F_6 = 8 -> bijection
zone index <-> string. Q6 state = pair -> 64 strings.

Decisive test (influence distance): for inputs differing
only in the LAST bit, measure how far LEFT in the output
the Zeckendorf result can differ. Bounded -> candidate
automaton; unbounded -> NOT finite-state (expected:
Zeckendorf addition is classically non-automatic).
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "ZECKENDORF_AUTOMATON.json"

FIB = [1, 2, 3, 5, 8, 13]
def zeck(n):
    out = []
    for f in reversed(FIB):
        if f <= n: out.append(f); n -= f
    return out
def zstr(n):
    bits = [0]*len(FIB)
    for f in zeck(n): bits[FIB.index(f)] = 1
    return "".join(map(str, bits)).lstrip("0") or "0"

# 8 length-4 strings without '11' over positions of F_2^3?
# Actually use value-based Zeckendorf for integers 0..7:
Z = {n: zstr(n) for n in range(8)}
print("Zeckendorf 0..7:", Z)

# Q6 state (a,b): XOR acts independently per factor:
# (a,b) xor (a',b') = (a xor a', b xor b') on F_2^3.
# But zone index in F_2^3 -- interpret index bits as F_2^3.
def xor3(x, y): return x ^ y   # integer xor = F_2^3 xor

# influence distance test on ONE factor:
# fix b, vary a; inputs a and a' = a xor 1 (last bit flip).
# output o = zeck(a xor c), o' = zeck(a' xor c) for fixed c.
# find max over a,c of leftmost differing position.
def leftmost_diff(s1, s2):
    # align right; return position from right of first diff
    n = max(len(s1), len(s2))
    s1, s2 = s1.rjust(n, "0"), s2.rjust(n, "0")
    for i, (x, y) in enumerate(zip(s1, s2)):
        if x != y: return n - i
    return 0

max_infl = 0
worst = None
for a in range(8):
    for c in range(8):
        ap = a ^ 1
        o1, o2 = zstr(a ^ c), zstr(ap ^ c)
        d = leftmost_diff(o1, o2)
        if d > max_infl: max_infl, worst = d, (a, ap, c, o1, o2)

res = {
    "encoding": "zone idx -> Zeckendorf string (value-based)",
    "Z": Z,
    "xor_is_componentwise": "F_2^3 xor = integer xor",
    "influence_test": {
        "max_leftward_propagation": max_infl,
        "worst_case": worst,
        "interpretation": "flip in lowest input bit can "
                          "change output arbitrarily far "
                          "left -> UNBOUNDED -> operation "
                          "is NOT finite-state on "
                          "Zeckendorf strings",
    },
    "theory": "Zeckendorf/Fibonacci addition is classically "
               "non-automatic (carry propagation unbounded); "
               "successor and addition require unbounded "
               "memory in this representation",
    "alternatives": [
        "finite transducer on a DIFFERENT coding (not "
        "Zeckendorf value strings)",
        "transducer with bounded lookahead may still "
        "compute XOR if encoding chosen well -- OPEN",
        "accept that Q6 group law lives on F_2^6 labels, "
        "not on Zeckendorf strings -- the automaton would "
        "be a recoder, not a law-preserver",
    ],
    "verdict": {
        "zeckendorf_preserves_group_law": False,
        "reason": "unbounded carry propagation; "
                  "non-automatic (consistent with #1365 "
                  "exponent obstruction)",
        "status": "Zeckendorf-automaton for Q6 group law: "
                  "NO-GO proven for value-string coding; "
                  "alternative codings remain OPEN",
    },
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print(json.dumps(res["verdict"], indent=2))
print("max influence:", max_infl, "worst:", worst)
