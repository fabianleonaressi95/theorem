#!/usr/bin/env python3
"""PBE0 DFT comparison for pristine C60 and a pyracylene Stone-Wales graph.

MMFF94s supplies starting geometries; the electronic structures are PBE0
single points. Densities are evaluated on one shared, Kabsch-aligned grid.
This is not a DFT geometry optimization or a transition-state calculation.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
from audit_c60_mmff94s_relaxed_coulomb import c60_ideal, mmff_relax
from audit_c60_stone_wales import graph_from_bonds, oriented_faces, enumerate_switches

BOHR_PER_ANGSTROM = 1.8897261254578281

def centered(x):
    return x-np.mean(x,axis=0)

def write_xyz(path,xyz):
    with open(path,"w",encoding="utf-8") as f:
        f.write(f"{len(xyz)}\nC60 geometry; coordinates in Angstrom\n")
        for x,y,z in xyz: f.write(f"C {x:.12f} {y:.12f} {z:.12f}\n")

def kabsch_row(source,target):
    """Return R,t such that source @ R + t best fits target."""
    sc=source.mean(axis=0); tc=target.mean(axis=0)
    u,_,vt=np.linalg.svd((source-sc).T@(target-tc))
    fix=np.eye(3); fix[-1,-1]=np.linalg.det(u@vt)
    r=u@fix@vt
    return r,tc-sc@r

def vertex_curvature_load(faces,nvertices):
    out=np.zeros(nvertices,dtype=float)
    for face in faces:
        kappa=6-len(face)
        for v in face: out[int(v)]+=kappa/3.0
    return out

def run_case(label,xyz,out,basis,xc):
    try:
        from pyscf import gto,dft
        from pyscf.tools import cubegen
    except Exception as e:
        raise RuntimeError("Install PySCF with python -m pip install pyscf.") from e
    mol=gto.M(atom=[("C",tuple(map(float,p))) for p in xyz],
              basis=basis,unit="Angstrom",charge=0,spin=0,verbose=3)
    mf=dft.RKS(mol); mf.xc=xc; mf.conv_tol=1e-9; mf.max_cycle=200
    energy=float(mf.kernel())
    if not mf.converged: raise RuntimeError(f"{label}: DFT SCF did not converge")
    occ=np.flatnonzero(mf.mo_occ>1e-8); virt=np.flatnonzero(mf.mo_occ<1e-8)
    homo=float(mf.mo_energy[occ[-1]]); lumo=float(mf.mo_energy[virt[0]])
    dm=mf.make_rdm1()
    pop,charges=mf.mulliken_pop(verbose=0)
    density_path=out/f"{label}_density.cube"
    cubegen.density(mol,str(density_path),dm,nx=100,ny=100,nz=100)
    meta={"method":f"{xc}/{basis}","energy_hartree":energy,
          "homo_hartree":homo,"lumo_hartree":lumo,
          "homo_lumo_gap_hartree":lumo-homo,
          "density_cube":density_path.name,
          "electron_count_from_density_matrix":float(np.einsum("ij,ji",dm,mol.intor("int1e_ovlp"))),
          "scf_converged":bool(mf.converged),
          "geometry_source":"RDKit MMFF94s relaxed geometry; not DFT optimized"}
    return meta,mol,mf,dm,np.asarray(charges,dtype=float)

def density_on_grid(mol,dm,coords,chunk=4096):
    from pyscf import dft
    ni=dft.numint.NumInt()
    rho=np.empty(len(coords),dtype=float)
    for start in range(0,len(coords),chunk):
        xyz=coords[start:start+chunk]
        ao=mol.eval_gto("GTOval",xyz)
        rho[start:start+chunk]=ni.eval_rho(mol,ao,dm,xctype="LDA")
    return rho

def write_cube(path,origin,step,n,atoms_bohr,values,title):
    with open(path,"w",encoding="utf-8") as f:
        f.write(title+"\n")
        f.write("PBE0 density on common aligned Cartesian grid; units e/Bohr^3\n")
        f.write(f"{len(atoms_bohr)} {origin[0]:.9f} {origin[1]:.9f} {origin[2]:.9f}\n")
        f.write(f"{n} {step:.9f} 0.000000000 0.000000000\n")
        f.write(f"{n} 0.000000000 {step:.9f} 0.000000000\n")
        f.write(f"{n} 0.000000000 0.000000000 {step:.9f}\n")
        for atom in atoms_bohr:
            f.write(f"6 0.000000 {atom[0]:.9f} {atom[1]:.9f} {atom[2]:.9f}\n")
        vals=np.asarray(values).reshape(n,n,n).ravel()
        for i in range(0,len(vals),6):
            f.write(" ".join(f"{v: .5E}" for v in vals[i:i+6])+"\n")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out-dir",default="c60_pyscf_dft")
    p.add_argument("--basis",default="def2-svp")
    p.add_argument("--xc",default="pbe0")
    p.add_argument("--density-grid",type=int,default=100)
    p.add_argument("--density-half-width-bohr",type=float,default=15.0)
    p.add_argument("--max-iterations",type=int,default=10000)
    a=p.parse_args()
    out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True)
    xyz,bonds=c60_ideal(); g=graph_from_bonds(len(xyz),bonds)
    faces0=oriented_faces(g); moves=enumerate_switches(g,faces0)
    if len(moves)!=30: raise RuntimeError(f"Expected 30 labelled SW moves, got {len(moves)}")
    post=moves[0]["graph"]; faces1=moves[0]["faces"]
    x0,m0=mmff_relax(xyz,bonds,a.max_iterations)
    x1,m1=mmff_relax(xyz,sorted(post.edges()),a.max_iterations)
    x0=centered(x0); x1=centered(x1)
    write_xyz(out/"C60_pristine_MMFF94s.xyz",x0)
    write_xyz(out/"C60_SW_MMFF94s.xyz",x1)
    before,mol0,mf0,dm0,q0=run_case("C60_pristine",x0,out,a.basis,a.xc)
    after,mol1,mf1,dm1,q1=run_case("C60_SW",x1,out,a.basis,a.xc)
    # Align SW nuclei to pristine atom order and evaluate both densities on one grid.
    pxyz=mol0.atom_coords(); sxyz=mol1.atom_coords()
    rot,trans=kabsch_row(sxyz,pxyz)
    aligned=sxyz@rot+trans
    rmsd=float(np.sqrt(np.mean(np.sum((aligned-pxyz)**2,axis=1))))
    n=int(a.density_grid); half=float(a.density_half_width_bohr)
    axis=np.linspace(-half,half,n); step=float(axis[1]-axis[0])
    origin=np.array([axis[0]]*3)
    gx,gy,gz=np.meshgrid(axis,axis,axis,indexing="ij")
    points=np.column_stack((gx.ravel(),gy.ravel(),gz.ravel()))
    rho0=density_on_grid(mol0,dm0,points)
    points_sw=(points-trans)@rot.T
    rho1=density_on_grid(mol1,dm1,points_sw)
    delta=rho1-rho0
    dv=step**3
    int0=float(rho0.sum()*dv); int1=float(rho1.sum()*dv)
    signed=float(delta.sum()*dv); l1=float(np.abs(delta).sum()*dv)
    density_stats={"common_grid_shape":[n,n,n],"origin_bohr":origin.tolist(),
      "spacing_bohr":step,"box_half_width_bohr":half,
      "kabsch_rmsd_angstrom":rmsd/BOHR_PER_ANGSTROM,
      "pristine_integrated_electrons":int0,"stone_wales_integrated_electrons":int1,
      "signed_density_difference_electrons":signed,
      "absolute_density_difference_electrons":l1,
      "half_l1_density_difference_electrons":l1/2,
      "rms_density_difference_e_per_bohr3":float(np.sqrt(np.mean(delta**2))),
      "max_abs_density_difference_e_per_bohr3":float(np.max(np.abs(delta))),
      "grid_note":"Both all-electron densities evaluated directly by PySCF on the same Cartesian grid after rigid Kabsch alignment; no interpolation between independently generated cube grids."}
    atoms0=pxyz
    atoms1=aligned
    write_cube(out/"C60_pristine_density_common_grid.cube",origin,step,n,atoms0,rho0,"Pristine C60 all-electron density")
    write_cube(out/"C60_SW_density_aligned_common_grid.cube",origin,step,n,atoms1,rho1,"Stone-Wales C60 density rigidly aligned to pristine")
    write_cube(out/"C60_SW_minus_pristine_density_common_grid.cube",origin,step,n,atoms0,delta,"Stone-Wales minus pristine all-electron density")
    k0=vertex_curvature_load(faces0,len(xyz)); k1=vertex_curvature_load(faces1,len(xyz))
    dk=k1-k0; dq=q1-q0
    if np.std(dk)>0 and np.std(dq)>0:
        pearson=float(np.corrcoef(dk,dq)[0,1])
        try:
            from scipy.stats import spearmanr
            spearman=float(spearmanr(dk,dq).statistic)
        except Exception: spearman=None
    else: pearson=None; spearman=None
    mulliken={"pristine_atomic_charges":q0.tolist(),"stone_wales_atomic_charges":q1.tolist(),
      "delta_atomic_charges_SW_minus_pristine":dq.tolist(),
      "vertex_curvature_load_pristine":k0.tolist(),"vertex_curvature_load_stone_wales":k1.tolist(),
      "delta_vertex_curvature_load":dk.tolist(),
      "pearson_correlation_delta_charge_vs_delta_vertex_curvature":pearson,
      "spearman_correlation_delta_charge_vs_delta_vertex_curvature":spearman,
      "interpretation":"Mulliken charges are basis-dependent population-analysis descriptors, not observables; correlation is exploratory and based on one graph/isomer pair."}
    report={"status":"computed_pyscf_dft_single_points_with_common_grid_density",
      "charge":0,"spin":0,"atoms":60,"functional":a.xc,"basis":a.basis,
      "geometry_relaxation":{"pristine_MMFF94s":m0,"stone_wales_MMFF94s":m1},
      "pristine":before,"stone_wales":after,
      "differences":{"total_energy_hartree":after["energy_hartree"]-before["energy_hartree"],
        "total_energy_eV":(after["energy_hartree"]-before["energy_hartree"])*27.211386245988,
        "homo_lumo_gap_hartree":after["homo_lumo_gap_hartree"]-before["homo_lumo_gap_hartree"],
        "homo_lumo_gap_reduction_percent":100*(1-after["homo_lumo_gap_hartree"]/before["homo_lumo_gap_hartree"])},
      "aligned_density_comparison":density_stats,"mulliken_curvature_comparison":mulliken,
      "limitations":["Single-point DFT on MMFF94s-relaxed structures; no DFT geometry optimization.",
        "No transition-state search or activation barrier.",
        "PBE0/STO-3G is a minimal-basis pilot, not a basis-converged molecular prediction.",
        "The all-electron density difference includes both electronic redistribution and the effect of relaxed nuclear displacements.",
        "Mulliken charges and their correlation with graph curvature are basis-dependent exploratory descriptors.",
        "A functional/basis sensitivity study and DFT geometry optimization are required."]}
    (out/"pyscf_dft_report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()
