# Calibration-driven physical embedding of Q6 into R3

**Status:** parameter-estimation and geometry-validation layer; no universal or isometric Q6 embedding is claimed.

## Calibration model

A Q6 vertex is a binary vector \(x\in\{0,1\}^6\). The physical map is an affine model
\[
r(x)=o+Px,\qquad P\in\mathbb R^{3\times6},\quad o\in\mathbb R^3.
\]
The six columns of \(P\) are the measured 3-D displacement vectors associated with the six Q6 coordinate directions. They are estimated from anchor pairs \((x_a,r_a)\) by unregularized least squares:
\[
\begin{bmatrix}1&x_1^T\\ \vdots&\vdots\\1&x_n^T\end{bmatrix}
\begin{bmatrix}o^T\\P^T\end{bmatrix}
\simeq
\begin{bmatrix}r_1^T\\ \vdots\\r_n^T\end{bmatrix}.
\]
The design matrix must have rank 7. Thus at least seven affinely independent binary anchor vertices are required. The implementation reports its condition number and per-anchor residuals rather than silently filling missing directions with guessed values.

## Geometry audit

The fitted map is applied to all 64 vertices. It then audits all 192 graph edges and all 240 coordinate square faces:
\[
\ell_{(x,i)}=\|P e_i\|,\qquad
A_{ij}=P e_i\times P e_j.
\]
Distinct vertex collisions, collapsed edges, and collapsed square faces are rejected. The output reports minimum vertex separation, edge-length range, face-area range, and the rank of \(P\).

The map \(P:\mathbb R^6\to\mathbb R^3\) cannot be injective as a linear map on the whole six-dimensional space. The audit therefore makes only finite-set statements about the 64 Q6 vertices and its specified cells; it does not call the map an embedding in the strict topological/isometric sense.

## Coupling to the physical-route solver

A winding path is first validated as a closed cycle in the actual Q6 graph. Its ordered vertices are mapped to measured 3-D coordinates, giving a closed polygonal conductor centreline. That route, with its graph-cycle closing segment, is passed to the already audited physical-route solver for uniform-field flux, DC resistance, softened-filament self/mutual inductance, clearance, and phasor current.

This gives a reproducible chain:
\[
\text{measured Q6 anchors}\to(o,P)\to 64\text{ projected vertices}
\to\text{validated Q6 cycle}\to\text{3-D conductor route}\to(R,L,\Phi,I).
\]

## Validation and limitations

Tests recover a known affine map from seven independent anchors, reject underdetermined/dependent anchors, inspect all Q6 vertices/edges/faces, reject a collapsed face, verify the mapped coordinates of a square cycle, and run that cycle through the physical-route AC solver.

The model is affine and calibrated only to supplied data. It does not derive the anchor positions from first principles, preserve all six-dimensional distances, guarantee non-intersection of every possible winding arrangement, or determine a unique physical apparatus. A finite wire-radius clearance audit remains in the downstream route solver. The field is uniform, resistance is DC, and inductance remains a softened-filament approximation. Multi-turn winding design, insulation, terminals, skin/proximity effects, and experimental calibration of electromagnetic parameters remain open.
