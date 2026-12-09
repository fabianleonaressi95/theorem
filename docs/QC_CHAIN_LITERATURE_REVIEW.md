# QC-Chain literature review: Hodge, discrete Ricci curvature, and transaction-network anomaly detection

**Classification:** source-based literature review. No new mathematical claims are made here; every reference below was verified via publisher/DOI or a stable arXiv identifier. Items marked **[preprint]** or **[not fully verified]** have not been confirmed against the published version.

**Companion document:** `docs/QC_CHAIN_HODGE_RICCI_BRIDGE.md` already separates the three mathematical channels (combinatorial Hodge Laplacian, metric Ricci reconstruction via T136, and connection/holonomy curvature via T157–T158). This review supplies the external prior art for each channel.

---

## 1. Combinatorial Hodge decomposition on oriented cell complexes

| Source | Mathematical object |
|---|---|
| J. Dodziuk, *Finite-difference approach to the Hodge theory of harmonic forms*, Amer. J. Math. **98**(1):79–104 (1976). DOI `10.2307/2373615` | Discrete Hodge theory on simplicial complexes; the combinatorial Laplacian depends on the choice of inner product on cochains |
| B. Eckmann, *Harmonische Funktionen und Randwerte auf Riemann-Flächen*, Comment. Math. Helv. **16**:241–252 (1944) | Foundational observation: an inner product on cochains induces a combinatorial Hodge theory |
| X. Jiang, L.-H. Lim, Y. Yao, Y. Ye, *Statistical ranking and combinatorial Hodge theory*, Math. Program. Ser. B **127**:203–218 (2011). DOI `10.1007/s10107-010-0419-x` | HodgeRank: ranking edge-flows decomposed into a gradient component plus a divergence-free flow; graph Helmholtzian |
| L.-H. Lim, *Hodge Laplacians on Graphs*, SIAM Review **62**(3):685–716 (2020). DOI `10.1137/18M1223101` | Survey; most of the theory reduces to linear algebra of matrices satisfying `AB = 0` |
| D. Horak, J. Jost, *Spectra of combinatorial Laplace operators on simplicial complexes*, Adv. Math. **244** (2013) 303–336. DOI `10.1016/j.aim.2013.04.012` | Simplicial (hence cell-complex) Laplace spectra **[verified as existing; full text not re-read]** |

The canonical literature covers **graphs** (only Δ0, Δ1 with no 2-cells) and **simplicial complexes**. Generic CW/cell complexes are covered by Forman (§3) and, in the simplicial case, Horak–Jost.

**Relevance to `models/qc_chain_hodge.py`:** the module implements exactly this scheme (oriented B1, B2; Δk; Helmholtz-type decomposition). The filled square having Δ1 positive definite (β1 = 0) is the standard mechanism by which a 2-cell kills the harmonic component — expected, not novel.

## 2. Ollivier–Ricci curvature on graphs

| Source | Mathematical object |
|---|---|
| Y. Ollivier, *Ricci curvature of metric spaces*, C. R. Math. Acad. Sci. Paris **345**(11):643–646 (2007). DOI `10.1016/j.crma.2007.10.041` | Ricci curvature of metric spaces with a measure: `W₁(m_x, m_y) = (1 − κ) d(x,y)` |
| Y. Ollivier, *A survey of Ricci curvature for metric spaces and Markov chains*, Adv. Stud. Pure Math. **57** (2010), 343–381 | Survey; on a graph κ(x,y) = 1 − W₁/d(x,y) for the lazy random-walk measures |
| C. Jost, S. Liu, *Ollivier's Ricci curvature, local clustering and curvature dimension inequalities on graphs*, Discrete Comput. Geom. **51**(2):300–322 (2014). DOI `10.1007/s00454-013-9558-1` | Ollivier curvature on graphs, link with local clustering |
| L. Lin, L. Lu, S.-T. Yau, *Ricci curvature of graphs*, Tohoku Math. J. **63**(4):605–627 (2011). DOI `10.2748/tmj/1325886283` | Ollivier κ on graphs via optimal transport |

**Object studied:** a **graph (combinatorial) curvature** — local, edge-based, defined through Wasserstein transport. It is not a Laplacian spectrum and not a Riemannian Ricci tensor.

## 3. Forman–Ricci curvature on graphs and CW complexes

| Source | Mathematical object |
|---|---|
| R. Forman, *Bochner's method for cell complexes and combinatorial Ricci curvature*, Discrete Comput. Geom. **29**(3):323–374 (2003). DOI `10.1007/s00454-002-0743-x` | Combinatorial curvature functions `F_p` on **cell complexes / CW complexes**, derived from a Bochner-type argument; for p = 1 it plays the role of Ricci curvature |
| R. Forman, *A user's guide to discrete Morse theory*, Sém. Lothar. Combin. **48** (2002), Art. B48c | Companion: discrete Morse/Laplacian framework |

**Key distinction:** Forman is the only one of the three curvatures defined on **CW complexes** like ours — `Ric(e)` of an edge depends on the number of 2-cells containing it and on neighbouring edges. It is computable directly from B1/B2 without metric data, making it the natural candidate for a future `lambda_geom * R_curv` term — but no such combination is made in this module.

## 4. Regge curvature and deficit angles

| Source | Mathematical object |
|---|---|
| T. Regge, *General relativity without coordinates*, Nuovo Cimento **19**:558–571 (1961). DOI `10.1007/BF02733251` | Curvature concentrated on codimension-2 faces of a piecewise-flat simplicial complex, measured by deficit angles |
| A.P. Gentle, *Regge calculus: a unique tool for numerical relativity*, Gen. Relativ. Gravit. **34**:1701–1718 (2002). arXiv:gr-qc/0408006 | Review: Regge action/equations on a simplicial lattice |

