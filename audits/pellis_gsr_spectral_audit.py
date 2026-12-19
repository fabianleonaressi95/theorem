"""Independent, reproducible geometry/spectrum audit for the Pellis GSR proposal."""
from __future__ import annotations
import json
import math
from decimal import Decimal, getcontext

getcontext().prec = 50
D = Decimal
PHI = (D(1) + D(5).sqrt()) / D(2)
PI = D("3.1415926535897932384626433832795028841971693993751")


def dec(x: Decimal) -> str:
    return format(x, ".30g")


def _sin_decimal(x: Decimal) -> Decimal:
    two_pi = D(2) * PI
    x = x % two_pi
    if x > PI:
        x -= two_pi
    term = x
    total = x
    n = 1
    threshold = D(1).scaleb(-46)
    while abs(term) > threshold:
        term *= -(x*x) / (D(2*n) * D(2*n+1))
        total += term
        n += 1
    return +total


def ball_l0_dirichlet_fourier(p: Decimal, radius: Decimal) -> Decimal:
    """Unnormalised 3-D radial Fourier transform of the normalized l=0 ball mode."""
    k = PI / radius
    C = D(1) / (D(2) * PI * radius).sqrt()
    if p == 0:
        return D(4) * C * radius**2
    if p == k:
        return D(2) * C * radius**2
    integral = D("0.5") * (
        _sin_decimal((k - p) * radius) / (k - p)
        - _sin_decimal((k + p) * radius) / (k + p)
    )
    return D(4) * PI * C * integral / p


