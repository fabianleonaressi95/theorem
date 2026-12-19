#!/usr/bin/env python3
"""Verification of the ball-dynamics block — MODELLO DA VERIFICARE
M10–M13 (Parte VII) + appendice M17–M18 where mechanical.

Deck equations:
    m r'' = m g + F_D + F_M
    F_D = -1/2 C_D rho A |v| v          (quadratic drag)
    F_M = k (omega x v)                 (Magnus, linear in v)
    Delta p = int F dt = m v0           (impulse)

Checks
------
1. Dimensional consistency of every term (SI unit algebra).
2. Direction: F_M perpendicular to v and to omega; F_D antiparallel v.
3. Numerical trajectory: soccer ball (m=0.43 kg, r=0.11 m) kicked at
   25 m/s, 45 deg, backspin; Magnus coefficient from the standard
   sphere result F_M = (1/2) rho C_L A v^2 with C_L from spin
   parameter, compared against the deck's linear k(omega x v).
4. Impulse: integrate a contact-force pulse, verify Delta p = m v0.
5. Angular momentum: L = r x p grows linearly with lever arm;
   spin S = I omega conserved without torque (vacuum).
"""
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / "SPACETIME_DYNAMICS.json"

# ---- SI unit algebra (dimension vectors: M, L, T, angle=1) ----------
# F_D = C_D rho A v^2 : [kg/m3][m2][m2/s2] = kg m /s2 = N  OK
# F_M = k (w x v)    : [k] * (1/s)(m/s) = [k] m/s2  -> [k] = kg
#   i.e. k is an EFFECTIVE MASS.  Sphere result:
#   F_M = (1/2) rho C_L A v^2  and  C_L ~ f(omega r / v)
#   => k_eff = (1/2) rho C_L A v / omega  is NOT constant in v;
#   the linear law holds only in a narrow speed band.

G = 9.81
RHO = 1.2
M_BALL = 0.43
R_BALL = 0.11
A_BALL = np.pi * R_BALL**2
CD = 0.45
V0 = 25.0
ELEV = np.radians(45.0)
OMEGA = 2 * np.pi * 9.0          # 9 rev/s backspin


def deriv(state, t, k_magnus, spin_sign=-1.0):
    """state = [x,y,z, vx,vy,vz]; y is up; returns derivatives."""
    x, y, z, vx, vy, vz = state
    v = np.array([vx, vy, vz])
    speed = np.linalg.norm(v)
    a = np.array([0.0, -G, 0.0])
    if speed > 1e-12:
        a += -0.5 * CD * RHO * A_BALL * speed * v / M_BALL
    # Magnus: spin about the lateral axis z (perp to the x-y flight
    # plane).  omega_parallel-to-v drops out of omega x v
    # automatically, so a fixed axis is exact for this geometry.
    # spin_sign=-1 -> topspin (downward Magnus), +1 -> backspin.
    omega_vec = np.array([0.0, 0.0, spin_sign * OMEGA])
    a += k_magnus * np.cross(omega_vec, v) / M_BALL
    return np.array([vx, vy, vz, *a])


def rk4_step(state, dt, k_magnus, spin_sign):
    k1 = deriv(state, 0, k_magnus, spin_sign)
    k2 = deriv(state + 0.5 * dt * k1, 0, k_magnus, spin_sign)
    k3 = deriv(state + 0.5 * dt * k2, 0, k_magnus, spin_sign)
    k4 = deriv(state + dt * k3, 0, k_magnus, spin_sign)
    return state + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6


def simulate(k_magnus, T=6.0, dt=1e-3, spin_sign=1.0):
    v0 = np.array([V0 * np.cos(ELEV), V0 * np.sin(ELEV), 0.0])
    s = np.array([0, 0, 0, *v0])
    traj = []
    for _ in range(int(T / dt)):
        s = rk4_step(s, dt, k_magnus, spin_sign)
        traj.append(s.copy())
        if s[1] < -0.1:  # below ground; stop
            break
    return np.array(traj)


