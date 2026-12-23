import math
import pytest
from src.q6_sheaf_vision import Q6BinocularSheaf,q6_edges,q6_squares,sheaf_neural_layer

def test_q6_counts_and_partition():
    assert len(q6_edges())==192
    assert len(q6_squares())==240
    assert 64==1+7+7+49

def test_flat_connection_and_constant_global_sections():
    s=Q6BinocularSheaf.flat()
    assert s.curvature_energy()==pytest.approx(0.0,abs=1e-12)
    x=[(2.0,-3.0)]*64
    assert s.energy(x)==pytest.approx(0.0,abs=1e-12)
    assert all(abs(a)<1e-12 for v in s.laplacian(x) for a in v)

def test_dirichlet_energy_equals_inner_product_with_laplacian():
    s=Q6BinocularSheaf.coordinate_rotations([.1,-.2,.3,.0,.15,-.1])
    x=[(math.sin(i),math.cos(2*i)) for i in range(64)]
    lhs=s.energy(x)
    rhs=sum(a*b for v,w in zip(x,s.laplacian(x)) for a,b in zip(v,w))
    assert lhs==pytest.approx(rhs,rel=1e-11,abs=1e-10)

def test_coordinate_constant_rotations_have_zero_square_holonomy():
    s=Q6BinocularSheaf.coordinate_rotations([.1,-.2,.3,.4,-.5,.6])
    assert s.curvature_energy()==pytest.approx(0.0,abs=1e-11)

def test_sheaf_layer_shape_and_relu():
    s=Q6BinocularSheaf.flat()
    x=[(float(i%3-1),float((i+1)%4-2)) for i in range(64)]
    y=sheaf_neural_layer(x,s)
    assert len(y)==64
    assert all(a>=0 and b>=0 for a,b in y)

def test_invalid_connection_rejected():
    with pytest.raises(ValueError): Q6BinocularSheaf({})
    bad={(u,v):((2.0,0.0),(0.0,1.0)) for u,v,_ in q6_edges()}
    with pytest.raises(ValueError): Q6BinocularSheaf(bad)
