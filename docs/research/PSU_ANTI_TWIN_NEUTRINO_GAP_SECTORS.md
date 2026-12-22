# PSU–Anti-Twin neutrino sector: GAP left/right representation bridge

**Status: CONDITIONAL RESEARCH EXTENSION.** This note integrates the recorded Q6/GAP representation results into a proposed PSU–Anti-Twin neutrino sector. It does not claim a new neutrino interaction, a second physical sheet, or a measured departure from PMNS oscillations.

## 1. The GAP result we must preserve exactly

The audited finite group is
\[
G=GL(3,2)_L\times GL(3,2)_R,
\qquad |G|=168^2=28224,
\]
acting on
\[
X=\mathbb F_2^3\times\mathbb F_2^3,
\qquad |X|=64.
\]
The four product orbits have sizes \(1,7,7,49\). For the permutation module
\(R=\mathbb F_2[X]\), the recorded quotient by the four-dimensional
orbit-constant submodule has dimension 60.

The user-run GAP/MeatAxe record gives the composition-factor profile
\[
60=8\cdot3+4\cdot9.
\]
The eight absolutely irreducible 3-dimensional factors fall into four
isomorphism classes, each with multiplicity two:
\[
T_L,\quad T_L^*,\quad T_R,\quad T_R^*.
\]
Here \(T_L,T_L^*\) are natural/contragredient modules for the left
\(GL(3,2)\) factor (right factor acts trivially), and \(T_R,T_R^*\)
are the corresponding right-factor modules.

The four 9-dimensional factors are pairwise non-isomorphic and absolutely
irreducible in the recorded GAP run. Separately, the 36-dimensional
indecomposable component has a recorded full-rank intertwiner with
\(U_L\boxtimes U_R\), where \(U_L,U_R\) are the specified 6-dimensional
left-supported and right-supported modules:
\[
W_{36}\cong U_L\boxtimes U_R.
\]
The archived 36-by-36 matrix and its hash are documented in
\texttt{research/q6_representation_audit/README.md}.

**Important representation-theory qualification:** the 60-dimensional
quotient is not thereby proved semisimple. The displayed profile is a
composition-factor profile, not a direct-sum decomposition. The GAP
computations were user-run; the complete original construction transcript
is not yet a standalone replay in the current tree.

## 2. Correct interpretation of “left/right” and “3 and 2”

There are two distinct binary/ternary structures which must not be conflated.

1. **GAP left/right:** two group factors, each based on a 3-dimensional
   vector space over \(\mathbb F_2\). Their simple 3-dimensional
   modules are \(T_L,T_L^*,T_R,T_R^*\).
2. **PSU–Anti-Twin sheets:** a separate two-state geometric label
   \(S=\mathbb C^2\), with basis \(|+\rangle,|-\rangle\).

Thus the GAP audit does **not** report a 3-dimensional left module and a
2-dimensional right module. The factor “2” in the proposed physical
bookkeeping comes from the two PSU/Anti-Twin sheets, not from a
2-dimensional irreducible representation found in this GAP audit.

The product \(3\times2=6\) is therefore a candidate physical
flavour-by-sheet bookkeeping space, not an identification already proved
by GAP:
\[
\mathcal H_{\rm flavour,sheet}
=\mathbb C^3_{\rm flavour}\otimes\mathbb C^2_{\rm sheet}.
\]
The PMNS flavour space is a complex Hilbert space. The GAP modules above
are over \(\mathbb F_2\); their matrices cannot simply be re-labelled as
complex unitary PMNS matrices. A characteristic-zero/unitary lift and an
intertwining map are required before they can act on physical neutrino
amplitudes.

## 3. Candidate state space

For the neutrino propagation problem use
\[
\mathcal H_{\rm cand}
=\mathbb C^3_{\rm flavour}
 \otimes\mathbb C^2_{\rm sheet}
 \otimes\mathbb C^{64}_{Q6},
\qquad \dim_\mathbb C\mathcal H_{\rm cand}=384.
\]
This is an auxiliary model space. The factor 64 labels the Q6
configuration basis; it does not assert 64 neutrino flavours or 64
experimentally observed internal states.

Let \(P_A|v\rangle=|63-v\rangle\) be the Q6 antipodal permutation and
let \(\tau_x\) exchange the two sheet labels. Then
\[
\mathsf{AT}=\tau_x\otimes P_A,
\qquad \mathsf{AT}^2=I.
\]
The PMNS matrix acts only on the physical flavour factor. The GAP
left/right modules are retained as a separate finite-field symmetry
audit and as a guide to constructing candidate sector projectors and
intertwiners; they are not silently identified with PMNS flavour states.

## 4. Standard neutrino limit

In natural units, the vacuum flavour Hamiltonian is
\[
H_{\rm PMNS}(E)=\frac{1}{2E}
U_{\rm PMNS}\,\mathrm{diag}(m_1^2,m_2^2,m_3^2)
U_{\rm PMNS}^{\dagger}.
\]
In matter add the usual charged-current potential
\[
V_{\rm MSW}=\mathrm{diag}(V_{CC},0,0).
\]
The uncoupled baseline on the candidate space is
\[
H_0=(H_{\rm PMNS}+V_{\rm MSW})
\otimes I_2\otimes I_{64}.
\]

