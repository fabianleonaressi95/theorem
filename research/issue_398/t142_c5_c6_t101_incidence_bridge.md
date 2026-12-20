# T142–C5–T101 incidence bridge

**Status:** exact finite incidence construction for a declared angular registration; geometric identification with a physical Vesica/Jessen section remains OPEN.

## 1. Three distinct sets

Keep the cardinalities separate:

- pentagon vertices: \(P=\mathbb Z/5\mathbb Z\);
- Vesica/hexagon phase nodes: \(H=\mathbb Z/6\mathbb Z\);
- Jitterbug panels: \(B=\mathbb Z/8\mathbb Z\).

T142 labels the six phase nodes by
\[
L_H=(1,3,2,6,4,5),
\]
in cyclic order. T101 labels the eight panels by their three-bit words (equivalently integers 0,…,7). The T142 six-cycle uses six of those eight labels and omits the antipodal pair 000 and 111.

The map from phase position to T101 panel label is therefore the exact partial-label correspondence
\[
h_k\longmapsto L_H[k],
\]
not a bijection from all five pentagon vertices or all eight panels.

## 2. Registered angular incidence

Choose a common circle of radius R. Put hexagon phase nodes at
\[
\alpha_k=2\pi k/6
\]
and pentagon vertices at
\[
\beta_j=\delta+2\pi j/5.
\]
The registration offset \(\delta\) is an explicit parameter. For each pentagon vertex, locate the unique positively oriented hexagon arc
\([\alpha_k,\alpha_{k+1})\) containing it (indices mod 6). Define the incidence
\[
M_{j,k}=1
\quad\Longleftrightarrow\quad
\beta_j\in[\alpha_k,\alpha_{k+1})\pmod{2\pi}.
\]
This is a vertex-to-arc incidence matrix (5×6), not a vertex-to-vertex identification. It is well-defined when no pentagon vertex lies exactly on a hexagon node. At a boundary registration, report the tie instead of silently choosing a side.

For the reproducible illustrative registration \(\delta=6^\circ\), the five pentagon vertices fall in hexagon arcs with indices
\[
(0,1,2,3,4).
\]
Thus
\[
M_{6^\circ}=
\begin{pmatrix}
1&0&0&0&0&0\\
0&1&0&0&0&0\\
0&0&1&0&0&0\\
0&0&0&1&0&0\\
0&0&0&0&1&0
\end{pmatrix}.
\]
Each row has one incident hexagon arc. The sixth hexagon arc is unhit in this particular registration. This is not a defect: it records the 5-versus-6 mismatch rather than hiding it.

For any other offset, recompute M. As \(\delta\) varies, the incidence changes only when a pentagon vertex crosses a hexagon node. The transition offsets are exactly
\[
\delta+72^\circ j=60^\circ k\pmod{360^\circ}.
\]
These are the walls of the registration parameter space.

## 3. Lift incidence to the eight T101 panels

Use the T142 label sequence as the panel labels for the six active nodes:
\[
(1,3,2,6,4,5).
\]
The two omitted T101 panels are 0 and 7 (binary 000 and 111). Thus each row of M can be lifted to a row on eight panel columns by placing its single 1 in the column indexed by the corresponding T142 label. The columns 0 and 7 remain zero in this six-state restriction.

For \(\delta=6^\circ\), the active panel-label incidence is therefore
\[
M^{(8)}=
\begin{pmatrix}
0&1&0&0&0&0&0&0\\
0&0&0&1&0&0&0&0\\
0&0&1&0&0&0&0&0\\
0&0&0&0&0&0&1&0\\
0&0&0&0&1&0&0&0
\end{pmatrix},
\]
where columns are ordered by panel labels 0,…,7. This records the five pentagon-to-arc incidences through the six-state T142 restriction. It does not claim the pentagon vertices are Jitterbug panels.

## 4. What this does and does not establish

**Established by construction:**
- a parameterized, reproducible incidence relation C5 vertices → C6 arcs;
- a declared lift from the six C6 nodes to six of the eight T101 panel labels;
- the two omitted panels remain explicit;
- the registration dependence and its boundary/tie set are computable.

**Not established:**
- that the physical Vesica has the chosen common-circle registration;
- that these five incidences preserve Jessen edge lengths or face incidence;
- that the C5 is a section of the Jessen icosahedron;
- that the five-to-six-to-eight relation is mechanically realized along the Gray/Stachel path.

## 5. Jessen test still required

For a concrete Jessen coordinate model, choose a plane or projection explicitly and compute its 12 projected vertices, 30 projected edge segments, and 20 face incidences. Then compare the projected pentagonal/circular chord data against the registered matrix above. The comparison must preserve one common similarity scale and declared orientation. A match for one projection is a specific theorem/certificate; it is not a universal equivalence.

## 6. Reproduction

\`\`\`bash
python -m unittest tests.test_issue398_c5_c6_t101_incidence -v
\`\`\`

The regression test checks the declared angular registration, matrix dimensions, row sums, panel-label lift, and registration-wall detection. It does not certify a physical mechanism.
