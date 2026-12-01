# Vesica chord boundary to K7 glue: superseded map

The earlier version of this note described only an abstract isomorphism
between two cyclic groups of order three. That is mathematically valid but
does not by itself construct the map from the chord quotient to the trace
lattice glue.

The stronger construction is now given in
[VESICA_BOUNDARY_TO_K7_GLUE_NATURAL_MAP.md](VESICA_BOUNDARY_TO_K7_GLUE_NATURAL_MAP.md).

The new construction inserts the integral Eisenstein plane
\(E=\langle e_1,e_2\rangle\) and the explicit multiplication operator
\[
P_\pi=2R_E-I=
\begin{pmatrix}-1&2\\-2&1\end{pmatrix},
\qquad \det P_\pi=3.
\]
It constructs the map
\[
E/P_\pi E\longrightarrow A(E),\qquad
[x]\longmapsto[P_\pi^{-1}x],
\]
then lifts the resulting class through the actual discriminant glue graph
\(H\subset A(C)\oplus A(E)\). This yields the glue generator
\(h=[st]\) from the oriented Eisenstein frame
\(\rho(1)=e_1,\ \rho(\omega)=-e_1-e_2\).

The map is canonical relative to that explicitly marked integral
\(C_6\)-frame; no frame-free canonical identification is claimed. It is
not a norm-preserving map from the chord vector to \(st\), and it is not
an isometry of the full rank-six lattices.

Exact rational/integer assertions are in
[audits/vesica_boundary_to_kappa7_glue.py](../audits/vesica_boundary_to_kappa7_glue.py).