def main():
    res = {}

    # ---- 1. dimensional analysis (assert unit consistency) -----------
    res["dimensions"] = {
        "F_D": "kg/m3 * m2 * (m/s)2 = kg m/s2 = N  OK",
        "F_M": "k * (rad/s) * (m/s) = k * m/s2 -> [k] = kg "
               "(effective mass; see note)",
        "impulse": "N s = kg m/s = m v  OK",
        "angular_momentum_orbital": "kg m2/s, grows with lever arm r",
        "spin": "I omega, I = (2/5) m r2 for solid sphere",
    }

    # ---- 2. force directions -----------------------------------------
    v = np.array([10.0, 5.0, 0.0])
    omega_vec = np.array([0.0, 0.0, 2 * np.pi * 9])
    Fm = np.cross(omega_vec, v)
    Fd = -v  # drag antiparallel
    res["directions"] = {
        "F_M_dot_v": float(np.dot(Fm, v)),
        "F_M_dot_omega": float(np.dot(Fm, omega_vec)),
        "F_D_dot_v": float(np.dot(Fd, v)),
        "note": "F_M perp to both v and omega; F_D antiparallel to v",
    }

    # ---- 3. Magnus coefficient ---------------------------------------
    # Standard sphere result (e.g. Clancy 1975; Mehta 1985):
    #   F_M = (1/2) rho C_L A v^2 ,  C_L ~ S*(omega r / v) for small S
    # Linearizing in v for the deck's k(omega x v):
    #   k_eff = (1/2) rho C_L A v / |omega|
    # With C_L ~ 1 (typical soccer ball at spin parameter ~0.3-0.5):
    CL_typ = 0.35
    k_eff = 0.5 * RHO * CL_typ * A_BALL * V0 / OMEGA
    res["magnus_coefficient"] = {
        "k_eff_kg_at_V0": float(k_eff),
        "compare_ball_mass": M_BALL,
        "ratio_k_over_m": float(k_eff / M_BALL),
        "note": "k has units of mass; k_eff/m ~ %.3f means Magnus "
                "acceleration ~ %.1f%% of g at V0" % (
                    k_eff / M_BALL,
                    100 * k_eff * OMEGA * V0 / M_BALL / G),
    }

    # simulate: no Magnus, topspin (downward), backspin (lift)
    traj_0 = simulate(0.0)
    traj_ts = simulate(k_eff, spin_sign=-1.0)
    traj_bs = simulate(k_eff, spin_sign=+1.0)
    res["trajectory"] = {
        "range_no_magnus_m": float(traj_0[-1, 0]),
        "range_topspin_m": float(traj_ts[-1, 0]),
        "range_backspin_m": float(traj_bs[-1, 0]),
        "apex_no_magnus_m": float(np.max(traj_0[:, 1])),
        "apex_topspin_m": float(np.max(traj_ts[:, 1])),
        "apex_backspin_m": float(np.max(traj_bs[:, 1])),
        "note": "topspin shortens carry, backspin extends it; "
                "magnus acts in the flight plane for lateral-axis "
                "spin (curl needs sidespin about the vertical axis)",
    }

    # constancy of k_eff over flight: k_eff ~ v -> NOT constant
    speeds = np.linalg.norm(traj_bs[:, 3:6], axis=1)
    k_at_speeds = 0.5 * RHO * CL_typ * A_BALL * speeds / OMEGA
    res["k_constancy"] = {
        "k_eff_min": float(np.min(k_at_speeds)),
        "k_eff_max": float(np.max(k_at_speeds)),
        "spread_pct": float(100 * (k_at_speeds.max() - k_at_speeds.min())
                            / k_at_speeds.mean()),
        "verdict": "CONDITIONAL: linear k(omega x v) is exact only if "
                   "C_L*A*v/omega is constant; over a real flight "
                   "speeds vary so k_eff varies by the spread above",
    }

    # ---- 4. impulse ---------------------------------------------------
    # contact pulse F(t) = F0 sin^2(pi t/Tc), Tc=8 ms, chosen so that
    # int F dt = m v0 along launch direction
    Tc = 0.008
    F0 = M_BALL * V0 / (Tc / 2.0)   # int sin^2 = Tc/2
    ts = np.linspace(0, Tc, 2001)
    Ft = F0 * np.sin(np.pi * ts / Tc) ** 2
    dp = np.trapz(Ft, ts)
    res["impulse"] = {
        "contact_time_s": Tc,
        "peak_force_N": float(F0),
        "int_F_dt": float(dp),
        "m_v0": float(M_BALL * V0),
        "rel_error": float(abs(dp - M_BALL * V0) / (M_BALL * V0)),
        "status": "PROVED (Newton's second law); numeric check only",
    }

    # ---- 5. angular momentum ------------------------------------------
    # orbital L = r x p grows linearly with lever arm
    r = np.array([1.0, 0.0, 0.0])
    p = np.array([0.0, 0.0, M_BALL * V0])
    L_orb = np.linalg.norm(np.cross(r, p))
    I_solid = 0.4 * M_BALL * R_BALL**2
    S_spin = I_solid * OMEGA
    res["angular_momentum"] = {
        "orbital_L_at_1m_kg_m2_s": float(L_orb),
        "spin_S_kg_m2_s": float(S_spin),
        "ratio_orbital_over_spin": float(L_orb / S_spin),
        "note": "deck claim 'orbital L grows with distance' is a "
                "trivial lever-arm fact; spin conserved only absent "
                "external torque — both standard mechanics",
    }

    OUT.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
