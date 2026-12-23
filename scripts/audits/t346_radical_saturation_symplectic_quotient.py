#!/usr/bin/env python3
"""T346: exact integral radical and nondegenerate quotient of the T345 complement.

Smith decomposition U * Jc * V = D is performed over ZZ with U,V
unimodular. The final six columns of V give the full integral kernel;
the first sixteen give a unimodular complement and hence a basis of
Z^22 / ker(Jc). No rational rescaling or guessed saturation is used.
"""
from math import prod
from pathlib import Path
import sys

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from t345_orthogonal_complement_discriminant import run_audit as run_t345


def run_audit():
    prior = run_t345()
    Jc = prior["restricted_form"]
    assert Jc.shape == (22, 22) and Jc == -Jc.T
    assert Jc.rank() == 16

    # Full Smith decomposition over ZZ: S * Jc * V = D.
    dm = DomainMatrix.from_Matrix(Jc).convert_to(ZZ)
    Ddm, Sdm, Vdm = smith_normal_decomp(dm)
    D = Ddm.to_Matrix()
    S = Sdm.to_Matrix()
    V = Vdm.to_Matrix()
    assert S * Jc * V == D
    assert abs(int(S.det())) == 1
    assert abs(int(V.det())) == 1

    diagonal = [abs(int(D[i, i])) for i in range(22)]
    nonzero = [d for d in diagonal if d]
    zero_count = diagonal.count(0)
    assert len(nonzero) == 16 and zero_count == 6
    assert all(nonzero[i] % nonzero[i-1] == 0
               for i in range(1, len(nonzero)))

    # The right Smith transform is a unimodular basis change in the domain.
    # Its last six columns span the entire integer kernel, not just a
    # finite-index sublattice of the rational nullspace.
    Q = V[:, :16]
    K = V[:, 16:]
    assert Q.shape == (22, 16) and K.shape == (22, 6)
    assert Jc * K == Matrix.zeros(22, 6)
    assert K.T * Jc == Matrix.zeros(6, 22)
    W = Matrix.hstack(Q, K)
    assert W == V and abs(int(W.det())) == 1

    # The quotient Z^22/K is free with basis represented by Q.
    # Since K is the radical, the form descends and is represented by Jq.
    Jq = Q.T * Jc * Q
    assert Jq.shape == (16, 16)
    assert Jq == -Jq.T
    assert Jq.rank() == 16
    Sq = smith_normal_form(Jq, domain=ZZ)
    quotient_smith = [abs(int(Sq[i, i])) for i in range(16)]
    assert quotient_smith == nonzero

    # Alternating Smith factors occur in equal adjacent pairs. Their first
    # members are the symplectic elementary divisors of the quotient form.
    assert all(quotient_smith[i] == quotient_smith[i+1]
               for i in range(0, 16, 2))
    elementary = quotient_smith[::2]
    assert all(elementary[i] % elementary[i-1] == 0
               for i in range(1, len(elementary)))
    discriminant_order = prod(quotient_smith)
    assert discriminant_order == prior["complement_discriminant_order"]

    print("T346 EXACT INTEGRAL RADICAL / QUOTIENT AUDIT")
    print(f"complement_form_shape={Jc.shape}; complement_rank={Jc.rank()}")
    print(f"smith_left_transform_unimodular={abs(int(S.det())) == 1}")
    print(f"smith_right_transform_unimodular={abs(int(V.det())) == 1}")
    print(f"integral_radical_basis_shape={K.shape}")
    print(f"integral_radical_rank={K.rank()}; radical_kernel_exact=True")
    print(f"quotient_basis_shape={Q.shape}")
    print(f"combined_quotient_radical_basis_determinant={int(W.det())}")
    print(f"quotient_form_shape={Jq.shape}; quotient_form_rank={Jq.rank()}")
    print(f"quotient_smith_invariants={quotient_smith}")
    print(f"symplectic_elementary_divisors={elementary}")
    print(f"quotient_discriminant_order={discriminant_order}")
    print("radical_saturated=True")
    print("quotient_free=True")
    print("quotient_pairing_unimodular=False")
    print("STATUS: exact integral radical and induced quotient classification")
    print("BOUNDARY: quotient is nondegenerate but retains finite discriminant")
    print("PASS")
    return {
        "radical_basis": K,
        "quotient_basis": Q,
        "quotient_form": Jq,
        "quotient_smith": quotient_smith,
        "symplectic_elementary_divisors": elementary,
        "discriminant_order": discriminant_order,
    }


if __name__ == "__main__":
    run_audit()