def audit(levels: int = 10) -> dict:
    if levels < 1:
        raise ValueError("levels must be positive")
    shrinking = [PHI ** (-n) for n in range(levels + 1)]
    growing = [PHI ** n for n in range(levels)]
    rows = []
    for n in range(levels):
        r, rin = shrinking[n], shrinking[n + 1]
        delta = r - rin
        rows.append({
            "n": n,
            "shrinking_radius_over_R0": dec(r),
            "next_inner_radius_over_R0": dec(rin),
            "shell_thickness_over_R0": dec(delta),
            "sphere_area_over_R0_squared": dec(D(4) * PI * r**2),
            "ball_volume_over_R0_cubed": dec(D(4) * PI * r**3 / D(3)),
            "shell_volume_over_R0_cubed": dec(D(4) * PI * (r**3-rin**3) / D(3)),
            "surface_l1_eigenvalue_times_R0_squared": dec(D(2) / r**2),
            "surface_l1_degeneracy": 3,
            "ball_dirichlet_l0_first_k_times_R0": dec(PI / r),
            "shell_dirichlet_l0_q1_first_k_times_R0": dec(PI / delta),
            "source_table_radius_over_R0": dec(growing[n]),
            "source_table_frequency_over_f0": dec(PHI ** (-n)),
        })
    interface_unique = sum((x**2 for x in shrinking), D(0))
    interface_double = shrinking[0]**2 + shrinking[-1]**2 + D(2)*sum(
        (x**2 for x in shrinking[1:-1]), D(0))
    R = D(1)
    C = D(1) / (D(2)*PI*R).sqrt()
    source_phi = PHI
    pellis_value = D(360) * source_phi**-2 - D(2) * source_phi**-3 + (D(3) * source_phi)**-5
    coefficient_sum = D(360) - D(2) + D(3)**-5
    source_phi_values = [D(x) for x in (
        "137.036", "51.431", "19.284", "7.231", "2.709",
        "1.014", "0.380", "0.142", "0.053", "0.020"
    )]
    printed_radius_values = [D(x) for x in (
        "1.0000", "1.6180", "2.6180", "4.2361", "6.8541",
        "11.0902", "17.9443", "28.0345", "43.9789", "68.0134"
    )]
    radius_deviations = [
        {"row_n": n + 1, "printed": dec(printed_radius_values[n]),
         "phi_power": dec(PHI**n),
         "difference": dec(printed_radius_values[n] - PHI**n)}
        for n in range(len(printed_radius_values))
    ]
    return {
        "status": "independent_benchmark_not_source_reconstruction",
        "source_pdf_verification": {
            "file": "5473588.pdf",
            "pages": 52,
            "verified_pdf_pages": [12, 15, 19, 21, 27, 28, 29, 30, 31, 32],
            "source_table_Pn_sum_rounded": dec(sum(source_phi_values, D(0))),
            "source_table_claimed_target": "137.036",
            "source_table_radius_vs_phi_power": radius_deviations,
            "source_table_radius_rows_outside_5e-4_rounding_tolerance": [
                x["row_n"] for x in radius_deviations
                if abs(D(x["difference"])) > D("0.0005")
            ],
            "eq132_energy_level_dependence": "independent_of_n_for_fixed_m",
            "eq132_energy_per_mode": "2*rho*v^2*m^2*pi^3",
            "infinite_level_sum": "diverges_for_each_fixed_m",
            "operator": {
                "definition": "Rhat_phi=sum_{n>=1} phi^(-n)|n><n|",
                "normalized_expectation_upper_bound": dec(source_phi**-1),
                "claimed_target": "alpha^(-1) approximately 137.036",
                "conclusion": "EXACT_CONTRADICTION_BY_OPERATOR_NORM"
            },
            "coefficient_encoding": {
                "pellis_coefficients": {"a2": 360, "a3": -2, "a5": "1/243"},
                "normalization_N": dec(coefficient_sum),
                "P_phi": dec(pellis_value),
                "normalized_value": dec(pellis_value / coefficient_sum),
                "negative_block_sum_impossible": True
            },
            "classifications": {
                "source_table_sum": "EXACT_ARITHMETIC",
                "energy_convergence": "EXACT_CONTRADICTION_WITHIN_PRINTED_EQUATIONS",
                "operator_expectation": "EXACT_CONTRADICTION_BY_OPERATOR_NORM",
                "coefficient_weight_map": "EXACT_CONTRADICTION_BY_POSITIVITY",
                "source_fourier_eq25": "SOURCE_FORMULA_TRANSCRIBED_INTERPRETATION_OPEN",
                "source_zeta_eqs26_27": "EXACT_GEOMETRIC_SERIES_CONDITIONAL_ON_s_gt_-1",
                "alpha_physical_derivation": "OPEN"
            }
        },
        "candidate_reformulation": {
            "status": "MATHEMATICALLY_ADMISSIBLE_NOT_A_PHYSICAL_DERIVATION",
            "source_operator_expectation_range": "(0, phi^(-1)]",
            "inverse_operator": "K_phi=diag(phi^n), positive_unbounded",
            "inverse_operator_quadratic_form_domain": "sum_n phi^n*|c_n|^2 < infinity",
            "finite_energy_modal_condition": "sum_{n,m} m^2*|a_{n,m}|^2 < infinity",
            "state_selection": "OPEN; no alpha-dependent fitting permitted",
            "coefficient_sign_constraint": "block sums of squared moduli must be nonnegative",
            "physical_alpha_derivation": "OPEN"
        },
        "source": {
            "title": "Fine-Structure Constant via the Golden Spheres Resonance",
            "author": "Stergios Pellis",
            "doi": "10.2139/ssrn.5473588",
            "ssrn": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5473588",
            "author_full_text": "https://www.researchgate.net/publication/396140582_Fine-Structure_Constant_via_the_Golden_Spheres_Resonance",
            "access_note": "Author-supplied 52-page PDF directly inspected; equation and page locators are recorded in the audit addendum."
        },
        "phi": dec(PHI),
        "levels": levels,
        "conventions": {
            "shrinking_nested_radii": "R_n=R_0*phi^(-n)",
            "source_table_radii": "R_n=R_0*phi^(+n)",
            "source_table_frequencies": "f_n=f_0*phi^(-n)",
            "ten_shells_require": "eleven radii R_0,...,R_10",
            "positive_laplacian": "-Delta",
            "ordinary_frequency": "f=c*k/(2*pi)"
        },
        "rows": rows,
        "interface_area": {
            "unique_interfaces_sum_of_R_squared_over_R0_squared": dec(interface_unique),
            "sum_of_shell_boundary_areas_factor_over_4pi_R0_squared": dec(interface_double),
            "internal_interfaces_are_double_counted": True
        },
        "spectral_scaling": {
            "surface": "lambda_l,n=l*(l+1)*phi^(2n)/R0^2; degeneracy 2l+1",
            "ball_dirichlet": "k_lq,n=zeta_lq*phi^n/R0, j_l(zeta_lq)=0",
            "ball_neumann": "k_lq,n=eta_lq*phi^n/R0, j_l'(eta_lq)=0",
            "shell_dirichlet_general": "j_l(ka)y_l(kb)-y_l(ka)j_l(kb)=0",
            "shell_dirichlet_l0": "k_q,n=q*pi*phi^(n+2)/R0 for [R_(n+1),R_n]"
        },
        "fourier_benchmark": {
            "mode": "psi(r)=C*sin(pi*r/R)/r on 0<r<R; C=(2*pi*R)^(-1/2)",
            "transform": "F(p)=4*pi*integral_0^R psi(r)*j0(p*r)*r^2 dr",
            "closed_form": "F(p)=2*pi*C/p*[sin((pi/R-p)R)/(pi/R-p)-sin((pi/R+p)R)/(pi/R+p)]",
            "p_zero_limit": dec(ball_l0_dirichlet_fourier(D(0), R)),
            "p_first_root_limit": dec(ball_l0_dirichlet_fourier(PI/R, R)),
            "parseval": "integral |psi|^2 d^3x=(2*pi)^(-3)*integral |F|^2 d^3p",
            "scope": "Independent benchmark, not a Pellis formula."
        },
        "classification": {
            "radius_scaling_in_source": "SOURCE_CONFLICT",
            "ten_shell_geometry": "EXACT_CONSTRUCTION",
            "three_spectral_problems": "CONDITIONAL_STANDARD_BVP",
            "ball_fourier_normalization": "EXACT_CONSTRUCTION",
            "source_fourier_convention": "OPEN",
            "physical_derivation_of_alpha": "OPEN"
        }
    }


