#!/usr/bin/env python3
"""Controlled ambient-metric perturbation audit for Q6 Freudenthal A/B sheaves.
Manual execution trigger marker: 2026-12-29 dense 41-point scan.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
import q6_freudenthal_ab_exact_audit as exact
import q6_freudenthal_ab_spectral_audit as spectral

EPS_GRID = (0.10, 0.25, 0.50, 0.75)
BISECTION_STEPS = 8
DENSE_SCAN_POINTS = 41
DENSE_SCAN_LO = 0.6885
DENSE_SCAN_HI = 0.6915
TRACKED_POSITIVE_MODES = 4
DIRECTIONS = {
    "diagonal_axis": np.diag([1.0, -1.0, 0.0, 0.0]),
    "off_diagonal_01": np.array([[0,1,0,0],[1,0,0,0],[0,0,0,0],[0,0,0,0]], dtype=float),
    "mixed_03": np.array([[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]], dtype=float),
}
DEGREES = (1, 2)

def gram_blocks(bases, H):
    all_grams, all_inverses = [], []
    for level in bases:
        gs, gis = [], []
        for B in level:
            Bn = np.asarray(B.tolist(), dtype=float)
            G = Bn.T @ H @ Bn
            if float(np.linalg.eigvalsh(G)[0]) <= 0:
                raise ValueError("non-positive stalk Gram matrix")
            gs.append(sps.csr_matrix(G))
            gis.append(sps.csr_matrix(np.linalg.inv(G)))
        all_grams.append(sps.block_diag(gs, format="csc"))
        all_inverses.append(sps.block_diag(gis, format="csc"))
    return all_grams, all_inverses

def prepare():
    return {"A": spectral.build_deltas(exact.A), "B": spectral.build_deltas(exact.B)}

def evaluate(prepared, H):
    ref = json.loads(Path("audits/Q6_FREUDENTHAL_AB_EXACT.json").read_text(encoding="utf-8"))
    vals, residuals = {}, {}
    for label in ("A", "B"):
        bases, dimensions, deltas = prepared[label]
        grams, inverses = gram_blocks(bases, H)
        vals[label], residuals[label] = {}, {}
        for degree in DEGREES:
            K = spectral.stiffness(deltas, grams, inverses, degree)
            nullity = int(ref[label]["betti_numbers"][degree])
            eig = spla.eigsh(K, k=nullity+TRACKED_POSITIVE_MODES, M=grams[degree], sigma=1e-6,
                             which="LM", tol=2e-8, maxiter=30000,
                             return_eigenvectors=False)
            eig = np.sort(np.real(eig))
            residual = float(np.max(np.abs(eig[:nullity])))
            if residual > 2e-6 or eig[nullity] <= 1e-7:
                raise RuntimeError(f"harmonic/null-gap check failed: {label}, {degree}, {eig}")
            vals[label][str(degree)] = float(eig[nullity])
            residuals[label][str(degree)] = residual
            vals[label][f"{degree}_tracked"] = [float(x) for x in eig[nullity:nullity+TRACKED_POSITIVE_MODES]]
    gaps = {str(k): vals["B"][str(k)]-vals["A"][str(k)] for k in DEGREES}
    return {"first_positive": vals, "max_harmonic_residual": residuals, "gaps_B_minus_A": gaps}

def dense_scan(prepared):
    epsilons = np.linspace(DENSE_SCAN_LO, DENSE_SCAN_HI, DENSE_SCAN_POINTS)
    records = []
    for eps in epsilons:
        H = np.eye(4) + float(eps) * DIRECTIONS["diagonal_axis"]
        min_h = float(np.linalg.eigvalsh(H)[0])
        if min_h <= 0:
            raise RuntimeError("dense scan left SPD cone")
        ev = evaluate(prepared, H)
        row = {"epsilon": float(eps), "min_eigenvalue_H": min_h,
               "first_positive": {}, "tracked_gaps_B_minus_A": {}}
        for degree in DEGREES:
            key = f"{degree}_tracked"
            row["first_positive"][str(degree)] = {
                label: ev["first_positive"][label][key] for label in ("A", "B")}
            row["tracked_gaps_B_minus_A"][str(degree)] = [
                row["first_positive"][str(degree)]["B"][i] -
                row["first_positive"][str(degree)]["A"][i]
                for i in range(TRACKED_POSITIVE_MODES)]
        records.append(row)
    crossings = {}
    for degree in DEGREES:
        crossings[str(degree)] = []
        for mode in range(TRACKED_POSITIVE_MODES):
            for left, right in zip(records, records[1:]):
                gl = left["tracked_gaps_B_minus_A"][str(degree)][mode]
                gr = right["tracked_gaps_B_minus_A"][str(degree)][mode]
                if gl * gr < 0:
                    crossings[str(degree)].append({
                        "ordered_mode_index": mode + 1,
                        "bracket": [left["epsilon"], right["epsilon"]],
                        "gap_values": [gl, gr]})
    return {"epsilon_interval": [DENSE_SCAN_LO, DENSE_SCAN_HI],
            "point_count": DENSE_SCAN_POINTS,
            "tracked_positive_modes_per_configuration": TRACKED_POSITIVE_MODES,
            "records": records, "ordered_mode_crossings": crossings,
            "interpretation_note": "Modes are sorted by eigenvalue at each epsilon; ordered-index tracking is not eigenvector continuation and cannot by itself rule out branch exchanges."}

def main():
    prepared = prepare()
    baseline = evaluate(prepared, np.eye(4))
    records = []
    for name, S in DIRECTIONS.items():
        norm = float(np.linalg.norm(S, 2))
        assert abs(norm-1.0) < 1e-12
        for sign in (-1, 1):
            for eps in EPS_GRID:
                t = sign*eps
                H = np.eye(4)+t*S
                min_eig_H = float(np.linalg.eigvalsh(H)[0])
                assert min_eig_H > 0
                records.append({"direction":name,"S":S.tolist(),"operator_norm_S":norm,
                                "epsilon":t,"min_eigenvalue_H":min_eig_H,
                                **evaluate(prepared,H)})
    crossings = []
    for name in DIRECTIONS:
        for degree in DEGREES:
            series = sorted([r for r in records if r["direction"]==name], key=lambda r:r["epsilon"])
            points = [(0.0,baseline["gaps_B_minus_A"][str(degree)])]
            points += [(r["epsilon"],r["gaps_B_minus_A"][str(degree)]) for r in series]
            points.sort()
            for (x0,y0),(x1,y1) in zip(points,points[1:]):
                if y0*y1 < 0:
                    crossings.append({"direction":name,"degree":degree,
                                      "bracket":[x0,x1],"gap_values":[y0,y1]})
    refined = []
    for crossing in crossings:
        name, degree = crossing["direction"], int(crossing["degree"])
        S = DIRECTIONS[name]
        lo, hi = map(float, crossing["bracket"])
        flo, fhi = map(float, crossing["gap_values"])
        history = []
        for _ in range(BISECTION_STEPS):
            mid = (lo+hi)/2.0
            metric = np.eye(4)+mid*S
            if float(np.linalg.eigvalsh(metric)[0]) <= 0:
                raise RuntimeError("bisection left the positive-definite metric cone")
            evaluated = evaluate(prepared, metric)
            fmid = float(evaluated["gaps_B_minus_A"][str(degree)])
            history.append({"epsilon":mid,"gap":fmid})
            if flo*fmid <= 0:
                hi, fhi = mid, fmid
            else:
                lo, flo = mid, fmid
        refined.append({"direction":name,"degree":degree,
                        "initial_bracket":crossing["bracket"],
                        "final_bracket":[lo,hi],"final_gap_values":[flo,fhi],
                        "midpoint_estimate":(lo+hi)/2.0,
                        "bisection_steps":BISECTION_STEPS,"history":history})
    result = {
        "status":"NUMERIC",
        "carrier":"Freudenthal triangulation of Q6 3-skeleton",
        "perturbation":"H(epsilon)=I+epsilon*S; S symmetric; operator_norm(S)=1",
        "epsilon_grid_each_sign":list(EPS_GRID),
        "directions":{k:v.tolist() for k,v in DIRECTIONS.items()},
        "degrees_tested":list(DEGREES),"baseline":baseline,"samples":records,
        "dense_diagonal_scan":dense_scan(prepared),
        "sampled_gap_sign_change_brackets":crossings,
        "refined_gap_sign_changes":refined,
        "conclusion":("A sampled sign change was detected and its bracket refined numerically by bisection."
                      if crossings else "No sign change on this finite grid. This is not a uniform stability certificate."),
        "limitations":["Eigenvalues are numerical approximations.",
                       "Bisection refines a numerical sign-change bracket; it is not an exact root certificate.",
                       "Dense scan follows sorted eigenvalue indices, not eigenvectors; branch continuation remains unresolved.",
                       "A finite grid and one-dimensional bisection do not prove a direction-uniform perturbation radius.",
                       "Only the listed ambient metric directions and epsilon values were tested.",
                       "Exact cohomology is metric-independent and certified separately."]
    }
    out=Path("audits/Q6_FREUDENTHAL_AB_METRIC_PERTURBATIONS.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
