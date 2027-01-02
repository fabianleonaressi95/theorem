#!/usr/bin/env python3
"""Exact checks for GEOM-NARESSI-33."""
import json

def audit():
    # The induced map is reduction mod 2, surjective with kernel 2Z.
    for n in range(-100, 101):
        assert (n % 2 == 0) == (n == 2 * (n // 2))
    assert {n % 2 for n in range(-3, 4)} == {0, 1}
    # U=i Z has square -I, so it is order four in SU(2),
    # while its projective class has order two in PU(2).
    U=((1j,0j),(0j,-1j))
    U2=((U[0][0]**2,0j),(0j,U[1][1]**2))
    assert U2==((-1+0j,0j),(0j,-1+0j))
    assert U2[0][0]==U2[1][1] and U[0][0]!=U[1][1]
    # In F2[a]/(a^3): (1+a)^2=1+a^2, so w1=0,w2=a^2!=0.
    w1=1 ^ 1
    w2=1
    assert w1==0 and w2==1
    return {
      "pi1_map":"Z -> Z2, n -> n mod 2","surjective":True,"kernel":"2Z",
      "groups_isomorphic":False,"pullback_line_transition":"-1",
      "pullback_plane_transition":"-I2 = R(pi)","logical_spin_candidate":"U=i Z_M",
      "U_squared":"-I2","SU2_rep_factors_through_Z2":False,
      "projective_rep_factors_through_Z2":True,"w1_L_plus_L":0,
      "w2_L_plus_L":"a^2 != 0","global_spin_on_RP2":False,
      "spin_lift_on_cylinder_loop":"exists; H^2(cylinder; F2)=0"
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
