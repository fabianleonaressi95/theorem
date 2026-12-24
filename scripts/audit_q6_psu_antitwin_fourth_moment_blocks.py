"""Block decomposition of the RGS fourth moment in Q6 = 1+7_AT+7_PSU+49.

The first Q3 factor is explicitly assigned to Anti-Twin (the throat);
the second Q3 factor is PSU. This is a declared model identification.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from src.rgs_seed_64_reconstruction import load_rgs_seed_data
from src.rgs_fourth_moment_bridge import (
    fourth_moment_decomposition, symmetric_traceless_basis,
)

def projectors():
    j=np.ones((8,8),dtype=float)/8.0
    c=np.eye(8)-j
    # Order: scalar, Anti-Twin throat, PSU, mixed.
    return (np.kron(j,j),np.kron(c,j),np.kron(j,c),np.kron(c,c))

def audit():
    x=load_rgs_seed_data().coordinates
    d=fourth_moment_decomposition(x)
    r=d["M4_anisotropic"]
    q=symmetric_traceless_basis()
    # B[n,a] = x_n^T Q_a x_n, five STF quadratic-harmonic evaluations.
    b=np.asarray([[p @ z @ p for z in q] for p in x])
    a=np.asarray([[np.einsum("ij,ijkl,kl",q[i],r,q[j])
                   for j in range(5)] for i in range(5)])
    # Full fourth-moment operator on Sym_0: isotropic part is 2c I.
    afull=a+2.0*d["isotropic_coefficient"]*np.eye(5)
    k=b @ afull @ b.T
    ps=projectors()
    kn=max(float(np.linalg.norm(k,"fro")),1e-30)
    blocks=[[float(np.linalg.norm(ps[i]@k@ps[j],"fro")/kn)
             for j in range(4)] for i in range(4)]
    weights=[float(np.linalg.norm(p@b,"fro")**2/
                   np.linalg.norm(b,"fro")**2) for p in ps]
    ranks=[[int(np.linalg.matrix_rank(ps[i]@k@ps[j],tol=1e-8))
            for j in range(4)] for i in range(4)]
    # Separate anisotropic contribution, to expose the cubic fourth-moment
    # residual rather than hiding it in the isotropic constitutive term.
    kr=b @ a @ b.T
    krn=max(float(np.linalg.norm(kr,"fro")),1e-30)
    rblocks=[[float(np.linalg.norm(ps[i]@kr@ps[j],"fro")/krn)
              for j in range(4)] for i in range(4)]
    return {
      "status":"NUMERIC_FINITE_SEED_CONDITIONAL_Q6_LABELLING",
      "basis_order":["1","7_AT_throat","7_PSU","49_mixed"],
      "identification":{
        "first_factor":"Anti-Twin / throat",
        "second_factor":"PSU",
        "qualification":"Declared physical interpretation; not derived from continuum field equations."
      },
      "seed":{
        "M2_isotropy_residual":float(np.linalg.norm(d["M2"]-80*np.eye(3))),
        "fourth_moment_isotropic_coefficient":float(d["isotropic_coefficient"]),
        "anisotropic_operator_eigenvalues":np.linalg.eigvalsh(a).tolist(),
        "full_STF_operator_eigenvalues":np.linalg.eigvalsh(afull).tolist()
      },
      "STF_evaluation_sector_weights":weights,
      "full_fourth_moment_node_kernel":{
        "definition":"K4 = B (A_R + 2*c*I_5) B^T",
        "relative_block_frobenius_norms":blocks,
        "block_ranks":ranks,
        "symmetry_residual":float(np.linalg.norm(k-k.T))
      },
      "anisotropic_fourth_moment_node_kernel":{
        "definition":"K4_aniso = B A_R B^T",
        "relative_block_frobenius_norms":rblocks
      },
      "interpretation":{
        "AT_sector_weight":weights[1],
        "PSU_sector_weight":weights[2],
        "mixed_sector_weight":weights[3],
        "AT_to_PSU_block_norm":blocks[1][2],
        "AT_to_mixed_block_norm":blocks[1][3],
        "PSU_to_mixed_block_norm":blocks[2][3],
        "AT_isolated_in_this_kernel":bool(blocks[1][2]<1e-12 and blocks[1][3]<1e-12),
        "PSU_mixed_coupling_present":bool(blocks[2][3]>1e-12)
      },
      "limitations":[
        "The 64-site product ordering is a declared Q3 x Q3 labelling.",
        "The kernel is a finite-seed STF evaluation lift, not a continuum throat Green operator.",
        "A vanishing AT-to-PSU block in this particular kernel does not prove absence of dynamical exchange; that requires the Frolov-Zelnikov operator and a throat matching law."
      ]
    }

def main():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=Path("results/json/q6_psu_antitwin_fourth_moment_blocks.json"))
    args=p.parse_args()
    out=audit()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
