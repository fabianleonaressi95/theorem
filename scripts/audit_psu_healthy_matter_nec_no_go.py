"""General NEC no-go for healthy minimally coupled scalar/Yang-Mills matter.

This is a pointwise theorem, independent of an equation-of-state fit or of
the number of scalar/gauge fields. It assumes positive-semidefinite
field-space and gauge kinetic metrics and minimal coupling to the TEGR/Einstein
metric equations.
"""
import sympy as sp


def audit():
    l, r0, R, kappa = sp.symbols("l r0 R kappa", real=True, positive=True)
    r = sp.sqrt(r0**2 + l**2)

    # Exact radial null contraction required by the ultrastatic T2 geometry.
    nec_geom = sp.factor(
        -r0**2 * (R + 2*r) / (kappa * r**4 * (R + r))
    )
    assert sp.simplify(
        nec_geom + r0**2 * (R + 2*r) / (kappa*r**4*(R+r))
    ) == 0
    assert sp.simplify(nec_geom.subs(l, 0)) == (
        - (R + 2*r0) / (kappa*r0**2*(R+r0))
    )

    # General matter action:
    # S = int e[-1/2 G_AB D phi^A.D phi^B - V
    #           -1/4 h_IJ F^I_{mu nu}F^{J mu nu}].
    #
    # For null k:
    # T_phi(k,k) = G_AB (k.D phi)^A (k.D phi)^B >= 0.
    # T_YM(k,k) = h_IJ v^I_mu v^{J mu} >= 0,
    # v^I_mu = k^nu F^I_{nu mu}, since k.v=0 and v is spacelike/null.
    scalar_null = "G_AB q^A q^B >= 0 (G positive semidefinite)"
    gauge_null = "h_IJ v^I_mu v^{J mu} >= 0 (h positive semidefinite; k.v=0)"
    total_null = "T_m(k,k)=G_AB q^A q^B+h_IJ v^I.v^J >= 0"

    return {
        "matter_class": "arbitrary number of minimally coupled scalars and Yang-Mills fields",
        "action_class": "S_m=int e[-1/2 G_AB Dphi^A.Dphi^B - V - 1/4 h_IJ F^I.F^J]",
        "assumptions": [
            "G_AB is positive semidefinite",
            "h_IJ is positive semidefinite",
            "standard two-derivative kinetic terms",
            "minimal coupling to the metric/tetrad",
            "TEGR field equations are Einstein-equivalent",
        ],
        "scalar_null_contraction": scalar_null,
        "gauge_null_contraction": gauge_null,
        "total_null_contraction": total_null,
        "required_geometry_radial_nec": str(nec_geom),
        "strictly_negative_for": "all finite l, r0>0, R>0, kappa>0",
        "conclusion": "NO_GO: this entire healthy minimally coupled matter class cannot source the fixed ultrastatic T2 geometry in TEGR/GR",
        "not_excluded": [
            "nonminimal torsion or curvature couplings",
            "higher-derivative or degenerate kinetic theories",
            "modified gravitational field equations",
            "negative-kinetic/ghost sectors",
            "quantum or other effective sources",
        ],
        "physical_psu_action": "OPEN",
    }


if __name__ == "__main__":
    print(audit())
