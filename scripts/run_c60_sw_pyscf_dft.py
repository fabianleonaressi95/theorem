#!/usr/bin/env python3
"""Optional PBE0/def2-SVP single-point DFT and real-space density export.

Requires RDKit and PySCF. MMFF94s prepares initial geometries only; electronic
energies and density are from PySCF DFT. No DFT geometry optimization or TS.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
from audit_c60_mmff94s_relaxed_coulomb import c60_ideal, mmff_relax
from audit_c60_stone_wales import graph_from_bonds, oriented_faces, enumerate_switches

def centered(x): return x-np.mean(x,axis=0)

def write_xyz(path,xyz):
    with open(path,"w",encoding="utf-8") as f:
        f.write(f"{len(xyz)}\nC60 geometry; coordinates in Angstrom\n")
        for x,y,z in xyz: f.write(f"C {x:.12f} {y:.12f} {z:.12f}\n")

def run_case(label,xyz,out,basis,xc,grid):
    try:
        from pyscf import gto,dft
        from pyscf.tools import cubegen
    except Exception as e: raise RuntimeError("Install PySCF with python -m pip install pyscf.") from e
    mol=gto.M(atom=[("C",tuple(map(float,p))) for p in xyz],basis=basis,unit="Angstrom",charge=0,spin=0,verbose=3)
    mf=dft.RKS(mol); mf.xc=xc; mf.conv_tol=1e-9; mf.max_cycle=200
    energy=float(mf.kernel())
    if not mf.converged: raise RuntimeError(f"{label}: DFT SCF did not converge")
    occ=np.flatnonzero(mf.mo_occ>1e-8); virt=np.flatnonzero(mf.mo_occ<1e-8)
    homo=float(mf.mo_energy[occ[-1]]); lumo=float(mf.mo_energy[virt[0]]); dm=mf.make_rdm1()
    density_path=out/f"{label}_density.cube"
    cubegen.density(mol,str(density_path),dm,nx=grid,ny=grid,nz=grid)
    return {"method":f"{xc}/{basis}","energy_hartree":energy,"homo_hartree":homo,"lumo_hartree":lumo,"homo_lumo_gap_hartree":lumo-homo,"density_cube":density_path.name,"electron_count_from_density_matrix":float(np.einsum("ij,ji",dm,mol.intor("int1e_ovlp"))),"scf_converged":bool(mf.converged),"geometry_source":"RDKit MMFF94s relaxed geometry; not DFT optimized"}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--out-dir",default="c60_pyscf_dft"); p.add_argument("--basis",default="def2-svp"); p.add_argument("--xc",default="pbe0"); p.add_argument("--grid",type=int,default=100); p.add_argument("--max-iterations",type=int,default=10000); a=p.parse_args()
    out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True); xyz,bonds=c60_ideal(); g=graph_from_bonds(len(xyz),bonds)
    moves=enumerate_switches(g,oriented_faces(g))
    if len(moves)!=30: raise RuntimeError(f"Expected 30 labelled SW moves, got {len(moves)}")
    post=moves[0]["graph"]; x0,m0=mmff_relax(xyz,bonds,a.max_iterations); x1,m1=mmff_relax(xyz,sorted(post.edges()),a.max_iterations)
    x0=centered(x0); x1=centered(x1); write_xyz(out/"C60_pristine_MMFF94s.xyz",x0); write_xyz(out/"C60_SW_MMFF94s.xyz",x1)
    before=run_case("C60_pristine",x0,out,a.basis,a.xc,a.grid); after=run_case("C60_SW",x1,out,a.basis,a.xc,a.grid)
    report={"status":"computed_pyscf_dft_single_points","charge":0,"spin":0,"atoms":60,"functional":a.xc,"basis":a.basis,"geometry_relaxation":{"pristine_MMFF94s":m0,"stone_wales_MMFF94s":m1},"pristine":before,"stone_wales":after,"differences":{"total_energy_hartree":after["energy_hartree"]-before["energy_hartree"],"homo_lumo_gap_hartree":after["homo_lumo_gap_hartree"]-before["homo_lumo_gap_hartree"]},"limitations":["Single-point DFT on MMFF94s-relaxed structures; no DFT geometry optimization.","No transition-state search or activation barrier.","The density cubes use molecule-dependent default grids; align/interpolate grids before pointwise density subtraction.","A functional/basis sensitivity study is still required."]}
    (out/"pyscf_dft_report.json").write_text(json.dumps(report,indent=2)+"\n"); print(json.dumps(report,indent=2))
if __name__=="__main__": main()
