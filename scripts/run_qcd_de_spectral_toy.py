"""Print exact finite-cycle spectral checks (not a cosmological fit)."""
from models.qcd_de_spectral_toy import (
    analytic_delta_gamma,
    delta_one_loop_proxy,
    finite_difference_rate,
    hubble_from_scale_factor,
)


def main():
    n, a0, a1, dt = 10, 1.0, 1.03, 0.2
    dg = delta_one_loop_proxy(n, a0, a1)
    expected = analytic_delta_gamma(n, a0, a1)
    h = hubble_from_scale_factor(a0, a1, dt)
    rate = finite_difference_rate(n, a0, a1, dt)
    print(f"n={n}, DeltaGamma={dg:.12g}, analytic={expected:.12g}")
    print(f"H_log={h:.12g}, DeltaGamma/dt={rate:.12g}")
    print(f"rate/(-H_log)={rate / (-h):.12g} (expected n-1={n-1})")
    print("Interpretation: dimensionless toy-action rate; NOT rho_DE.")


if __name__ == "__main__":
    main()
