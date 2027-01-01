# GEOM-NARESSI-06E — Möbiusons, Majorana, Q6 and the Spin^c intertwiner

**Role:** synthesis dossier across the existing Naressi geometry and Q6/Majorana work.  
**No new physical identification is assumed.** This dossier records exact algebraic bridges, their limits, and the next intertwiner that must be constructed.

## 1. Repository map and verified status

The following work is related but not interchangeable:

| Work | Current repository status | What it establishes |
|---|---|---|
| PR #2028, GEOM-NARESSI-06 | OPEN, draft, unmerged | Fixed projective conic; sphere/toroid transition; orientation and boundary-chirotope analysis |
| PR #2012, Dossier 22 | CLOSED, merged | Exact six-Majorana Fock realization, 15 bivectors, second-quantized su(3), RGB/Möbiuson distinctions |
| PR #2011, Q6 Majorana Clifford audit | OPEN, draft, unmerged | Six-generator Clifford frames; Q6-to-CSS Pauli transport; parity-fixed rank-two logical fibres |
| PR #2013, SU(3) logical fibre | OPEN, draft, unmerged | SU(3) action and SU(2) subgroup on the Q6 parity-fixed fibres |
| PR #2014, exact Z2 defect transport | OPEN, draft, unmerged | A specific defect complement in cubical Q6 with H1(F2)=F2 and Wilson holonomy -1 |

PR #2012 is merged. PRs #2011, #2013, #2014 and #2028 remain open drafts. No merge is performed by this dossier.

## 2. Three different Z2 structures

Do not identify these three objects merely because each contains a sign.

### 2.1 Nematic director sign

A nematic director is an unoriented line:
\\[
[n]=\{n,-n\}\in\mathbb{RP}^2.
\\]
The double cover \(S^2\to\mathbb{RP}^2\) has deck group \(\mathbb Z_2\), and
\\[
\pi_1(\mathbb{RP}^2)\cong\mathbb Z_2.
\\]
The nontrivial loop lifts to a path whose endpoint is the antipode of its starting point. This is a statement about the tautological real line over the director space and its orientation character.

### 2.2 Discrete defect holonomy on Q6

