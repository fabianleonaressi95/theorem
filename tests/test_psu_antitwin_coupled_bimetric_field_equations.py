import math
import pytest
from scripts.audits.psu_antitwin_coupled_bimetric_field_equations import (
    einstein_diagonal, hr_potential_diagonal, coupled_residuals
)


def test_schwarzschild_vacuum_einstein_tensor():
    r,M=10.0,1.0
    F=1-2*M/r
    N=math.sqrt(F); L=1/N
    Np=M/(r*r*N)
    Lp=-Np/(N*N)
    Npp=-2*M/(r**3*N)-M*M/(r**4*N**3)
    G=einstein_diagonal(N,L,r,Np,Lp,1.0,Npp,0.0)
    assert max(abs(x) for x in G.values()) < 1e-12


def test_ellis_throat_has_expected_einstein_components():
    b=2.0
    G=einstein_diagonal(1,1,b,0,0,0,0,1/b)
    assert G["t"] == pytest.approx(1/b**2)
    assert G["l"] == pytest.approx(-1/b**2)
    assert G["omega"] == pytest.approx(1/b**2)


def test_proportional_square_root_gives_isotropic_potential():
    c=1.3
    V=hr_potential_diagonal((c,c,c,c),(0.2,-0.4,0.3,0.1,0.05))
    assert V["t"] == pytest.approx(V["l"])
    assert V["l"] == pytest.approx(V["omega"])


def test_potential_radial_temporal_difference_matches_factorization():
    xt,xl,xo=1.4,0.9,1.2
    beta=(0.13,-0.7,0.21,0.08,0.04)
    V=hr_potential_diagonal((xt,xl,xo,xo),beta)
    P=-beta[1]+2*beta[2]*xo-beta[3]*xo**2
    assert V["l"]-V["t"] == pytest.approx((xt-xl)*P)


def test_coupled_residuals_keep_both_metric_sectors():
    g={"N":1.1,"R":2.0,"Np":0.03,"Npp":0.01,"Rp":0.2,"Rpp":0.04}
    f={"N":1.2,"L":1.05,"R":2.3,"Np":0.02,"Lp":0.01,
       "Rp":0.15,"Npp":0.005,"Rpp":0.03}
    out=coupled_residuals(g,f,(0.1,-0.2,0.3,-0.1,0.05),0.7,0.4)
    assert set(out["residual_g"]) == {"t","l","omega"}
    assert set(out["residual_f"]) == {"t","l","omega"}
    assert all(math.isfinite(x) for x in out["residual_g"].values())
    assert all(math.isfinite(x) for x in out["residual_f"].values())


def test_positive_principal_branch_is_enforced():
    g={"N":1.0,"R":1.0,"Np":0.0,"Npp":0.0,"Rp":0.0,"Rpp":0.0}
    f={"N":1.0,"L":-1.0,"R":1.0,"Np":0.0,"Lp":0.0,
       "Rp":0.0,"Npp":0.0,"Rpp":0.0}
    with pytest.raises(ValueError):
        coupled_residuals(g,f,(0,0,0,0,0),1,1)

# Regression trigger: the temporal square-root eigenvalue is read from the f-metric lapse.
