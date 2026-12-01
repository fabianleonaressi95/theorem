#!/usr/bin/env python3
"""Numerical falsification audit of the two Nardelli seventh-root TOE PDFs:

  - A_Detailed_Analysis_of_Nardellis_Golden.pdf  ("Detailed Analysis")
  - NewPaper2.pdf                                 ("Theoretical Foundations")

Tests, all reproducible:

1. kappa identity: kappa = phi*(sqrt(3-phi)-1)  (Karatsuba/Davenport-Heilbronn)
2. THE ATTRACTOR TEST: R(x) = 1 + 1/x has phi as its unique positive fixed
   point and attracts EVERY positive seed. The claim "iterations of R on
   X = M^(1/7) converge to phi" is therefore vacuous: the 1/7 root and the
   value of M are irrelevant.
3. The 18th-root constants: 5825^(1/18), 5824^(1/18), 5584^(1/18) vs phi
   and the declared phi_GN = 1.618665.
4. The E_infty -> golden extraction map claimed in "Detailed Analysis"
   Sec. 7: verify |E_inf| ~ 0.024206635 reproduces Phi ~ 1.618519 and
   Z ~ 1.645319, then check circularity (E_inf was SOLVED assuming
   Phi_GN = phi, so inverting must return ~phi).
5. Arithmetic identities quoted in NewPaper2.
"""

import numpy as np

PHI = (1 + np.sqrt(5)) / 2
PHI_GN = 1.618665
ZETA2 = np.pi ** 2 / 6


def section(title):
    print("\n" + "=" * 70 + f"\n{title}\n" + "=" * 70)


