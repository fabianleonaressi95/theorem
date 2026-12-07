#!/usr/bin/env python3
"""PSU vector field on a rotating-black-hole hourglass (model).

STATUS: phenomenological ansatz, NOT a derived field theory.  This
module assembles the geometric ingredients already certified in the
repository into a single computable vector field:

  - PSU lattice: Planck-scale spherical units placed on the two
    lobes of an hourglass (two polar caps joined at an equatorial
    throat), using the 6 golden/icosahedral axes of the IVM spinor
    audit as fundamental PSU orientations.
  - two sectors: PSU  g^+ = g^c + g^r  vs Anti-Twin g^- = g^c - g^r,
    matching the common/relative decomposition used in the PSU
    programme.
  - frame dragging: Kerr-like azimuthal twist Omega(r,z) concentrated
    at the throat, breaking the z -> -z symmetry of the static field.
  - IVM field: the golden-vector carrier field propagated from the
    PSU sources (dipole kernel screened at the PSU scale).

Hourglass profile (PR #1059 convention):
    r(z) = r_e + (r_p - r_e) |z/L|^p ,   -L <= z <= L
with r_e the equatorial throat radius and r_p the polar radius.

All quantities are in units of the PSU radius ell_P = 1 unless
stated otherwise.  Diagnostics reported: divergence, curl, helicity
density, equatorial flux, throat flux pinching, sector decomposition.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_ivm_psu_spinor import golden_axes

PHI = (1.0 + np.sqrt(5.0)) / 2.0


# ------------------------------------------------------------------
# geometry
# ------------------------------------------------------------------
def hourglass_radius(z, r_e=0.35, r_p=1.0, L=1.0, p=2.0):
    """Meridian radius of the hourglass at height z in [-L, L]."""
    z = np.asarray(z, dtype=float)
    return r_e + (r_p - r_e) * np.abs(z / L) ** p


def hourglass_surface(n_phi=64, n_z=33, **kw):
    """Sample the hourglass surface X(z,phi); returns (N,3)."""
    zs = np.linspace(-kw.get("L", 1.0), kw.get("L", 1.0), n_z)
    phis = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    pts = []
    for z in zs:
        r = float(hourglass_radius(z, **{k: v for k, v in kw.items()
                                       if k in ("r_e", "r_p", "p")}))
        for ph in phis:
            pts.append([r * np.cos(ph), r * np.sin(ph), z])
    return np.asarray(pts)


def fibonacci_sphere(n, rng=None):
    """Approximately uniform n points on S^2 (golden-angle spiral)."""
    i = np.arange(n) + 0.5
    z = 1.0 - 2.0 * i / n
    phi = i * np.pi * (3.0 - np.sqrt(5.0))
    r = np.sqrt(np.maximum(0.0, 1.0 - z * z))
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], axis=1)


def psu_lattice(n_per_lobe=256, r_e=0.35, r_p=1.0, L=1.0, p=2.0,
                seed=0):
    """Place n_per_lobe PSUs on each lobe of the hourglass.

    Each PSU sits slightly outside the surface (radius r + margin);
    directions = the 6 golden axes cycled over the lattice (IVM
    carrier).  Returns dict with positions X (N,3), directions D
    (N,3), sector labels (+1 PSU / -1 Anti-Twin alternating by lobe
    parity -> actually PSU on north, Anti-Twin on south, matching
    g^+ / g^- sectors).
    """
    rng = np.random.default_rng(seed)
    axes = golden_axes()                       # (6,3) unit vectors
    dirs = []
    pos = []
    sector = []
    for sgn, zsign in ((+1, +1.0), (-1, -1.0)):
        # sample the lobe: z in (0,L] or [-L,0)
        u = fibonacci_sphere(n_per_lobe, rng)
        # map sphere coords to lobe: use u[:,2] in [0,1] -> |z|
        zabs = 0.05 + 0.95 * np.abs(u[:, 2]) * L
        z = zsign * zabs
        r = hourglass_radius(z, r_e=r_e, r_p=r_p, L=L, p=p)
        # azimuth from u
        phi = np.arctan2(u[:, 1], u[:, 0])
        rad = r * (1.0 + 0.02)                 # small offset outside
        X = np.stack([rad * np.cos(phi),
                      rad * np.sin(phi), z], axis=1)
        pos.append(X)
        # IVM directions: golden axes with random sign flips
        di = axes[np.arange(n_per_lobe) % len(axes)]
        flip = rng.choice([-1.0, 1.0], size=(n_per_lobe, 1))
        dirs.append(di * flip)
        sector.append(np.full(n_per_lobe, sgn))
    X = np.vstack(pos)
    D = np.vstack(dirs)
    D /= np.linalg.norm(D, axis=1, keepdims=True)
    return {"X": X, "D": D, "sector": np.concatenate(sector)}


# ------------------------------------------------------------------
# vector field
# ------------------------------------------------------------------
def dipole_kernel(x, x0, d0, strength=1.0, screen=0.5):
    """Screened dipole field of a PSU at x0 with moment d0.

    V(x) = strength * [ 3 (d0.(x-x0)) (x-x0)/|x-x0|^5
                        - d0/|x-x0|^3 ] * exp(-|x-x0|/screen)
    (Yukawa-screened magnetic-dipole analogue).
    """
    r = x - x0
    rn = np.linalg.norm(r, axis=-1, keepdims=True)
    rn = np.maximum(rn, 1e-12)
    u = r / rn
    dproj = np.sum(d0 * u, axis=-1, keepdims=True)
    dip = 3.0 * dproj * u - d0
    # soft core: r^3 -> (r^2 + eps^2)^{3/2} with eps = PSU radius
    r3 = (rn**2 + 0.04) ** 1.5
    return strength * dip / r3 * np.exp(-rn / screen)


def frame_dragging(x, Omega0=2.0, r0=0.35, width=0.25):
    """Kerr-like azimuthal frame-dragging angular velocity.

    Omega(r,z) = Omega0 * exp(-(r^2+r0^2)/(2 width^2)) * sech^2(z/L)
    peaked at the throat; returns (N,3) azimuthal field
    Omega * e_phi(x,y).
    """
    x = np.atleast_2d(x)
    xy = np.linalg.norm(x[:, :2], axis=1)
    z = x[:, 2]
    Om = (Omega0 * np.exp(-(xy**2 + r0**2) / (2 * width**2))
          / np.cosh(z) ** 2)
    ephi = np.stack([-x[:, 1], x[:, 0], np.zeros(len(x))], axis=1)
    nrm = np.maximum(xy, 1e-12)
    return Om[:, None] * ephi / nrm[:, None]


def psu_field(x, lattice, kernel="dipole", strength=1.0,
              screen=0.5, chunk=4096):
    """Superpose PSU dipole fields at evaluation points x (M,3)."""
    x = np.atleast_2d(x)
    V = np.zeros_like(x)
    X0, D0 = lattice["X"], lattice["D"]
    for i in range(0, len(x), chunk):
        xi = x[i:i + chunk]
        acc = np.zeros_like(xi)
        for x0, d0 in zip(X0, D0):
            acc += dipole_kernel(xi, x0, d0, strength, screen)
        V[i:i + chunk] = acc
    return V


def sector_fields(x, lattice, **kw):
    """Decompose V = V^c + V^r into common/relative (PSU/Anti-Twin)
    sector fields:  V^+ = V^c + V^r,  V^- = V^c - V^r."""
    lat_p = {"X": lattice["X"][lattice["sector"] > 0],
             "D": lattice["D"][lattice["sector"] > 0]}
    lat_m = {"X": lattice["X"][lattice["sector"] < 0],
             "D": lattice["D"][lattice["sector"] < 0]}
    Vp = psu_field(x, lat_p, **kw)
    Vm = psu_field(x, lat_m, **kw)
    Vc = 0.5 * (Vp + Vm)
    Vr = 0.5 * (Vp - Vm)
    return Vp, Vm, Vc, Vr


# ------------------------------------------------------------------
# diagnostics
# ------------------------------------------------------------------
def numeric_divergence(x, Vfun, h=1e-4):
    x = np.atleast_2d(x)
    out = np.zeros(len(x))
    for a in range(3):
        dp = x.copy(); dp[:, a] += h
        dm = x.copy(); dm[:, a] -= h
        out += (Vfun(dp)[:, a] - Vfun(dm)[:, a]) / (2 * h)
    return out


def numeric_curl(x, Vfun, h=1e-4):
    x = np.atleast_2d(x)
    out = np.zeros((len(x), 3))
    for a in range(3):
        for b in range(3):
            if a == b:
                continue
            dp = x.copy(); dp[:, b] += h
            dm = x.copy(); dm[:, b] -= h
            # curl_a = d_b V_c - d_c V_b ; cyclic handled below
    # do it explicitly
    out[:] = 0.0
    for i in range(len(x)):
        xi = x[i]
        J = np.zeros((3, 3))
        for a in range(3):
            dp = xi.copy(); dp[a] += h
            dm = xi.copy(); dm[a] -= h
            J[:, a] = (Vfun(dp[None])[0] - Vfun(dm[None])[0]) / (2 * h)
        out[i] = [J[2, 1] - J[1, 2],
                  J[0, 2] - J[2, 0],
                  J[1, 0] - J[0, 1]]
    return out


def helicity_density(x, V, C):
    """V . curl V pointwise."""
    return np.sum(V * C, axis=1)


def equatorial_flux(V, z=0.0, R=3.0, n=2000, seed=0):
    """Flux of V through the disc z=const, |rho|<=R (Monte Carlo)."""
    rng = np.random.default_rng(seed)
    # sample uniform in disc
    rr = R * np.sqrt(rng.random(n))
    ph = rng.random(n) * 2 * np.pi
    pts = np.stack([rr * np.cos(ph), rr * np.sin(ph),
                    np.full(n, z)], axis=1)
    Vv = V(pts) if callable(V) else V
    return float(np.mean(Vv[:, 2]) * np.pi * R * R)


# ------------------------------------------------------------------
def run_demo():
    print("== PSU hourglass vector field (phenomenological model) ==")
    lat = psu_lattice(n_per_lobe=128, seed=1)
    print(f"PSU lattice: {len(lat['X'])} units "
          f"({(lat['sector']>0).sum()} PSU + {(lat['sector']<0).sum()} "
          f"Anti-Twin)")
    Xs = hourglass_surface(n_phi=32, n_z=17)
    # field on surface (subsample for speed)
    idx = np.linspace(0, len(Xs) - 1, 400).astype(int)
    Xq = Xs[idx]

    def Vtot(x):
        x = np.atleast_2d(x)
        Vs = psu_field(x, lat, strength=0.02, screen=0.8,
                       chunk=256)
        return Vs + frame_dragging(x, Omega0=1.5, r0=0.35,
                                   width=0.3)

    V = Vtot(Xq)
    print(f"|V| on surface: mean={np.linalg.norm(V,axis=1).mean():.4f} "
          f"max={np.linalg.norm(V,axis=1).max():.4f}")
    # throat vs pole field magnitude
    z = Xq[:, 2]
    throat = np.abs(z) < 0.15
    pole = np.abs(z) > 0.8
    print(f"  throat |V| mean={np.linalg.norm(V[throat],axis=1).mean():.4f}"
          f"  pole |V| mean={np.linalg.norm(V[pole],axis=1).mean():.4f}")
    # flux through equator
    flux = equatorial_flux(Vtot, z=0.0, R=2.5, n=4000)
    print(f"equatorial flux (z=0, R=2.5): {flux:+.4f}")
    # sector decomposition at a few points
    Vp, Vm, Vc, Vr = sector_fields(Xq[:50], lat, strength=0.02,
                                   screen=0.8, chunk=256)
    print(f"sector split: |Vc|={np.linalg.norm(Vc,axis=1).mean():.4f} "
          f"|Vr|={np.linalg.norm(Vr,axis=1).mean():.4f}")
    # divergence/curl on small batch
    div = numeric_divergence(Xq[:20], Vtot, h=1e-3)
    print(f"div V sample: mean={div.mean():+.3e} "
          f"max|div|={np.abs(div).max():.3e}")


if __name__ == "__main__":
    run_demo()
