#!/usr/bin/env python3
"""Sphere-based discrete/continuous bridge: exact geometry plus numeric audit."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

PHI = (1.0 + np.sqrt(5.0)) / 2.0

def superaurea_root() -> float:
    """Unique positive root of s^3-s^2-1, by bisection on [1,2]."""
    lo, hi = 1.0, 2.0
    for _ in range(100):
        mid = (lo + hi) / 2.0
        if mid**3 - mid**2 - 1.0 > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2.0

S = superaurea_root()
Q = S - 1.0

def golden_scale(t: float, radius0: float = 1.0) -> float:
    """Continuous extension R_phi(t)=R0*phi^(-t); integers recover Pellis radii."""
    if radius0 <= 0 or t < 0:
        raise ValueError("require radius0 > 0 and t >= 0")
    return float(radius0 * PHI**(-t))

def superaurea_scale(t: float, radius0: float = 1.0) -> float:
    """Continuous extension R_s(t)=R0*(s-1)^t; integers recover contraction levels."""
    if radius0 <= 0 or t < 0:
        raise ValueError("require radius0 > 0 and t >= 0")
    return float(radius0 * Q**t)

def sphere_section_radius(radius: float, offset: float) -> float:
    """Radius of the planar section of a sphere by a plane offset from center."""
    if radius <= 0 or abs(offset) > radius:
        raise ValueError("require radius > 0 and |offset| <= radius")
    return float(np.sqrt(max(0.0, radius**2 - offset**2)))

def projected_ellipse(radius: float, offset: float, tilt: float) -> tuple[float, float]:
    """Semiaxes of the orthographic projection of a section circle."""
    if not 0.0 <= tilt <= np.pi / 2.0:
        raise ValueError("tilt must lie in [0, pi/2]")
    r = sphere_section_radius(radius, offset)
    return r, r * float(np.cos(tilt))

def internal_ellipse_is_contained(radius: float, a: float, b: float, z0: float = 0.0) -> bool:
    """Check that (a cos t,b sin t,z0) lies in the solid ball."""
    if radius <= 0 or a < 0 or b < 0:
        return False
    return max(a, b)**2 + z0**2 <= radius**2 + 1e-12

def vesica_chord(radius: float, distance: float) -> float:
    if radius <= 0 or not 0 <= distance <= 2*radius:
        raise ValueError("require radius > 0 and 0 <= distance <= 2R")
    return float(2*np.sqrt(radius**2 - distance**2/4))

def vesica_chord_ratio(distance_over_radius: float) -> float:
    """Common-chord length divided by R; x=d/R lies in [0,2]."""
    if not 0.0 <= distance_over_radius <= 2.0:
        raise ValueError("require 0 <= d/R <= 2")
    return float(np.sqrt(max(0.0, 4.0 - distance_over_radius**2)))

def vesica_sphere_section_pair(radius: float, distance: float) -> tuple[float, float]:
    """Return Vesica chord and the diameter of the sphere section at offset d/2."""
    if radius <= 0 or not 0.0 <= distance <= 2.0 * radius:
        raise ValueError("require radius > 0 and 0 <= distance <= 2R")
    chord = vesica_chord(radius, distance)
    section_diameter = 2.0 * sphere_section_radius(radius, distance / 2.0)
    return chord, section_diameter

def golden_section_crossing_parameter() -> float:
    """t where R0*(psi-1)^t = R0/sqrt(phi), with psi-1=psi**-2."""
    return float(np.log(PHI) / (4.0 * np.log(S)))

def vesica_lens_area(radius: float, distance: float) -> float:
    if radius <= 0 or not 0 <= distance <= 2*radius:
        raise ValueError("require radius > 0 and 0 <= distance <= 2R")
    return float(2*radius**2*np.arccos(distance/(2*radius))
                 - distance/2*np.sqrt(4*radius**2-distance**2))

def scale_hierarchies(radius0: float = 1.0, levels: int = 12) -> dict:
    if radius0 <= 0 or levels < 1:
        raise ValueError("radius0 and levels must be positive")
    n = np.arange(levels, dtype=int)
    return {"n": n, "golden_pellis": radius0*PHI**(-n),
            "superaurea_contraction": radius0*Q**n}

def run_checks() -> dict:
    a, b = projected_ellipse(1.0, 0.0, np.pi/3)
    scales = scale_hierarchies(levels=8)
    chord = vesica_chord(1.0, 1.0)
    area = vesica_lens_area(1.0, 1.0)
    checks = {
        "phi_squared_phi_plus_one": abs(PHI**2-PHI-1) < 1e-14,
        "superaurea_cubic": abs(S**3-S**2-1) < 1e-14,
        "superaurea_q_equals_s_inverse_square": abs(Q-S**(-2)) < 1e-14,
        "sphere_section_center": abs(sphere_section_radius(1,0)-1) < 1e-14,
        "sphere_tangent_section": abs(sphere_section_radius(1,1)) < 1e-14,
        "projected_ellipse_semiaxes": abs(a-1)<1e-14 and abs(b-.5)<1e-14,
        "ellipse_inside_ball": internal_ellipse_is_contained(1,.8,.5,.3),
        "ellipse_outside_ball_rejected": not internal_ellipse_is_contained(1,.95,.8,.5),
        "vesica_chord_at_d_R": abs(chord-np.sqrt(3)) < 1e-14,
        "vesica_area_at_d_R": abs(area-(2*np.pi/3-np.sqrt(3)/2)) < 1e-14,
        "vesica_chord_range_at_coincident_limit": abs(vesica_chord_ratio(0.0)-2.0) < 1e-14,
        "vesica_chord_range_at_tangency": abs(vesica_chord_ratio(2.0)) < 1e-14,
        "vesica_chord_ratio_at_canonical_distance": abs(vesica_chord_ratio(1.0)-np.sqrt(3)) < 1e-14,
        "vesica_equals_sphere_section_diameter": all(abs(a-b) < 1e-13 for a,b in (vesica_sphere_section_pair(1.0, 0.25), vesica_sphere_section_pair(1.0, 1.0), vesica_sphere_section_pair(1.0, 1.75))),
        "golden_section_radius": abs(sphere_section_radius(1.0, 1.0/PHI)-1.0/np.sqrt(PHI)) < 1e-14,
        "golden_vesica_section": abs(vesica_chord(1.0, 2.0/PHI)-2.0/np.sqrt(PHI)) < 1e-14,
        "golden_crossing_parameter": abs(superaurea_scale(golden_section_crossing_parameter())-1.0/np.sqrt(PHI)) < 1e-13,

        "golden_ratio_of_scales": np.allclose(scales["golden_pellis"][1:]/scales["golden_pellis"][:-1],1/PHI),
        "superaurea_ratio_of_scales": np.allclose(scales["superaurea_contraction"][1:]/scales["superaurea_contraction"][:-1],Q),
        "golden_continuous_extension_matches_integer_levels": all(abs(golden_scale(float(k))-scales["golden_pellis"][k]) < 1e-14 for k in range(8)),
        "superaurea_continuous_extension_matches_integer_levels": all(abs(superaurea_scale(float(k))-scales["superaurea_contraction"][k]) < 1e-14 for k in range(8)),
    }
    checks = {name: bool(value) for name, value in checks.items()}
    assert all(checks.values()), checks
    return {"status":"PASS","checks":checks,
            "constants":{"phi":float(PHI),"superaurea_s":float(S),"superaurea_q":float(Q)},
            "vesica_at_d_equals_R":{"common_chord":chord,"lens_area":area},
            "scope":"exact elementary geometry plus floating-point checks; no physical derivation"}

def render(output: Path, levels: int = 9) -> dict:
    scales = scale_hierarchies(levels=levels)
    t = np.linspace(0,2*np.pi,500)
    fig, axes = plt.subplots(1,3,figsize=(15,4.8))
    ax=axes[0]
    for d in np.linspace(0,.92,7):
        r=sphere_section_radius(1,float(d))
        ax.plot(r*np.cos(t),np.full_like(t,d),lw=1.5)
    ax.set_aspect("equal"); ax.set_title("Sezioni circolari della sfera")
    ax.set_xlabel("raggio della sezione"); ax.set_ylabel("offset del piano"); ax.grid(alpha=.2)
    ax=axes[1]
    for tilt in (0,np.pi/6,np.pi/3,np.pi/2.35):
        aa,bb=projected_ellipse(1,0,tilt)
        ax.plot(aa*np.cos(t),bb*np.sin(t),lw=1.8,label=f"inclinazione={np.rad2deg(tilt):.0f}°")
    ax.set_aspect("equal"); ax.set_title("Proiezioni ellittiche")
    ax.set_xlabel("asse maggiore"); ax.set_ylabel("asse minore"); ax.legend(fontsize=8); ax.grid(alpha=.2)
    ax=axes[2]; n=scales["n"]; t_cont=np.linspace(0,max(1,levels-1),400)
    ax.semilogy(t_cont,[golden_scale(float(t)) for t in t_cont],label=r"$R_0\phi^{-t}$")
    ax.semilogy(t_cont,[superaurea_scale(float(t)) for t in t_cont],label=r"$R_0(s-1)^t$")
    ax.semilogy(n,scales["golden_pellis"],"o",ms=4)
    ax.semilogy(n,scales["superaurea_contraction"],"s",ms=4)
    ax.set_title("Due gerarchie di scala"); ax.set_xlabel("livello n")
    ax.set_ylabel("raggio normalizzato"); ax.grid(alpha=.2); ax.legend(fontsize=8)
    fig.suptitle("Ponte discreto-continuo: sfera, cerchi, ellissi, phi e superaurea",fontsize=13)
    fig.tight_layout(); output.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(output,dpi=180,bbox_inches="tight"); plt.close(fig)
    return {"status":"NUMERIC","figure":str(output),
            "finite_samples":{"sphere_offsets":7,"ellipse_tilts":4,"scale_levels":levels},
            "infinite_families":"continuous offset/tilt/curve parameters; plot is a finite sample"}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only",action="store_true")
    parser.add_argument("--output",type=Path,default=Path("q6_sphere_continuous_bridge.png"))
    parser.add_argument("--levels",type=int,default=9)
    args=parser.parse_args()
    print(json.dumps(run_checks(),indent=2,ensure_ascii=False))
    if not args.check_only:
        print(json.dumps(render(args.output,args.levels),indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