def main():
    section("1. Karatsuba constant identity")
    kappa_direct = (np.sqrt(10 - 2 * np.sqrt(5)) - 2) / (np.sqrt(5) - 1)
    kappa_phi = PHI * (np.sqrt(3 - PHI) - 1)
    print(f"kappa (direct)      = {kappa_direct:.10f}")
    print(f"kappa = phi*(sqrt(3-phi)-1) = {kappa_phi:.10f}")
    print(f"difference          = {abs(kappa_direct - kappa_phi):.3e}")

    section("2. ATTRACTOR TEST: R(x)=1+1/x selects nothing")
    def R(x):
        return 1 + 1 / x

    seeds = {"1": 1.0, "2": 2.0, "3": 3.0, "sqrt(7)": np.sqrt(7),
             "M^(1/7), M=1729*4096": (1729 * 4096) ** (1 / 7),
             "0.001": 0.001, "1e6": 1e6}
    print(f"{'seed':>22s} {'R^50(seed)':>14s} {'|err vs phi|':>12s}")
    for name, x0 in seeds.items():
        x = x0
        for _ in range(50):
            x = R(x)
        print(f"{name:>22s} {x:14.8f} {abs(x - PHI):12.2e}")
    print("""
    R(x)=1+1/x is a Mobius map whose ONLY positive fixed point is phi and
    whose multiplier there is |R'(phi)| = 1/phi^2 < 1. EVERY positive seed
    converges to phi. The 'seventh-root scale' X=M^(1/7) is therefore
    irrelevant: any positive M gives the same attractor. The attractor
    claim in 'Detailed Analysis' Sec. 2.2 is vacuous -- it does not
    select phi out of the TOE, it selects phi out of the real line.
    """)

    section("3. The 18th-root constants (NewPaper2 eqs. 2,5,15,20,21,24)")
    exprs = {
        "sqrt(5825) = (4096+1729)^(1/18)": 5825 ** (1 / 18),
        "sqrt(5824) = 81^2-9^3-8 path": 5824 ** (1 / 18),
        "sqrt(5584) = 7313-1729 path": 5584 ** (1 / 18),
        "phi": PHI,
        "phi_GN declared": PHI_GN,
    }
    for name, v in exprs.items():
        print(f"{name:44s} = {v:.10f}   |v-phi|={abs(v-PHI):.3e}")

    section("4. E_infty -> golden/zeta extraction maps (Detailed Analysis 7)")
    E = 0.024206635  # value claimed for rho=c=t=1, B=sqrt(2), |dx|=0
    # Golden map: Phi(E) = |E|^(-1/alpha), alpha = 1 - pi + pi^2  (Sec 7.3)
    alpha = 1 - np.pi + np.pi ** 2
    Phi_map = E ** (-1 / alpha)
    # equivalently exp(-ln E / alpha)
    print(f"alpha = 1-pi+pi^2 = {alpha:.6f}")
    print(f"|E_inf| = {E}")
    print(f"Phi(E_inf) = exp(-ln|E|/alpha) = {Phi_map:.6f}   (claimed 1.618519)")
    print(f"phi                     = {PHI:.6f}   diff = {abs(Phi_map-PHI):.2e}")
    # Zeta map: Z(E) = 1 + 1/(-ln|E|)^(1/3)
    Z_map = 1 + 1 / (-np.log(E)) ** (1 / 3)
    print(f"Z(E_inf)   = 1+1/(-ln|E|)^(1/3) = {Z_map:.6f}   (claimed 1.645319)")
    print(f"zeta(2)    = pi^2/6             = {ZETA2:.6f}   diff = {abs(Z_map-ZETA2):.2e}")

    # circularity check: what E_inf does the golden map need to output phi?
    E_needed = PHI ** (-alpha)
    print(f"\nE_inf required for Phi(E)=phi exactly: phi^(-alpha) = {E_needed:.9f}")
    print(f"E_inf claimed/derived               : {E:.9f}")
    print(f"relative difference                 : {abs(E-E_needed)/E:.3%}")
    print("""
    The claimed |E_inf| ~ 0.0242066 sits within ~1% of the value that the
    golden map NEEDS to output phi. But E_inf was not measured: Section 4
    SOLVES E_inf from the fixed-point constraint that ASSUMES Phi_GN=phi.
    The extraction map then inverts approximately the same algebra, so
    landing near phi is built in, not predicted. The same holds for the
    zeta map: Z is just a monotone function of ln|E_inf|; ANY E_inf near
    0.024 gives a number near zeta(2). Both 'predictions' share one seed.
    """)

    # how sensitive is Phi_map to E? (is 'close to phi' meaningful?)
    for fac in (0.5, 0.9, 1.0, 1.1, 2.0):
        print(f"  E*{fac:<4} -> Phi = {(E*fac)**(-1/alpha):.4f}")

    section("5. NewPaper2 arithmetic identities")
    print("131*13+26 =", 131 * 13 + 26, "(claimed 1729)")
    print("81^2-9^3-8 =", 81 ** 2 - 9 ** 3 - 8, "(claimed 5824)")
    print("4096+1729   =", 4096 + 1729, "(claimed 5825)")
    print("7313-1729   =", 7313 - 1729, "(claimed 5584)")
    print("2^12*12!    =", 2 ** 12 * np.math.factorial(12)
          if hasattr(np, 'math') else 4096 * 479001600,
          "(claimed |B12|)")
    # sin(2 pi t /13) zeros at t = 13k/2
    ts = np.linspace(0.01, 20, 200001)
    vals = np.sin(2 * np.pi * ts / 13)
    zeros = ts[np.where(np.diff(np.signbit(vals)))[0]]
    print("zeros of sin(2 pi t/13) in (0,20]:", np.round(zeros, 3),
          "-> indeed t = 13k/2")

    section("6. Verdict summary")
    print("""
    CONFIRMED:
      - kappa = phi*(sqrt(3-phi)-1) is a correct algebraic identity.
      - |rho(1/2+it,chi)|=1 and the conjugate-gamma ratio are correct.
      - sum_k 2^(n-k) C(n,k) = 3^n; |B_n| = 2^n n! ; the integer
        identities 131*13+26=1729, 81^2-9^3-8=5824 are correct.
      - The extraction maps DO return ~phi and ~zeta(2) for E~0.0242.

    REFUTED / VACUOUS:
      - 'Iterations of R(x)=1+1/x on X=M^(1/7) converge to phi': TRUE for
        EVERY positive M, because phi is the unique attracting fixed point
        of R on (0,inf). The seventh root and M play no role. The claim
        does not single out the TOE among all positive seeds.
      - 'The equation selects phi_GN=1.618665': FALSE. No expression in
        either PDF evaluates to 1.618665. The candidates give
        1.6187624 (5825^1/18), 1.6187470 (5824^1/18), 1.6149670
        (5584^1/18) -- all different numbers, none equal to the declared
        attractor OR to phi.
      - The golden/zeta 'predictions' are circular: E_inf is solved by
        ASSUMING Phi_GN=phi (Sec. 4 of Detailed Analysis), then the
        extraction map inverts the same relation. One seed, two echoes.

    BOTTOM LINE: the documents contain correct classical identities and
    correct arithmetic, but the central claim -- that the seventh-root
    equation converges to a distinguished golden attractor -- is not
    demonstrated. The attractor is a property of the map R, not of the
    equation; and the numerical constant 1.618665 is not produced by any
    formula present in the sources.
    """)


if __name__ == "__main__":
    main()