PR #2014 specifies a 1-cochain \(a\in C^1(K';\mathbb F_2)\) on a particular defect complement. Its exact finite certificate gives:
- 64 vertices, 192 edges and 240 squares in the cubical Q6 2-skeleton;
- one selected negative edge;
- five incident non-flat squares removed, leaving 235 flat squares;
- retained square-boundary rank 128, graph cycle rank 129, hence \(\dim H_1(K';\mathbb F_2)=1\);
- an explicit six-edge generator \(C\) with \(W(C)=(-1)^{\langle a,C\rangle}=-1\);
- a connected 128-vertex double cover.

This proves a nontrivial discrete \(\mathbb Z_2\) local system for that chosen defect. It does **not** prove that the defect is a physical liquid-crystal Möbiuson or that it is canonical/Fano-invariant. The selected edge breaks most of the Q6 symmetry.

### 2.3 Majorana parity and Pin lift

Six Majorana generators obey
\\[
\{\gamma_i,\gamma_j\}=2\delta_{ij}I,
\\]
and their 15 even bilinears span \(\mathfrak{so}(6)\). The total fermion parity is, up to the fixed convention for ordering and phase, the product of all six generators. Every even Clifford element preserves parity; every odd Majorana generator reverses it.

Therefore a reflection lift represented by one unit Majorana is an **odd Pin operation**. It can implement a reflection on the six-dimensional vector representation, but it maps the even- and odd-parity spinor sectors into one another. It cannot by itself be a unitary holonomy acting internally on a fixed-parity logical fibre.

This is the first concrete obstruction in the proposed Möbius–Majorana bridge.

## 3. Exact Pin/Spin distinction

Let \(r=\gamma_1\), with \(r^2=1\). Its twisted-adjoint action on vectors is
\\[
v\longmapsto -rvr^{-1}.
\\]
In the orthonormal Majorana basis it changes the sign of \(\gamma_1\) and fixes \(\gamma_2,\ldots,\gamma_6\): an orthogonal reflection. On bivectors,
\\[
\gamma_i\gamma_j\longmapsto s_i s_j\gamma_i\gamma_j,
\qquad s_1=-1,\quad s_2=\cdots=s_6=+1.
\\]
Thus exactly the five bivectors containing index 1 change sign; the other ten are fixed.

However, \(r\) is odd and anticommutes with total fermion parity. Consequently:
- the induced automorphism of the even bivector algebra is well-defined;
- the corresponding operator on the full spinor/Fock space exchanges parity sectors;
- its restriction to a fixed-parity subspace is not an endomorphism.

An even lift can be made from two unit vectors, for example \(g=\gamma_1\gamma_2\). It preserves fermion parity, but
\\[
g^2=-1.
\\]
Its adjoint action on bivectors may have order two while its spinor action has order four. The central minus sign is invisible in the adjoint/vector-bivector action but acts as \(-I\) on spinors. This is the familiar double-cover distinction between orthogonal transport and spinorial transport.

**Consequence:** a \(\mathbb Z_2\) holonomy on director/edge data does not uniquely determine the spinorial holonomy. One must specify whether the lift is Pin-odd, Spin-even with a central phase, or a representation on an additional doubled fibre.

## 4. The Q6 logical fibre already constructed

PR #2011 gives an explicit parity-fixed construction on the Q6 source basis, using the coordinate splitting \((x_1,x_2,x_3,x_4,x_5,x_0)\). On the fixed total-parity subspace:
- there are 16 rank-two sectors labelled by \((x_1,x_2,x_3,x_4)\);
- the four-Majorana block \((\gamma_3,\gamma_4,\gamma_5,\gamma_6)\) defines a Pauli pair
\\[
X_M=i\gamma_4\gamma_5=-X_5X_0,\qquad
Z_M=i\gamma_5\gamma_6=-Z_0;
\\]
- these are even bilinears, anticommute with one another, square to identity, and preserve total parity and the four sector labels;
- their CSS images under the explicit (noncanonical) Q6-to-CSS isometry are \(X_M=-E_5X_L\) and \(Z_M=-Z_L\).

This is a rank-two logical fibre inside the syndrome-sector image. It is **not** a second protected logical qubit of the full \([[192,1,6]]\) CSS code. The construction also does not supply a Hamiltonian, a gap, localized zero modes, braiding, or topological protection.

PR #2013 further establishes, on the stated fibres:
- for \(x_4=0\), the subgroup \(SU(2)_{23}\) acts as the defining doublet, with \(X_M=-2T_{23,x}\), \(Z_M=-2T_{23,z}\);
- for \(x_4=1\), the two states are distinct singlets and this subgroup acts trivially;
- full \(SU(3)\) preserves parity and spectator labels \(x_1,x_2,x_3\), but mixes the \(x_4\) fibres. It is therefore not a gate confined to a single fixed Q6 logical fibre.

## 5. What the merged SU(3)/bivector dossier actually proves

The merged PR #2012 constructs three fermionic modes from six Majoranas and the eight second-quantized Gell-Mann generators
\\[
T_A=\frac12\sum_{a,b=1}^3 c_a^\dagger(\lambda_A)_{ab}c_b.
\\]
It establishes the exact Fock decomposition
\\[
\mathcal F=\mathbf1\oplus\mathbf3\oplus\overline{\mathbf3}\oplus\mathbf1,
\\]
with number sectors of dimensions \((1,3,3,1)\). Fermion parity groups them as
\\[
\mathcal F_{\rm even}=\mathbf1\oplus\overline{\mathbf3},
\qquad
\mathcal F_{\rm odd}=\mathbf3\oplus\mathbf1.
\\]
Parity alone does not distinguish \(\mathbf3\) from \(\overline{\mathbf3}\); particle number does.

The merged toy test also verifies the 15 independent Hermitian bivectors, a 15-dimensional operator basis consisting of \(8+1+3+3\) (SU(3), centred U(1), pair creation and pair annihilation), a gauge-invariant \(\mathbb Z_2\) cycle sign, and the Pin twisted-adjoint reflection law. It explicitly labels the transport as a toy model, not a physical Möbiuson model.

## 6. The actual missing intertwiner

The desired bridge is not a verbal identification. It is a commuting diagram of representations. Let \(\rho_D\) be the \(\mathbb Z_2\) representation on the defect local system, \(\rho_{\mathrm{Pin}}\) a chosen Pin/Spin lift on the Majorana module, and \(\rho_L\) the action on the parity-fixed Q6 logical fibre. We need an explicitly constructed map \(J\) satisfying
\\[
J\,\rho_D(1)=\rho_L(1)\,J,
\\]
with the domain, codomain, parity sector, and phases all specified.

The requirements are:
1. **Defect:** choose a canonical defect orbit or prove that the construction is independent of the selected edge; establish compatibility with the required Fano/Q6 symmetry.
2. **Lift:** specify Pin versus Spin, the lift of the generator, its square, and its action on fermion parity.
3. **Logical fibre:** show that the lifted operation preserves a fixed rank-two fibre and compute its exact Pauli action.
4. **CSS transport:** map that action through the existing Q6-to-CSS isometry, retaining all Pauli supports and phases.
5. **DQI:** only after the intertwiner is established, test whether the resulting operation is implemented by the proposed DQI circuit. The numerical factor \(900=60\cdot15\) is a resource-count observation, not a bijection or circuit proof.

## 7. A parity-preserving candidate on the existing logical fibre

The four-Majorana block used in PR #2011 is generated by \((\gamma_3,\gamma_4,\gamma_5,\gamma_6)\), with
\\[
X_M=i\gamma_4\gamma_5,\qquad Z_M=i\gamma_5\gamma_6.
\\]
Its fixed block-parity operator is, in this convention,
\\[
P_4=-\gamma_3\gamma_4\gamma_5\gamma_6.
\\]
Consider the even bivector
\\[
g=\gamma_3\gamma_4,\qquad g^2=-I.
\\]
It commutes with \(P_4\), so unlike a single-Majorana Pin reflection it preserves each parity sector. Its twisted/projective gate representative is
\\[
U_Z=i\gamma_3\gamma_4.
\\]
The exact Clifford identities give
\\[
U_Z X_M U_Z^{-1}=-X_M,\qquad
U_Z Z_M U_Z^{-1}=Z_M.
\\]
Thus its adjoint action on the logical Pauli algebra is exactly that of logical \(Z\).

More strongly, on the \(P_4=+1\) sector,
\\[
i\gamma_3\gamma_4= i\gamma_5\gamma_6=Z_M,
\\]
because \(P_4=+1\) implies \(\gamma_3\gamma_4\) and \(\gamma_5\gamma_6\) have the corresponding equal action. The phase-adjusted representative \(U_Z\) is Hermitian and squares to \(+I\). The Spin element \(g\), however, squares to \(-I\). These statements are compatible: multiplication by the scalar phase \(i\) changes the chosen unitary representative but not its conjugation action on observables.

Geometrically, a director path from \(n\) to \(-n\) can be realized by a rotation through \(\pi\) about an axis perpendicular to \(n\). This is orientation-preserving in the ambient three-space; it is not the same operation as a single hyperplane reflection. Its natural lift is therefore Spin-even, not necessarily Pin-odd. The candidate \(g=\gamma_3\gamma_4\) is a corresponding \(\pi\)-rotation in one Majorana 2-plane.

**Exact verification:** `scripts/audit_geom_naressi_06e_spin_lift.py` checks the four-Majorana Clifford relations, parity, the square of the Spin lift, and its action as logical \(Z\) on the fixed-parity fibre using exact Gaussian-integer matrix entries and the unnormalized projector numerator \(I+P_4\), avoiding floating-point arithmetic.

**What remains OPEN:** the Q6 defect cochain of PR #2014 has not yet been shown to select this 2-plane rotation. The loop Wilson sign \(-1\) is a scalar local-system holonomy; identifying it with the above spinorial rotation requires an explicit representation of the defect loop and a path-dependent lift. The chosen Q6 defect is not yet Fano-canonical.

## 8. Exact Spin^c lift of the certified Q6 defect character

The previous Spin candidate can now be completed at the representation level. The key is to distinguish Spin from Spin^c rather than forcing the order-two defect generator to lift to an order-two element of Spin.

Let
\\[
g=\\gamma_3\\gamma_4\\in\\mathrm{Spin}(6),\\qquad g^2=-1,
\\]
and let
\\[
R=\\operatorname{Ad}_g=\\operatorname{diag}(-1,-1,1,1,1,1)\\in SO(6).
\\]
Thus R is a pi rotation in the (3,4)-plane and has order two. Its Spin lift g has order four.

Recall
\\[
\\mathrm{Spin}^c(6)=
(\\mathrm{Spin}(6)\\times U(1))/\\{(1,1),(-1,-1)\\}.
\\]
The class
\\[
\\widehat R=[g,i]
\\]
has order two, because
\\[
[g,i]^2=[g^2,i^2]=[-1,-1]=[1,1].
\\]
Its determinant character is
\\[
\\det_{Spin^c}([s,z])=z^2,
\\qquad
\\det_{Spin^c}(\\widehat R)=i^2=-1.
\\]
Therefore the original Z2 Wilson sign is exactly the determinant character of this Spin^c lift.

On spinors, the Spin^c representation acts by z times the Spin representation. Hence
\\[
\\rho_{Spin^c}(\\widehat R)=i\\rho_{Spin}(g)
=i\\gamma_3\\gamma_4=U_Z.
\\]
This is a genuine order-two unitary on the spinor fibre, not a bare Spin element. It commutes with the four-Majorana block parity
\\[
P_4=-\\gamma_3\\gamma_4\\gamma_5\\gamma_6
=(i\\gamma_3\\gamma_4)(i\\gamma_5\\gamma_6).
\\]
The exact Clifford identities give the two sector-dependent restrictions
\\[
U_Z=Z_M \\quad(P_4=+1),\\qquad
U_Z=-Z_M \\quad(P_4=-1),
\\]
where Z_M=i\\gamma_5\\gamma_6. Both parity sectors split into one trivial and one sign line for the defect generator.

**Important Q6 sector correction.** In the actual PR #2011 source convention,
\\[
P_f=-Z_4Z_5Z_0,qquad P_4=Z_5Z_0.
\\]
On the selected total-parity sector P_f=+1, this gives P_4=-Z_4. Thus the active SU(2)_{23} doublet with x_4=0 has P_4=-1 and U_Z=-Z_M, while x_4=1 has P_4=+1 and U_Z=Z_M. Since the existing CSS transport is Z_M=-Z_L, the Spin^c operator on the full parity-fixed Q6 image is
\\[
U_Z=Z_4 Z_0 \\longmapsto S_4 Z_L,
\\]
where Z_4 is the fourth source sector phase and S_4 its selected CSS X-check image. On each fixed x_4 fibre this is the logical Z action up to the displayed sector sign; on the active x_4=0 doublet it maps to +Z_L. It is not a uniform bare Z_L on all 16 sectors.

### Exact 192-edge CSS representative

The existing PR #1522 isometry fixes the physical Pauli representative without an arbitrary new encoding. The fourth selected X-check is
\\[
S_4=X_{\\{4,36,52,56,64,66\\}},
\\]
and the logical Z representative is
\\[
Z_L=Z_{\\{0,112,160,180,188,191\\}},
\\]
with zero-based edge indices. Their supports are disjoint, so
\\[
U_Z=S_4Z_L
\\]
has X-weight 6, Z-weight 6, total support weight 12, and no Y-overlap. It anticommutes with the certified logical X, commutes with logical Z, and commutes with all 62 relative X-checks and all 240 relative Z-checks. It is therefore an explicit normalizer representative of logical Z, dressed by the fourth selected X-check. This is the precise CSS-level output of the Spin^c lift; it is not yet a gate decomposition in the 900-qubit DQI circuit.

The audit is `scripts/audit_geom_naressi_06f_spinc_css_support.py`, run with the existing Q6 isometry source. It computes the supports from the exact boundary matrices rather than hard-coding them.

### Edgewise transport of the actual Q6 cochain

Let a be the specific F2 edge cochain of PR #2014 on the retained defect complement K_flat. Assign to each oriented edge e the Spin^c transport
\\[
\\mathcal U_e=\\widehat R^{a(e)}.
\\]
Because \\widehat R^2=1 in Spin^c, reversing an edge gives the same inverse transport. On every retained square q, delta a(q)=0, so its Spin^c holonomy is identity. Along the certified six-edge generator C,
\\[
\\prod_{e\\in C}\\mathcal U_e
=\\widehat R^{\\langle a,C\\rangle}
=\\widehat R,
\\]
since \\(\\langle a,C\\rangle=1\\). Applying the determinant character gives
\\[
\\det_{Spin^c}\\left(\\prod_{e\\in C}\\mathcal U_e\\right)
=(-1)^{\\langle a,C\\rangle}=-1=W(C).
\\]
This is the desired representation-theoretic intertwining: the discrete defect character is the determinant character of the Spin^c transport, while its spinor action restricts to the Q6 logical Z operation. Gauge changes a -> a+delta lambda alter edge representatives but leave retained-square curvature and closed-loop holonomy unchanged.

The exact standard-library audit is `scripts/audit_geom_naressi_06f_spinc_defect_intertwiner.py`. It uses Gaussian-integer pairs (no floating-point matrix arithmetic), reconstructs the actual 64-vertex cubical Q6 defect and its six-edge generator, checks the five removed non-flat squares and 235 retained flat squares, verifies gauge invariance, the Spin^c order-two quotient relation, determinant Wilson sign, parity preservation, and the one-dimensional sign eigenspaces in both block-parity sectors.

**Scope:** this closes the algebraic lift for the particular defect and the selected Majorana 2-plane. It does not yet prove that this defect/plane is canonical or Fano-equivariant, nor that it is the unique geometric transport selected by the full Naressi construction. It also does not establish a physical liquid-crystal realization or a DQI circuit implementation.

## 9. What is closed and what remains open

The Pin-odd reflection is excluded as an internal operation on a fixed-parity fibre. The Spin^c construction resolves the order-two lifting issue for the selected defect: \\([g,i]\\) is an honest order-two element of Spin^c(6), its determinant character is the Wilson sign, and its spinor action is a parity-preserving logical Pauli on each Q6 rank-two sector. The active \\(x_4=0\\) SU(2) doublet receives (+Z_L) under the existing CSS convention.

The remaining work is no longer to invent a lift or find its CSS representative, but to establish its geometric canonicity:
1. prove that the selected defect edge/face orbit and the Majorana (3,4)-plane are compatible with the required Fano/Q6 symmetry, or replace them with a canonical orbit construction;
2. derive the Spin^c phase (i) from the Naressi geometric data rather than choosing it to cancel the Spin central square;
3. transport the sector-controlled operator (S_4 Z_L) through the full Q6/CSS and DQI circuit description, including the actual support, phase and resource map;
4. compare the resulting monodromy with the independent nematic director loop and with the antipodal cap construction, without identifying them by terminology alone.

Parity-doubled Pin transport and observable-only transport remain alternative mathematical models, but are no longer necessary for the present selected defect because the Spin^c lift already preserves the parity-fixed fibre.

## 10. Epistemic ledger

- **PROVED / EXACT_CERTIFICATE:** six-Majorana Clifford algebra and 15 bivectors; exact (su(3)) Fock representation; the specified Q6 defect complement (H_1(\\mathbb F_2)=\\mathbb F_2), its six-edge Wilson generator and gauge invariance; the parity-fixed rank-two Q6 fibres and their CSS Pauli images; the stated (SU(2)_{23}) action on the (x_4=0) fibres.
- **EXACT_CERTIFICATE (new):** the edge cocycle of the selected Q6 defect maps to the order-two Spin^c element \\([g,i]\\); the Spin^c determinant character reproduces (W(C)=-1); the spinor action preserves block parity and restricts to (\pm Z_M), with the actual Q6 sector sign (U_Z=S_4Z_L) on the total-parity (+1) CSS image.
- **EXACT_PAULI_SUPPORT (new):** the transported operator is (S_4Z_L) on the 192-edge CSS system, with X-support ({4,36,52,56,64,66}), Z-support ({0,112,160,180,188,191}), total weight 12, and commutation with all relative CSS checks.
- **PROVED algebraically:** a one-Majorana Pin reflection is parity-odd; its twisted-adjoint action flips exactly the five bivectors containing that Majorana index; the Spin lift (g) squares to the central (-1), while \\([g,i]\\) is order two in Spin^c.
- **OPEN:** canonical/Fano-equivariant defect and Majorana 2-plane; deriving the Spin^c phase from the Naressi geometry; full DQI circuit realization and 900-resource bijection; physical nematic Möbiuson identification; physical zero modes or topological protection.

**Conclusion:** for the chosen Q6 defect and Majorana plane, the discrete \\(\\mathbb Z_2\\) Wilson character, the Spin^c determinant character, and the parity-preserving Majorana logical action now fit into one exact representation-theoretic construction. This is not yet a canonical Fano-equivariant geometric derivation or a DQI circuit proof.


## 11. DQI boundary audit: exact candidate, width and verifier status

The 95-page `log5.pdf` bundle identifies candidate `hybrid6-guard893` and expected circuit SHA-256
`fb2da4f299c4d41e421e5e57d07915599617291ab1c41d4e0fcefa6db1f2079c`. It authenticates 248 inventoried paths, declares counts 218/26/4, and reports `INTEGRITY: PASS` with no bad files.

The exact same SHA-256 occurs in three public DQI run-ledger records in `nasir26/vqcc-kaggle`:
- `2026-11-10T182450+0000_dqi.json`
- `2026-11-10T182723+0000_dqi.json`
- `2026-11-10T182958+0000_dqi.json`

All three identify the same circuit: `num_qubits=893`, `num_bits=102635`, `num_ops=63176209`, reaction depth 68,724, mean Toffoli count about 407,444 and maximum Toffoli count 482,802. Each record reports 102,400 verified shots and status PASS. Two records report zero value errors and zero phase errors; the third reports one value error, zero phase errors, and empirical error rate (9.765625\\times10^{-6}). Thus the exact hash resolves the width: this candidate is **893 qubits**, not 900. “900-Qubit DQI” is the upstream SomeJoint notebook/version lineage named in the credits; the selected hybrid6 guard candidate is 893.

The PDF credits distinguish the DQI circuit built from the q18 source from reused inverse-square-root and chemistry artifacts. The source inventory records 70 registers of 12 qubits in `build.py` (840 register qubits), and the portable transform uses homogeneous groups 6–16, carry groups 7–16 and `guard=893`. The run ledger separately records (n=70), degree 12, (m=4095), and (r=2016). These are decoder/register parameters, not a map of the 192 cubical Q6 edge qubits. In particular, neither 893 nor 840 is 900, and the relation (900=60\\cdot15) is not supported by this circuit's actual width.

The current exact Q6 result is the 192-edge Pauli (U_Z=S_4Z_L), with supports and weights in Section 8. The log5 bundle and matching run ledger still do **not** provide a mapping from those 192 edge indices to the DQI circuit's live wires, nor a gate sequence whose conjugation realizes (U_Z) on the Q6 logical subspace. The bundle hash and matching run records authenticate and characterize the DQI candidate; they do not supply that missing intertwiner.

Therefore:
- **EXACT_CERTIFICATE:** the Q6 Spin^c holonomy and its 192-edge CSS Pauli representative.
- **EXACT_BUNDLE_INTEGRITY:** the listed log5 source bundle inventory and hashes.
- **EXACT_DQI_RUN_IDENTITY:** the candidate matching the expected SHA-256 has 893 qubits and the recorded operation/verification metrics above.
- **OPEN:** a wire map from the Q6 edge set to DQI registers, a gate-level realization of (S_4Z_L), and a verifier test that the circuit preserves the intended logical action.
- **NOT PROVED:** any inference from 900=60×15, the upstream notebook title, or the bundle file count to a Q6/Spin^c/DQI equivalence.

The next DQI audit must be constructive: obtain or reproduce the exact compiled circuit identified by this SHA-256, recover its register/wire map, and test the conjugation action on the encoded logical operators. The run metrics are a circuit-performance certificate for the declared verifier samples, not a proof of universal exactness or of the geometric Q6 interpretation.


## 12. DQI finite-field and Fano bridge (GEOM-NARESSI-06G/06H)

The DQI comparison now has an exact algebraic bridge independent of the still-open CSS gate map:
- `GEOM_NARESSI_06G_DQI_GF64_SINGER_SPREAD.md` constructs \\(\\mathbb F_{2^{12}}=\\mathbb F_{64}(\\theta)\\), the 6+6 bit tower basis, and the 65-point Singer cycle on \\(\\mathbb P^1(\\mathbb F_{64})\\).
- `GEOM_NARESSI_06H_DQI_FANO_3SPREAD.md` refines the tower through \\(\\mathbb F_8\\), identifies the cyclic Fano line \\(D=\\{0,1,3\\}\\), and partitions all 4095 nonzero field elements into 585 Fano planes.
- The DQI paper's base target set for (k=6) is exactly \\(S_6=\\{(x_L,x_R):x_L\\cdot x_R=1\\}\\), a bilinear relation between two 64-state six-bit channels. Its size is 2016.
- The 63-CNOT basis conversion and the Fano-spread intersection distribution are exact finite-field certificates. They do not yet map the 192-edge CSS operator \\(S_4Z_L\\) into the 893-wire DQI circuit.

This separates a newly proved finite-field/Fano/Q6 structure from the still-open physical/logical gate intertwiner.
