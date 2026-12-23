# T349 — Generator-reduced exact integer feasibility for a D12-equivariant section

T348 expresses every integral right inverse of the surjective pairing
\(P:\mathbb Z^{15}\to\mathbb Z^9\) as
\[
R=R_0+KC,\qquad C\in\mathbb Z^{6\times9},
\]
so the unknown integer data have 54 coordinates. Its full-group system has
\(24\cdot15\cdot9=3240\) scalar equivariance equations.

T349 uses the presentation of the dihedral group of order 24:
\[
D_{12}=\langle r,s\mid r^{12}=s^2=1,\ srs=r^{-1}\rangle.
\]
The actual simplicial permutations are identified by their action on the
12-cycle. The audit checks the three presentation relations directly and
selects \(r=(+1,1)\), \(s=(-1,0)\). T347 has already checked the induced
integral actions and pairing equivariance for all 24 group elements.

For group representations, a linear map intertwines the whole group iff it
intertwines a generating set. Thus the two generator conditions are
equivalent to all 24 conditions; this is not a rational row-space
approximation. The exact integer system has
\(2\cdot15\cdot9=270\) equations in the same 54 integer unknowns.

Feasibility is decided by exact column-Hermite-normal-form lattice
membership: \(b\in\operatorname{im}_{\mathbb Z}(M)\) iff the canonical
column-HNF of \(M\) equals that of \([M\mid b]\). The audit reports the
computed outcome; the existence/nonexistence conclusion is not inferred from
the Reynolds denominator or a rational rank test.

Labels: **EXACT_CERTIFICATE** for the generator reduction and the integer
lattice decision. No Lean changes. No merge is performed by this workflow.
