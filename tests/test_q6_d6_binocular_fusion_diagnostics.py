from scripts.audit_q6_d6_binocular_fusion_diagnostics import auc_positive, BANDS

def test_regime_bands_are_disjoint_and_ordered():
    a,b,c=BANDS.values()
    assert a[1]<b[0]<b[1]<c[0]

def test_auc_ties_and_perfect_separation():
    assert auc_positive([1,1,1,1],[True,True,False,False])==0.5
    assert auc_positive([0,1,2,3],[False,False,True,True])==1.0
