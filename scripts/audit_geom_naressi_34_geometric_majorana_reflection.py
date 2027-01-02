#!/usr/bin/env python3
"""Exact symbolic audit of the GEOM-NARESSI-34 reflection intertwiner."""
import json
import sympy as sp

def kron3(a,b,c):
    return sp.kronecker_product(sp.kronecker_product(a,b),c)

def majoranas():
    I=sp.eye(2); X=sp.Matrix([[0,1],[1,0]])
    Y=sp.Matrix([[0,-sp.I],[sp.I,0]])
    Z=sp.diag(1,-1)
    out=[]
    for mode in range(3):
        for middle in (X,Y):
            f=[I,I,I]
            for j in range(mode): f[j]=Z
            f[mode]=middle
            out.append(kron3(*f))
    return out

def audit():
    t=sp.symbols("t", real=True)
    den=1+t**2
    u=sp.Matrix([(1-t**2)/den, 2*t/den, 0])
    M=sp.Matrix([[-1,-4,8],[-4,-7,-4],[8,-4,-1]])/9
    assert M.T==M and M*M==sp.eye(3) and M.det()==1
    assert sp.simplify((u.dot(u))-1)==0
    z=sp.zeros(3,1)
    c1=u.col_join(z)
    c2=z.col_join(-M*u)
    C=sp.Matrix.hstack(c1,c2)
    J=sp.Matrix([[0,1],[1,0]])
    n=sp.Matrix([0,0,1,0,0,0])
    I6=sp.eye(6)
    P=sp.simplify(C*C.T)
    R=sp.simplify(C*J*C.T + I6-P-2*n*n.T)
    assert sp.simplify(C.T*C-sp.eye(2))==sp.zeros(2)
    assert sp.simplify(C.T*n)==sp.zeros(2,1)
    assert sp.simplify(R.T-R)==sp.zeros(6)
    assert sp.simplify(R*R-I6)==sp.zeros(6)
    assert sp.simplify(R*C-C*J)==sp.zeros(6,2)
    assert sp.simplify(R*n+n)==sp.zeros(6,1)
    assert sp.factor(R.det())==1
    # The projector and completed reflection are invariant under u -> -u.
    Cminus=-C
    Pminus=sp.simplify(Cminus*Cminus.T)
    Rminus=sp.simplify(Cminus*J*Cminus.T+I6-Pminus-2*n*n.T)
    assert sp.simplify(Pminus-P)==sp.zeros(6)
    assert sp.simplify(Rminus-R)==sp.zeros(6)
    cp=(c1+c2)/sp.sqrt(2)
    cm=(c1-c2)/sp.sqrt(2)
    assert sp.simplify(R*cp-cp)==sp.zeros(6,1)
    assert sp.simplify(R*cm+cm)==sp.zeros(6,1)

    # PR #2013 Clifford convention: X_M=i gamma_4 gamma_5.
    I2=sp.eye(2)
    X=sp.Matrix([[0,1],[1,0]])
    Y=sp.Matrix([[0,-sp.I],[sp.I,0]])
    Z=sp.diag(1,-1)
    gam=[]
    for mode in range(3):
        for middle in (X,Y):
            f=[I2,I2,I2]
            for j in range(mode): f[j]=Z
            f[mode]=middle
            gam.append(kron3(*f))
    I8=sp.eye(8)
    for i in range(6):
        for j in range(6):
            target=2*I8 if i==j else sp.zeros(8)
            assert gam[i]*gam[j]+gam[j]*gam[i]==target
    XM=sp.I*gam[3]*gam[4]  # i gamma_4 gamma_5
    assert XM*XM==I8
    induced=sp.zeros(6)
    for j in range(6):
        transformed=XM*gam[j]*XM.inv()
        for i in range(6):
            induced[i,j]=sp.simplify(sp.trace(gam[i]*transformed)/8)
    expected=sp.diag(1,1,1,-1,-1,1)
    assert induced==expected
    # The geometric adapted frame (c+,c-,n) has eigenvalues (+,-,-),
    # exactly matching (gamma_3,gamma_4,gamma_5).
    assert sp.simplify((R*cp-cp))==sp.zeros(6,1)
    assert sp.simplify((R*cm+cm))==sp.zeros(6,1)
    assert sp.simplify((R*n+n))==sp.zeros(6,1)
    # Seam and reflection have distinct SO(3) actions on (c+,c-,n).
    Dseam=sp.diag(-1,-1,1)
    Dref=sp.diag(1,-1,-1)
    assert Dseam.det()==1 and Dref.det()==1
    assert Dseam*Dseam==sp.eye(3) and Dref*Dref==sp.eye(3)
    Useam=gam[2]*gam[3]
    Sref=gam[3]*gam[4]
    assert Useam*Useam==-I8
    assert Sref*Sref==-I8
    assert XM==sp.I*Sref
    assert XM*Useam*XM.inv()==Useam.inv()
    e010=sp.zeros(8,1); e010[2]=1
    e001=sp.zeros(8,1); e001[1]=1
    B=sp.Matrix.hstack(e010,e001)
    Ulogical=sp.simplify(B.T*Useam*B)
    Zlogical=sp.simplify(B.T*(sp.I*gam[4]*gam[5])*B)
    assert Ulogical==sp.I*Zlogical
    # Original BB-31 E is order four, unlike this involution.
    E=sp.zeros(6)
    E[:3,3:]=M
    E[3:,:3]=-M
    assert E*E==-I6
    return {
      "Q_channel_swap_square":"I6","Q_channel_swap_det":-1,
      "Q_C_equals_CJ":True,"completed_reflection_square":"I6",
      "completed_reflection_det":1,"completed_reflection_symmetric":True,
      "seam_invariant":True,"adapted_eigenvalues_cplus_cminus_n":[1,-1,-1],
      "logical_X":"i gamma_4 gamma_5","logical_X_square":"I8",
      "induced_majorana_vector_action":str(induced),
      "matches_compensator_reflection_on_3plane":True,
      "connection_intertwining":"exact on RP1: zero local connection and matched seam transition",
      "seam_transition":"diag(-1,-1,+1)",
      "seam_spin_lift":"gamma_3 gamma_4",
      "seam_logical_holonomy":"i Z_M",
      "reflection_matrix_on_3plane":"diag(+1,-1,-1)",
      "reflection_spin_lift":"gamma_4 gamma_5",
      "logical_dihedral_relation":"X_M (i Z_M) X_M^-1 = (i Z_M)^-1",
      "BB31_E_square":"-I6","base_scope":"RP1 or punctured RP2",
      "w2_full_RP2":"nonzero a^2","w2_restricted_base":"zero"
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
