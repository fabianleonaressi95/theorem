#!/usr/bin/env python3
"""Exact obstruction audit for geometry-only P2 sheet selection."""
from fractions import Fraction as F
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audit_vesica_p2_nine_loop_wyler_bridge import M0, K0, inv, mm, charpoly

D = (
    (F(-1,2),F(-1,2),F(0),F(1),F(0),F(0)),
    (F(0),F(-1,2),F(-1,2),F(0),F(1),F(0)),
    (F(-1,2),F(0),F(-1,2),F(0),F(0),F(1)),
)
EH = ((-4,0),(0,-4),(4,4),(-1,-1),(1,0),(0,1))
E3 = ((1,0),(0,1),(-1,-1),(-1,-1),(1,0),(0,1))
C = ((0,0,1,0,0,0),(1,0,0,0,0,0),(0,1,0,0,0,0),
     (0,0,0,0,0,1),(0,0,0,1,0,0),(0,0,0,0,1,0))
S = ((0,1,0,0,0,0),(1,0,0,0,0,0),(0,0,1,0,0,0),
     (0,0,0,1,0,0),(0,0,0,0,0,1),(0,0,0,0,1,0))
RC = ((-1,-1),(1,0))
RS = ((0,1),(1,0))

def tr(A):
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))

def add(A,B):
    return tuple(tuple(A[i][j]+B[i][j] for j in range(len(A[0]))) for i in range(len(A)))

def scale(c,A):
    return tuple(tuple(c*x for x in row) for row in A)

def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))

def rep_ok(V,P,R):
    return mul(P,V)==mul(V,R)

def audit():
    M=tuple(tuple(F(x) for x in row) for row in M0)
    K=tuple(tuple(F(x) for x in row) for row in K0)
    DtD=mul(tr(D),D)
    Ko=add(K,scale(F(2),DtD))
    even=charpoly(mul(inv(M),K))
    odd=charpoly(mul(inv(M),Ko))
    checks={
      "mu_half_is_standard_D3": rep_ok(EH,C,RC) and rep_ok(EH,S,RS),
      "mu_three_is_same_standard_D3": rep_ok(E3,C,RC) and rep_ok(E3,S,RS),
      "transport_matrix_symmetric": DtD==tr(DtD),
      "even_sheet_polynomial_unchanged": even==(F(1),F(-9),F(117,4),F(-41),F(93,4),F(-9,2),F(0)),
      "odd_sheet_polynomial_exact": odd==(F(1),F(-81,8),F(9465,256),F(-29513,512),F(2241,64),F(-3645,512),F(0)),
    }
    return {
      "status":"PASS" if all(checks.values()) else "FAIL",
      "checks":checks,
      "D3":{
        "character_identity_rotation_reflection":[2,-1,0],
        "mu_1_over_2_basis":[list(r) for r in EH],
        "mu_3_basis":[list(r) for r in E3],
        "rotation_matrix":[list(r) for r in RC],
        "reflection_matrix":[list(r) for r in RS],
        "conclusion":"Both eigenspaces carry equivalent standard 2D D3 representations. D3 symmetry alone does not canonically select one copy."
      },
      "transport":{
        "bilinear_form":"B_T((u+,u-),(v+,v-))=(D u+ - D u-) dot (D v+ - D v-)",
        "D":[[str(x) for x in row] for row in D],
        "even_charpoly":[str(x) for x in even],
        "odd_charpoly":[str(x) for x in odd],
        "odd_roots":["0","5/2","(61-sqrt(1993))/32 (double)","(61+sqrt(1993))/32 (double)"],
        "conclusion":"The even sheet sector retains mu=1/2. This candidate transport does not eliminate the level-1 sector."
      },
      "epistemic_status":{
        "EXACT":["P2 eigenspace bases","D3 representation matrices and characters","candidate sheet-transport bilinear form and exact characteristic polynomials"],
        "OPEN":["canonical physical hinge/anti-twin transport","an independent selection rule excluding level 1","derivation of reduced {0,4,6} spectrum"]
      }
    }

if __name__=="__main__":
    import json
    report=audit()
    print(json.dumps(report,indent=2))
    if report["status"]!="PASS":
        raise SystemExit("P2 sheet-transport obstruction audit failed")