**Object studied:** **metric curvature** distributed over (n−2)-cells — requires edge lengths and dihedral angles, i.e. metric data the transaction graph does not carry. In 2D the deficit around a vertex reduces to Gaussian curvature.

## 5. Metric Ricci reconstruction from tetrahedral volume moments (T136)

| Source | Mathematical object |
|---|---|
| T136 in this repository (`theorems/T136-tetrahedral-volume-moment-reconstruction-ricci-q6.md`, `audits/t136_*.py`) | Reconstruction of the **3D Ricci tensor** from moments of geodesic tetrahedral volumes: `V_g(T_r) = r³|T| − (r⁵/6) Ric_ij M^ij(T) + O(r⁶)` → conditional linear inverse problem `b_a = A_{a,ij} Ric^ij` |
| *Coarse Ricci curvature of weighted Riemannian manifolds*, Trans. Amer. Math. Soc. (DOI `10.1090/tran/9482`) | Generalized Ricci retrieved asymptotically from scaled metric derivatives of W₁ distances between weighted volume measures — coarse Ollivier-type object, not a tensor reconstruction |
| *An Information-Theoretic Reconstruction of Curvature*, arXiv:2511.16601 (2025) **[preprint, not peer-reviewed]** | Curvature operator from distance/volume asymptotics |
| *Manifold Curvature from Covariance Analysis*, NSF PAR 10064961 **[technical report, not verified as peer-reviewed]** | Principal curvatures from covariance eigenvalues of local cylindrical neighborhoods |

**Assessment:** the T136 construction — linear functionals `Ric_ij M^ij(T_a)/|T_a|` from several tetrahedra — has no directly equivalent published formulation found in this review. Nearby external work reconstructs scalars/operators or coarse curvature, not the Ricci tensor from arbitrary tetrahedral volume moments. **T136 novelty claim: plausible but not exhaustively verified** — a dedicated MathSciNet/SciFinder search on "Ricci tensor reconstruction volume moments" is recommended before claiming priority. The volume-density expansion itself is standard and T136 already marks it as non-new.

## 6. Applications to blockchain transaction networks and anomaly detection

| Source | Mathematical object |
|---|---|
| *Hodge Decomposition of the Remittance Network on the XRP Ledger in the Price Hike of January 2018*, JPS Conf. Proc. **40**, 011004 (2025). DOI `10.7566/jpscp.40.011004` | Hodge decomposition of a crypto remittance network: separates "potential flow" from "loop flow"; increased loop flow during the price peak interpreted as possible anomaly (money laundering/arbitrage) |
| *Anomaly detection and facilitation AI for decentralized autonomous organizations for secure crypto-asset transactions*, Cybersecurity (Springer), DOI `10.1007/s00146-024-02166-w` | Hodge loop component among aggregated anomaly indicators (cluster coefficient, entropy, motifs, graph Laplacian, persistent homology) via a Boltzmann machine |
| *A topological approach for capturing high-order interactions in graph data with applications to anomaly detection in time-varying cryptocurrency transaction graphs*, FODS (2024). DOI `10.3934/fods.2024024` | Hodge/higher-order complexes on Ethereum transaction hypergraphs |
| *Topological Anomaly Detection in Dynamic Multilayer Blockchain Networks*, arXiv:2106.01806 (2021) **[preprint]** | Clique persistent homology on multilayer Ethereum/Ripple networks |
| M. Blaschka, *Spectral Analysis of Financial Crime Patterns in Transaction Networks*, M.Sc. thesis, FernUniversität Hagen **[thesis, not peer-reviewed]** | β₁ and persistent homology as features on financial transaction networks |

**Critical relevance for novelty:** Hodge decomposition on transaction flows **already exists** (XRP ledger, DAO anomaly detection, FODS 2024). What was **not found** in the literature: use of **cell complexes with filled 2-cells** to kill harmonic modes (β₁: 1→0) as an analysis mechanism — prior work almost always uses the bare graph, where the harmonic space is the cycle space. The potential novelty is the **graph → cell-complex step**, with 2-cells interpreted as cycle closures (e.g., four transactions forming A→B→C→D→A).

## Explicit distinctions to preserve

1. **Hodge Laplacian (Δk)** — spectral operator on cochains; depends on the inner-product choice; algebraic-combinatorial object.
2. **Graph curvature (Ollivier/Forman)** — local scalar function on vertices/edges; not a spectrum, not a tensor.
3. **Metric Ricci (T136)** — tensor on a Riemannian manifold; requires metric data (geodesic volumes).
4. **Connection/holonomy curvature** — gauge-theoretic; repo items T157–T158.

The filled square has B1@B2 = 0, Δ1 positive definite, Betti (1,0,0): consistent with a contractible disk. **No reference in this review implies blockchain security properties** — all are spectral/geometric analysis tools.

## Are square faces meaningful 2-cells for transaction-flow analysis?

**Partially supported, with a caveat:** mathematically legitimate (standard CW complex; Forman curvature applies); for transaction data a semantics is needed — which four arcs "close" a face. Existing literature does not do this; the closest prior art is loop-flow analysis via graph Hodge (XRP ledger, Jiang–Lim–Yao–Ye). Any novelty claim should cite Jiang–Lim–Yao–Ye (2011), Lim (2020), the XRP-ledger Hodge study (2025), and FODS (2024) as the immediate prior work.

## Unverified or partially verified citations

- arXiv:2106.01806 — preprint, authors not confirmed here.
- arXiv:2511.16601 — recent preprint, not peer-reviewed.
- NSF PAR 10064961 — technical report.
- FernUniversität Hagen M.Sc. thesis — thesis, not peer-reviewed.
- Horak–Jost (2013) — existence and DOI verified; full text not re-read.

All other citations were verified via DOI/publisher pages.
