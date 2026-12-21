#!/usr/bin/env python3
"""Standard-library audit of the T303 Spin(3) lift."""
from __future__ import annotations
import json
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class Quaternion:
    w: float
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0

    def __mul__(self, b: "Quaternion") -> "Quaternion":
        a = self
        return Quaternion(
            a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,
            a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,
            a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,
            a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w)

    def __pow__(self, n: int) -> "Quaternion":
        if n < 0:
            raise ValueError("negative powers are not used")
        out, base = Quaternion(1.0), self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n >>= 1
        return out

    def norm(self) -> float:
        return math.sqrt(self.w*self.w+self.x*self.x+self.y*self.y+self.z*self.z)

def spin_lift(theta: float) -> Quaternion:
    h = theta/2.0
    return Quaternion(math.cos(h), 0.0, 0.0, math.sin(h))

def close(a: Quaternion, b: Quaternion, tol: float = 1e-12) -> bool:
    return max(abs(x-y) for x,y in zip(
        (a.w,a.x,a.y,a.z),(b.w,b.x,b.y,b.z))) <= tol

def audit() -> dict:
    one, minus_one = Quaternion(1.0), Quaternion(-1.0)
    q = spin_lift(2*math.pi/3)
    q8 = spin_lift(math.pi/8)
    q8_8, q8_16, q8_32 = q8**8, q8**16, q8**32
    checks = {
        "C3_lift_q_cubed_equals_minus_one": close(q**3, minus_one),
        "C3_lift_q_sixth_equals_plus_one": close(q**6, one),
        "two_pi_lift_equals_minus_one": close(spin_lift(2*math.pi), minus_one),
        "four_pi_lift_equals_plus_one": close(spin_lift(4*math.pi), one),
        "eight_pi8_steps_are_so3_half_turn": close(q8_8, Quaternion(0,0,0,1)),
        "sixteen_pi8_steps_lift_to_minus_one": close(q8_16, minus_one),
        "thirty_two_pi8_steps_lift_to_plus_one": close(q8_32, one),
    }
    return {
        "audit": "T303 Spin(3) lift",
        "status": "PASS" if all(checks.values()) else "FAIL",
        "checks": checks,
        "c3_lift": {"rotation_degrees":120,
                    "q":[q.w,q.x,q.y,q.z],
                    "q_cubed":[(q**3).w,(q**3).x,(q**3).y,(q**3).z],
                    "q_sixth":[(q**6).w,(q**6).x,(q**6).y,(q**6).z]},
        "pi_over_8": {"so3_increment_degrees":22.5,
                      "spin_half_angle_degrees":11.25,
                      "eight_steps_total_so3_degrees":180,
                      "sixteen_steps_lift":[q8_16.w,q8_16.x,q8_16.y,q8_16.z],
                      "thirty_two_steps_lift":[q8_32.w,q8_32.x,q8_32.y,q8_32.z]},
        "scope": {"3_2_8_24":"CONJECTURAL_BOOKKEEPING_ONLY; 24=3*8 is not a proved incidence count",
                  "panel_to_spin_connection":"OPEN",
                  "tribonacci_to_spin_connection":"OPEN",
                  "q6_left_right_spinor_coupling":"OPEN"}
    }

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