def reproducibility_manifest(report: dict) -> dict:
    """Compact committed manifest generated from the full independent audit."""
    pdf = report["source_pdf_verification"]
    return {
        "schema_version": 2,
        "status": report["status"],
        "source_doi": report["source"]["doi"],
        "levels": report["levels"],
        "phi_decimal": report["phi"],
        "source_table_Pn_sum_rounded": pdf["source_table_Pn_sum_rounded"],
        "source_table_claimed_target": pdf["source_table_claimed_target"],
        "radius_rows_outside_rounding_tolerance": pdf["source_table_radius_rows_outside_5e-4_rounding_tolerance"],
        "energy_level_dependence": pdf["eq132_energy_level_dependence"],
        "energy_infinite_sum": pdf["infinite_level_sum"],
        "bounded_operator_expectation_upper_bound": pdf["operator"]["normalized_expectation_upper_bound"],
        "negative_probability_block": pdf["coefficient_encoding"]["negative_block_sum_impossible"],
        "physical_alpha_derivation": pdf["classifications"]["alpha_physical_derivation"],
        "fourier_benchmark_p_zero": report["fourier_benchmark"]["p_zero_limit"],
        "fourier_benchmark_p_first_root": report["fourier_benchmark"]["p_first_root_limit"],
        "classification": report["classification"],
    }


if __name__ == "__main__":
    print(json.dumps(reproducibility_manifest(audit()), indent=2))
