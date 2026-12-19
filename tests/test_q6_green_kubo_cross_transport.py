import numpy as np
import pytest
from scripts.q6_green_kubo_cross_transport import green_kubo, onsager_casimir_residual

def test_constant_current_centering_gives_zero():
    r=green_kubo(np.arange(20.),np.ones((20,2)))
    assert np.allclose(r["onsager_matrix"],0)

def test_nonuniform_grid_rejected():
    with pytest.raises(ValueError):
        green_kubo(np.array([0.,1.,2.,4.]),np.zeros((4,2)))

def test_onsager_casimir_identity():
    L=np.array([[2.,.3],[-.3,1.]])
    eps=np.array([1.,-1.])
    Lminus=eps[:,None]*eps[None,:]*L.T
    assert onsager_casimir_residual(L,Lminus,eps)<1e-12
