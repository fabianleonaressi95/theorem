# T352 — Explicit integral section for the maximal D12 reflection subgroup

T351 gives an exhaustive exact classification: among nontrivial subgroups,
the unique feasible conjugacy class has order two and is represented by
\(s(k)=-k+1\pmod {12}\). T352 constructs an actual integral right inverse
for that subgroup, rather than reporting feasibility alone.

The construction starts from the exact parametrization
\[
R=R_0+KC,\qquad C\in\mathbb Z^{6\times9},
\]
where \(P R_0=I_9\) and \(P K=0\). The single reflection generator
produces an integer system \(Mx=b\) in 54 unknowns. A transformation-bearing
Smith decomposition \(D=UMV\) is used to solve the system over the integers.
The script then reconstructs \(R\) and checks directly:

- every entry of \(R\) is integral;
- \(P R=I_9\), so \(R\) is a genuine section;
- the full generator intertwining equations hold exactly, via \(Mx=b\).

The resulting 15x9 matrix is printed as an explicit reproducible witness.
No rational solution is substituted for an integral one.

Labels: **EXACT_CERTIFICATE** only when the Smith solve and all direct
integer identities pass. No Lean changes. No merge is performed.
