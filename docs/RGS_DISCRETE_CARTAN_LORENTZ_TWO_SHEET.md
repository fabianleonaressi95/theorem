# Discrete Cartan, Lorentzian spinors and PSU–Anti-Twin two-sheet connection

**Status:** finite kinematic audit with explicit independent coframe and connection data.
**Not claimed:** a continuum Einstein–Cartan solution, a physical wormhole, a derived cut-and-project spacetime, or a validated PSU/Anti-Twin matter model.

## 1. Lorentzian spin group from SL(2,C)

Represent a Minkowski vector \(x=(t,x,y,z)\) by a Hermitian matrix
\[
X=x^0 I+x^1\sigma_1+x^2\sigma_2+x^3\sigma_3
=\begin{pmatrix}t+z&x-iy\\x+iy&t-z\end{pmatrix}.
\]
Its determinant is
\[
\det X=t^2-x^2-y^2-z^2.
\]
This spinor section uses signature \\( (+---) \\). The quaternionic tetrad audit used \\( (-+++) \\); these differ by an overall metric sign, not by the Lorentz group, but the convention must be fixed consistently when coupling the modules.
For \(G\in SL(2,\mathbb C)\), the action
\[
X\longmapsto X'=GXG^\dagger
\]
preserves this determinant and therefore induces a proper orthochronous Lorentz transformation. The audit checks determinant-one rotations and boosts and invariance of the Minkowski quadratic form.

With \(J_i=-i\sigma_i/2\) and \(K_i=\sigma_i/2\), the code checks
\[
[J_i,J_j]=\epsilon_{ijk}J_k,\qquad
[J_i,K_j]=\epsilon_{ijk}K_k,\qquad
[K_i,K_j]=-\epsilon_{ijk}J_k.
\]
This is the Lorentz Lie algebra in its two-component spinor representation. Unit quaternions cover the spatial rotation subgroup; boosts require the noncompact extension to \(SL(2,\mathbb C)\).

## 2. Q6 link connection and curvature

The six-cube has 64 vertices, 192 unoriented edges and 240 square faces. Each positively oriented edge in coordinate direction \(b\) receives a link \(G_b\in SL(2,\mathbb C)\); the reverse edge carries \(G_b^{-1}\). The present links are deliberately chosen non-commuting boosts, independently of the coframe.

For a face \(f=(v_0,v_1,v_2,v_3)\), its spin holonomy is
\[
H_f=G_{v_0v_1}G_{v_1v_2}G_{v_2v_3}G_{v_3v_0}.
\]
The audit checks \(\det H_f=1\) and detects non-identity holonomy. This is a finite curvature diagnostic, not yet a full discretization of the curvature 2-form with convergence control.

## 3. Independent coframe and discrete torsion diagnostic

A toy vertex potential \(\Phi:Q_6\to\mathbb R^{1,3}\) is used only to define an exact edge coframe:
\[
E_{uv}=\Phi(v)-\Phi(u).
\]
The six-to-four map in the script is an explicit illustrative linear map, **not** the sought physical cut-and-project construction.

Transport each edge coframe to the first face frame with the accumulated spin link:
\[
\mathcal T_f=
E_{01}
+G_{01}\triangleright E_{12}
+(G_{01}G_{12})\triangleright E_{23}
+(G_{01}G_{12}G_{23})\triangleright E_{30},
\]
where \(G\triangleright X=GXG^\dagger\). With identity connection, the exact coframe closes around every square and \(\mathcal T_f=0\). With the independently specified non-flat connection, the transported closure generally fails; the audit detects nonzero \(\mathcal T_f\).

This is a discrete **torsion diagnostic** based on transported coframe closure. It should not be advertised as the unique DEC/FEEC torsion operator until the primal/dual cell pairing, representation conventions, covariance and continuum limit are fixed. Crucially, no Levi-Civita connection is imposed: coframe and connection are separate inputs.

## 4. Two-sheet PSU–Anti-Twin connection

Use a spinor space \(\mathbb C^2_{\rm spin}\) and a sheet space \(\mathbb C^2_{\rm sheet}\). The exchange operator is
\[
S=\sigma_x\otimes I_2,\qquad S^2=I.
\]
The finite connection ansatz is
\[
\mathbb A=
I_{\rm sheet}\otimes A_{\rm spin}
+\kappa\,\sigma_x\otimes I_2
+\delta\,\sigma_z\otimes I_2.
\]
Here \(\kappa\) is an off-diagonal sheet-mixing parameter; \(\delta\) is a sheet-asymmetry parameter. The audit verifies:
- \([\mathbb A,S]=0\) for the exchange-symmetric case \(\delta=0\);
- nonzero \(\delta\) breaks exchange symmetry;
- \(\kappa\) appears in off-diagonal sheet blocks.

This is an operator-level two-sheet ansatz. Interpreting \(\kappa\) as a physical PSU–Anti-Twin interaction requires a dynamical action and observable consequences; the labels do not establish that interpretation.

## 5. Reproduction

    python audits/rgs_cartan_lorentz_two_sheet.py

The GitHub Actions workflow runs this audit together with the existing Q6, Bagua/Clifford, gauge-generator and quaternionic-tetrad checks.

## 6. Epistemic register

| Statement | Status |
|---|---|
| \(SL(2,\mathbb C)\) action preserves the Minkowski determinant | EXACT identity; finite tests |
| Lorentz Lie algebra commutators in the spinor representation | EXACT identity; finite tests |
| Q6 link holonomies lie in \(SL(2,\mathbb C)\) | EXACT construction |
| Independent connection yields nontrivial face holonomy | NUMERICALLY VERIFIED for the specified toy links |
| Exact edge coframe closes with trivial connection | EXACT for the defined vertex potential |
| Transported closure defines a useful discrete torsion diagnostic | CANDIDATE discretization |
| Two-sheet exchange and mixing algebra | EXACT finite-dimensional construction |
| \(\kappa\) is a physical PSU–Anti-Twin coupling | HYPOTHESIS |
| Lorentz-covariant discrete Cartan action and field equations | OPEN |
| Six-to-four physical cut-and-project and continuum limit | OPEN |
| Wormhole throat, regularity, traversability and energy conditions | OPEN |


## 7. Automated result

GitHub Actions run [47102420197](https://github.com/fabianleonaressi95/theorem/actions/runs/47102420197) completed successfully on the branch head for the Q6 double-cover, Bagua/Clifford, gauge/quaternionic-tetrad, and Lorentzian Cartan/two-sheet audit scripts. The Lorentz Lie-algebra commutator test was corrected to sum over the structure constants before this successful run.
