# HEUREKA M_T singular endpoint: labelled-limit Jacobian audit

**Date:** 5 December 2026  
**Status:** endpoint construction and rank audit implemented; CI result pending. The target is the labelled one-sided limiting mechanism, not a mechanically welded endpoint.

## Why a separate endpoint model is required

The interior reconstruction deliberately requires \(0<\lambda<1/2\). At \(\lambda=1/2\), the two complementary panels on each tetrahedron face coincide geometrically. The interior incidence map therefore ceases to be two-to-one: each of the six tetrahedron-edge midpoints has four panel incidences, rather than one pair.

The endpoint script constructs the one-sided labelled limit. It retains all eight panel labels, even though there are only four distinct panel geometries, and pairs panels across each tetrahedron edge by continuation from \(\lambda<1/2\):
\[
(A,0)\leftrightarrow(B,1),\qquad
(A,1)\leftrightarrow(B,0).
\]
Thus the twelve labelled revolute joints collapse onto six geometric points, with two distinct labelled joints at each point. This is the limit of the interior pairing, not an arbitrary re-pairing.

## Jacobian calculation

The script assembles the same 20-body, 24-revolute-joint model and the \(120\times120\) scalar constraint Jacobian \(J_{\rm end}\). The six global rigid motions are removed using a complete QR factorization of \(G\):
\[
G\in\mathbb R^{120\times6},\qquad
Z\in\mathbb R^{120\times114},\qquad
J_{\rm red}=J_{\rm end}Z.
\]
The reported internal nullity is \(114-\operatorname{rank}(J_{\rm red})\), with the same scale-aware SVD tolerance as the interior audit.

## Interpretation boundary

This rank belongs to the **labelled one-sided limit**. At the endpoint, pairs of panels occupy identical geometric triangles. A physical realization might preserve them as distinct coincident rigid bodies, impose a weld/identification, or introduce contact/compliance. Those are different constraint models and can have different ranks. Consequently, this calculation does not silently identify coincident panels and does not claim the welded endpoint has the same mobility.

The endpoint audit is not a finite-configuration continuation proof, not CAD validation, and not a curvature calculation. It answers the narrower question: what rank does the interior-labelled revolute constraint system approach when its endpoint geometry and its joint pairing are continued without changing labels?

Reproduce:
\`\`\`bash
python scripts/audit_vesica_jitterbug_mt_endpoint_rank.py
python -m unittest tests.test_vesica_jitterbug_mt_endpoint_rank -v
\`\`\`
