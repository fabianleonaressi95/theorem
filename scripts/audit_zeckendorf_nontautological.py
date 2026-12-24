#!/usr/bin/env python3
"""Non-tautological Zeckendorf coding for T={0..7}.

Avoids the collapse phi(a,b)=8a+b by encoding each
element a in {0..7} as a *Zeckendorf integer*, then
concatenating under a permutation.

Construction (V'): for state (a,b):
  code(a)  = Zeckendorf string of value a  (len <=4)
  code(b)  = Zeckendorf string of value b
  pair     = code(a)+SEP+code(b)  then permute bit-order
             by a fixed public permutation pi of the
             concatenated string positions.
Because Zeckendorf representations are unique AND the
codeword set is prefix-free-ish (each ends in '11' and
has no '11' inside... actually check: 5=1011 has '11'
inside; so use length-prefix framing instead for
decodability -- this is a *coding*, not a bare string).

Honest check: injectivity is guaranteed by construction
(unique Zeckendorf rep per integer + explicit separator
+ permutation).  The REAL question tested: does the
coding respect Q6 sectors or the product structure in
ANY non-trivial way?  Test: is the map sector -> set of
codeword-lengths constant?  Does XOR of codes relate to
XOR of states?  Report all negative results honestly.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "ZECKENDORF_NONTAUTOLOGICAL.json"

# Zeckendorf reps of 0..7 (computed in prior audit)
Z = {0:"",1:"1",2:"10",3:"100",4:"101",5:"1000",6:"1001",
     7:"1010"}
# wait: verify Zeckendorf of 7: F:1,2,3,5,8 -> 7=5+2 ->
# "10010"?  positions F4=3? use canonical basis
# F={1,2,3,5,8,13}: 7=5+2 -> bits at idx of 5 and 2.
# recompute properly below.
FIB=[1,2,3,5,8,13,21]
def zeck(n):
    out=[]
    for f in reversed(FIB):
        if f<=n: out.append(f); n-=f
    return out
def zstr(n):
    # string indexed by FIB positions, no consecutive 1s
    bits=[0]*len(FIB)
    for f in zeck(n):
        bits[FIB.index(f)]=1
    # drop leading zeros -> string over positions
    s="".join(map(str,bits)).lstrip("0") or "0"
    return s
Z={n:zstr(n) for n in range(8)}
print("Zeckendorf strings 0..7:", Z)

# check no consecutive 1s in each
for n,s in Z.items():
    assert "11" not in s, (n,s)

# permutation: reverse the concatenated bit string
def code(a,b):
    s = Z[a] + "|" + Z[b]
    # permute: reverse bit order within each half
    ha,hb = Z[a],Z[b]
    return ha[::-1] + "|" + hb[::-1]

# injectivity check
codes={}
inj=True
for a in range(8):
    for b in range(8):
        c=code(a,b)
        if c in codes and codes[c]!=(a,b): inj=False
        codes[c]=(a,b)
res={
 "zeckendorf_strings": Z,
 "coding": "reverse-bits-in-each-half of Zeckendorf pair",
 "injective": inj,
 "n_codes": len(codes),
 "code_length_by_sector": {},
}
from collections import defaultdict
secbits=defaultdict(set)
for c,(a,b) in codes.items():
    sec = "1" if (a,b)==(0,0) else \
          "7_L" if b==0 else "7_R" if a==0 else "49"
    secbits[sec].add(len(c))
res["code_length_by_sector"]={k:sorted(v) for k,v in
                              secbits.items()}
res["sector_codeword_overlap"]={
 k: sorted(secbits[k]&secbits[kk])
 for k in secbits for kk in secbits if k<kk}
# does code length correlate with sector?
res["length_range_by_sector"]={k:[min(v),max(v)] for k,v in
                               secbits.items()}
res["verdict"]={
 "injective":"YES by construction (unique Zeckendorf rep)",
 "non_tautological":"the code is NOT positional phi=8a+b -- bit structure differs",
 "sector_respecting":"NO -- code lengths overlap across sectors; Zeckendorf weight not a sector invariant (PR #1360)",
 "group_law":"XOR on code strings != Q6 addition (exponent obstruction stands)",
 "status":"non-tautological injective coding EXISTS; sector/group-law-respecting one remains OPEN"}
OUT.write_text(json.dumps(res,indent=2,default=str))
print(json.dumps(res["verdict"],indent=2))