A general Hermitian extension can be written
\[
H_{\rm cand}=H_0+H_{\rm sheet}+H_{Q6}+H_{\rm mix},
\]
where each new term must be specified as a Hermitian operator with
dimension of energy. A simple test ansatz is
\[
H_{\rm sheet}=I_3\otimes
(\epsilon_0 I_2+\epsilon_x\tau_x+\epsilon_z\tau_z)
\otimes I_{64},
\]
\[
H_{Q6}=I_3\otimes I_2\otimes\lambda L_{Q6},
\]
with real coefficients in natural units. The mixed term may couple
sheet and Q6 sectors, but must be derived or explicitly declared
phenomenological.

The required standard limit is
\[
\epsilon_0,\epsilon_x,\epsilon_z,\lambda\to0,
\quad H_{\rm mix}\to0
\quad\Longrightarrow\quad H_{\rm cand}=H_0.
\]
Then standard three-flavour PMNS probabilities are recovered exactly.

## 5. Symmetry and transport tests

The candidate Anti-Twin symmetry test is
\[
[H_{\rm cand},\mathsf{AT}]=0.
\]
This is a constraint on the proposed extension, not a consequence of
the GAP decomposition alone. For the Q6 cube graph,
\[
[P_A,L_{Q6}]=0,
\]
because antipodal complementation preserves Hamming adjacency. The
sheet-swap term \(\tau_x\) also commutes with \(\tau_x\otimes P_A\).
A \(\tau_z\) term, by contrast, changes sign under sheet exchange and
must be absent or paired with an Anti-Twin-odd Q6 factor if exact symmetry
is required.

For a separate internal bundle connection \(\mathcal A_\mu\), define
\[
D_\mu=\partial_\mu+\mathcal A_\mu,\qquad
W_\gamma=\mathcal P\exp\left(-\oint_\gamma\mathcal A\right).
\]
This internal connection must remain distinct from the flat
Weitzenböck spin connection in the PSU tetrad. The T243 audit records
reflection face holonomy, so direct identification of the T243
connection with the teleparallel spin connection is obstructed.

The Möbius transport test is to compare the internal holonomy and its
Anti-Twin conjugate, and to establish a continuum refinement map. Neither
continuum convergence nor a physical neutrino coupling is currently
proved.

## 6. Required GAP-to-physics lift

Before using the GAP sectors in a physical Hamiltonian, provide:

1. pinned generator matrices and the exact field/representation conventions;
2. a characteristic-zero (preferably unitary) representation or a
   precisely defined integral lift of the relevant left/right action;
3. an explicit intertwiner connecting that lift to the proposed
   flavour/sheet/Q6 space;
4. Hermiticity, positivity/unitarity and Anti-Twin equivariance checks;
5. a derivation from a PSU–Anti-Twin action, or a clearly labelled
   phenomenological effective operator.

The four 3-dimensional composition-factor classes can guide the choice
of left/right and natural/dual channels. Their multiplicity two does
not by itself prove that the two copies are the PSU and Anti-Twin sheets.
Likewise, the 9-dimensional factors and the 36-dimensional tensor
intertwiner are representation-theoretic data, not neutrino species.

## 7. Falsifiability and comparison

The extension is physically meaningful only if it yields a distinct,
quantitative prediction, for example a constrained energy/baseline
dependence in flavour or sheet-sensitive transition probabilities.
It must preserve total probability and respect the relativistic causal
bound. Neutrinos have nonzero mass and therefore do not propagate
exactly at \(c\).

For any proposed parameter set:
- verify \(H_{\rm cand}=H_{\rm cand}^\dagger\);
- verify unitary evolution \(S(L)=e^{-iH_{\rm cand}L}\);
- compute all flavour transition probabilities and check their sum;
- compare the zero-coupling limit with standard PMNS;
- fit or bound the new parameters against JUNO, IceCube and other
  relevant oscillation data before claiming evidence.

No numerical fit or experimental signal is claimed in this note.

## 8. Epistemic register

| Claim | Status |
|---|---|
| Q6 product action, orbit sizes 1, 7, 7, 49 | EXACT COMPUTATIONAL OBSERVATION |
| GAP composition-factor profile \(3^8+9^4\) and four 3D isomorphism classes | EXACT COMPUTATIONAL OBSERVATION (user-run GAP/MeatAxe) |
| 36D tensor-product intertwiner | EXACT COMPUTATIONAL OBSERVATION; archived matrix |
| Two-sheet Anti-Twin permutation \(\tau_x\otimes P_A\) | DEFINITION / MODEL ANSATZ |
| 384-dimensional auxiliary neutrino space | DEFINITION / MODEL ANSATZ |
| Characteristic-zero lift of GAP modules into physical neutrino space | OPEN |
| PSU-derived neutrino action and nonzero inter-sheet coupling | OPEN |
| New neutrino/time prediction | OPEN |
| Standard PMNS recovery at zero new coupling | EXACT ALGEBRAIC LIMIT of the stated ansatz |

## 9. Source records

- `research/q6_representation_audit/01_permutation_module_quotient.md`
- `research/q6_representation_audit/README.md`
- `docs/research/T243_PSU_ANTI_TWIN_DISCRETE_CONTINUUM_BRIDGE.md`

This extension is intentionally additive: it does not rewrite or upgrade
the epistemic status of the existing Q6, T243, PSU tetrad, or Frolov
matching results.
