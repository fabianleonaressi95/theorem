# Dossier 22 — Majorana bilinears, pair sector, and Möbius transport

## Purpose
This supplement extends the six-Majorana / three-mode construction. It audits the even (bilinear) sector and a minimal Z2 transport test. It does **not** identify liquid-crystal möbiusons with Majorana particles or claim a microscopic quantum model of the experiment.

## 1. The 15-dimensional even algebra
For six Hermitian Majorana generators, {gamma_i,gamma_j}=2 delta_ij I, the 15 bivectors i gamma_i gamma_j (i<j) span so(6) in the spin representation.

With c_a=(gamma_(2a-1)+i gamma_(2a))/2, the complexified decomposition under U(3) is
so(6)_C = u(3)_C + Lambda^2(3) + (Lambda^2(3))*.
As an SU(3)-module this is 8 + 1 + 3 + 3bar. Which of the last two is called pair creation versus pair annihilation depends on index/conjugation convention; the invariant statement is one conjugate pair of three-dimensional modules.

A concrete basis is:
- T_A = (1/2) c† lambda_A c, A=1,...,8;
- centred number U=N-(3/2)I, not N alone;
- pair creation P†_a=(1/2) epsilon_abc c†_b c†_c;
- pair annihilation P_a=(P†_a)†.

The centring matters: the Lie algebra is represented by traceless quadratic Majorana operators. The identity part of N is not a bivector generator. These 15 operators span exactly the same 15-dimensional space as the Majorana bivectors.

## 2. What “bosonic” means here
Each pair operator has even fermion parity and preserves parity sectors. They are in the even operator algebra. They are **not** independent canonical boson modes: in general [P_a,P†_b] is occupation-dependent and is not delta_ab I. “Bosonic sector” is therefore shorthand for even/composite pair operators, not a claim of canonical bosonic commutation relations. A collective bosonic approximation would require a separate limit or effective theory.

## 3. Möbiusons: experimental object and topology
Zhao et al., Nature Physics 19, 451–459 (2023), DOI 10.1038/s41567-022-01851-1, describe möbiusons in a chiral nematic liquid crystal as localized soliton-vortex assemblies: a twist wall co-assembles with vortex lines and folds; the director field twists by 180 degrees and is nonpolar, n equivalent to -n. The paper reconstructs the three-dimensional director texture and studies its energetics and field-driven transformations.

The director order-parameter target is RP2=S2/Z2, with pi_1(RP2)=Z2. Separately, the Möbius band itself has pi_1(M)=Z and nonzero first Stiefel-Whitney class w1(TM). These statements must not be conflated.

No physical identification is assumed between the experimental director texture and a six-dimensional Majorana vector bundle. That requires an explicit bundle, connection, representation, and coupling.

## 4. Minimal discrete transport audit
A finite first test uses a cycle C4 with edge signs s_e in {+1,-1}. Its holonomy is W(C4)=product_e s_e. Under vertex gauge transformations s_uv -> g_u s_uv g_v, g_v in {+1,-1}, the cycle holonomy is invariant. The script chooses W=-1 and checks gauge invariance exactly.

A Clifford/Pin toy reflection is checked with the standard twisted adjoint action v -> -gammma_0 v gammma_0 for one unit Majorana. This induces an exact single-axis reflection on the six-dimensional Clifford vector; the induced action on bivectors is the corresponding exterior-square action. It is an algebraic reflection lift, not yet the geometric Pin structure of the liquid-crystal sample. A true comparison must derive the relevant frame bundle and Pin+/Pin- choice from the physical director and tangent data.

## 5. Reproducible tests
Run: python tests/majorana_bosonic_mobius.py

The script verifies with exact SymPy arithmetic:
1. the 15 Majorana bivectors are independent;
2. the 8+1+3+3 operators are independent and span the same 15-dimensional space;
3. pair operators preserve fermion parity;
4. pair operators are not canonical independent bosons;
5. a Z2 cycle holonomy -1 is gauge invariant;
6. a Pin/Clifford reflection acts exactly on the bivector sector.

Status: EXACT_CERTIFICATE for the finite algebraic identities if the script passes; OPEN for identifying this toy transport with the measured möbiuson texture and for compatibility with the user's Q6 logical qubit. The C4 test is only a minimal model; the physical complement complex and defect-core boundary conditions must be specified before claiming a Q6 Möbius holonomy.
