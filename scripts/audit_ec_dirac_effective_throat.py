#!/usr/bin/env python3
"""Minimal Einstein-Cartan-Dirac effective action: tetrad stress audit.

Conventions:
  signature eta_ab=(-,+,+,+)
  kappa_EH = 8*pi*G
  S_eff = int e [ R(LC)/(2*kappa_EH) + L_D(LC)
                  - (3*kappa_EH/16) A_a A^a ]
  A^a = bar(psi) gamma^a gamma^5 psi

The axial bilinear A^a is an internal Lorentz vector. In the
four-fermion contact term its internal contraction A_a A^a is
independent of the tetrad; the tetrad variation acts through e only.
Consequently T^int_(mu nu)=g_(mu nu) L_int and T^int_kk=0
for every null k. This is not a statement about the full Dirac
kinetic stress tensor or about quantum expectation values.
"""
from __future__ import annotations
import argparse
import json
import sympy as sp

kappa, A0, A1, A2, A3 = sp.symbols(
    "kappa A0 A1 A2 A3", real=True
)
rho_spin = sp.symbols("rho_spin", real=True)
r0, r2 = sp.symbols("r0 r2", positive=True, real=True)
eta = sp.diag(-1, 1, 1, 1)
A = sp.Matrix([A0, A1, A2, A3])
A2_scalar = sp.simplify((A.T * eta * A)[0])
lam = sp.Rational(3, 16) * kappa
L_int = sp.simplify(-lam * A2_scalar)

# Orthonormal frame stress from tetrad variation of e*L_int.
T_int = sp.simplify(L_int * eta)
k_radial = sp.Matrix([1, 1, 0, 0])
Tkk = sp.simplify((k_radial.T * T_int * k_radial)[0])

# A local radial spin texture is a benchmark only, not a Dirac solution.
A_radial = {A0: 0, A1: rho_spin, A2: 0, A3: 0}
L_radial = sp.simplify(L_int.subs(A_radial))
T_radial = sp.simplify(T_int.subs(A_radial))
Tkk_radial = sp.simplify(Tkk.subs(A_radial))

# Previous exact geometric throat requirement, with Einstein equation G=kappa*T.
Tkk_required = sp.simplify(-2*r2/(kappa*r0))
Tkk_spin_required = sp.simplify(Tkk_required - sp.Symbol("Tkk_Dirac_kinetic"))

# Nonlinear Dirac equation from variation with respect to bar(psi):
# i gamma^mu D_mu psi - m psi - 2 lambda A_a gamma^a gamma^5 psi = 0.
nonlinear_coupling = sp.simplify(2*lam)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--kappa", type=float, default=1.0,
                        help="Einstein coupling 8*pi*G in chosen units")
    parser.add_argument("--r0", type=float, default=1.0)
    parser.add_argument("--r2", type=float, default=1.0)
    parser.add_argument("--radial-axial-density", type=float, default=1.0,
                        help="benchmark A^(hat 1) at throat; not fitted")
    parser.add_argument("--output")
    args = parser.parse_args()

    subs = {kappa: args.kappa, r0: args.r0, r2: args.r2,
            rho_spin: args.radial_axial_density}
    result = {
      "status": "EXACT_EFFECTIVE_ACTION_VARIATION; FULL_DIRAC_GRAVITY_SYSTEM_OPEN",
      "conventions": {
        "signature": "(-,+,+,+)",
        "einstein_coupling": "kappa=8*pi*G",
        "effective_action": "S=int e [R(LC)/(2*kappa)+L_D(LC)-(3*kappa/16) A_a A^a]",
        "axial_current": "A^a=bar(psi) gamma^a gamma^5 psi",
        "scope": "minimal Einstein-Cartan-Dirac after algebraically eliminating torsion"
      },
      "exact_symbolic": {
        "A_squared": str(A2_scalar),
        "four_fermion_Lagrangian": str(L_int),
        "interaction_stress_orthonormal": [[str(T_int[i,j]) for j in range(4)] for i in range(4)],
        "radial_null_vector": ["1","1","0","0"],
        "interaction_radial_null_contraction": str(Tkk),
        "nonlinear_Dirac_coupling_2lambda": str(nonlinear_coupling),
        "throat_required_total_Tkk": str(Tkk_required),
        "required_spin_sector_after_kinetic": str(Tkk_spin_required)
      },
      "benchmark_radial_axial_texture": {
        "A_hat": ["0", str(rho_spin), "0", "0"],
        "A_squared": str(A2_scalar.subs(A_radial)),
        "L_int": str(L_radial),
        "T_hat": [[str(T_radial[i,j]) for j in range(4)] for i in range(4)],
        "radial_null_interaction": str(Tkk_radial),
        "interpretation": "local radial axial-current texture only; not a solution of the nonlinear Dirac equation"
      },
      "numeric_benchmark": {
        "kappa": args.kappa, "r0": args.r0, "r2": args.r2,
        "radial_axial_density": args.radial_axial_density,
        "L_int": float(L_radial.subs(subs)),
        "Tkk_interaction": float(Tkk_radial.subs(subs)),
        "required_total_Tkk": float(Tkk_required.subs(subs)),
        "required_noninteraction_Tkk": float(Tkk_required.subs(subs))
      },
      "conclusion": {
        "exact": "The minimal axial-axial contact term contributes T^int_munu=g_munu*L_int; therefore its contraction with every null vector is exactly zero.",
        "not_established": "The full Dirac kinetic stress may not be replaced by this contact term. No global spinor, state, boundary condition, or self-consistent metric solution has been obtained.",
        "throat_gate": "For a genuine flare-out r2>0 the total radial source must be negative. The minimal EC contact term alone neither supplies nor cancels this negative null requirement; the kinetic/spinor sector must be solved explicitly."
      }
    }
    payload = json.dumps(result, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(payload + "\n")
    print(payload)

if __name__ == "__main__":
    main()
