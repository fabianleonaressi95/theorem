# Bagua–Rishon–PSU: finite-state audit and the SO(10) spinor question

**Status:** research note plus finite algebraic audit.  
**Epistemic boundary:** the combinatorics and Clifford identities below are exact. The identification of Bagua/T–V states with quarks, leptons, PSU degrees of freedom, or a physical SO(10) generation is **not established**.

## 1. The eight trigram states

Fix two symbols, (T=1) and (V=0), and a declared order of the three line positions. In the convention used by the accompanying audit, the eight labels are represented by

| Trigram label | T/V word | Hamming weight (n_T) |
|---|---:|---:|
| Qian | TTT | 3 |
| Dui | TTV | 2 |
| Li | TVT | 2 |
| Zhen | VTT | 2 |
| Xun | TVV | 1 |
| Kan | VTV | 1 |
| Gen | VVT | 1 |
| Kun | VVV | 0 |

The assignment of a specific word to a named trigram depends on the declared line-order convention. The invariant content is the eight-element set ({T,V}^3), not the typography/order of the labels.

This gives an exact bijection:
[
\{\text{eight trigram states}\}\cong\{T,V\}^3,
\qquad |\{T,V\}^3|=2^3=8.
]

Changing one position defines the 3-cube graph (Q_3): 8 vertices, 12 edges, degree 3, and 6 square faces. Its embedding into (Q_6) is immediate by fixing three of the six coordinates. This is a combinatorial embedding, not yet a physical one.

The Hamming-weight distribution is
[
\#(n_T=0,1,2,3)=(1,3,3,1).
]
If one imports the schematic rishon charges (q_T=+e/3), (q_V=0), then the additive assignment
[
Q_{\rm toy}=\frac{n_T}{3}e
]
gives (0,e/3,2e/3,e) with multiplicities (1,3,3,1). This is an exact consequence of the assumed constituent charges; it is **not** a derivation of the Standard Model charge spectrum.

## 2. Add the two-sheet degree of freedom

Let
[
\mathcal H_8=(\mathbb C^2)^{\otimes3},\qquad
\mathcal H_{\rm sheet}=\mathbb C^2,
\qquad
\mathcal H_{16}=\mathcal H_8\otimes\mathcal H_{\rm sheet}.
]
Then (dim\mathcal H_{16}=16). The sheet swap can be represented by
[
S=I_8\otimes\sigma_x,\qquad
P_\pm=\frac{I_{16}\pm S}{2}.
]
The projectors have rank 8 each. This is an exact internal two-state construction. It does not by itself give a spacetime second region, a wormhole, a particle/antiparticle operation, or spinorial chirality.

In particular, sheet exchange and rishon conjugation (T\leftrightarrow\bar T), (V\leftrightarrow\bar V) are different operations and must not be conflated.

## 3. Why dimension 16 is not yet the SO(10) spinor

The complex spinor representation of (mathrm{Spin}(10)) has two chiral Weyl modules of dimension 16, conventionally denoted (mathbf{16}) and (overline{mathbf{16}}). The full complex Dirac spinor module has dimension 32. Equivalently, five fermionic creation/annihilation modes give a Fock space of dimension (2^5=32), split by fermion parity into two 16-dimensional sectors.

The full complex Clifford algebra (mathrm{Cl}_{10}(\mathbb C)) has an irreducible module of dimension 32. A 16-dimensional Weyl spinor is a representation of the even Clifford algebra / (mathrm{Spin}(10)); it is not a 16-dimensional representation of all ten odd Clifford generators. Therefore the proposed four-bit space (three Bagua bits plus one sheet bit) cannot, by dimension alone, carry the full ten-generator Dirac-Clifford module.

A minimal *candidate* enlargement is
[
\mathcal H_{32}=\mathcal H_{16}\otimes\mathbb C^2_{\rm aux},
]
where the fifth two-state factor is an additional fermionic mode. The physical meaning of this auxiliary mode is not supplied by the current Bagua/PSU proposal. It must be defined rather than silently introduced.

The audit script constructs ten Jordan–Wigner gamma operators on five modes and verifies exactly on all 32 occupation states:
[
\{\gamma_i,\gamma_j\}=2\delta_{ij}I.
]
It also verifies that the chirality operator
[
\Gamma_*=i\gamma_1\gamma_2\cdots\gamma_{10}
]
has eigenvalues (+1) and (-1), each with multiplicity 16. This demonstrates the standard 32-to-16+16 Clifford split; it does not identify either eigenspace with the Bagua states or with a physical fermion generation.

## 4. A nontrivial comparison target: one SO(10) generation

Using the convention (Q=T_3+Y), one chiral (mathbf{16}) decomposes under the Standard Model gauge group as
[
\begin{aligned}
\mathbf{16}={}&(\mathbf3,\mathbf2)_{1/6}
\oplus(\bar{\mathbf3},\mathbf1)_{-2/3}
\oplus(\bar{\mathbf3},\mathbf1)_{1/3}\\
&\oplus(\mathbf1,\mathbf2)_{-1/2}
\oplus(\mathbf1,\mathbf1)_{1}
\oplus(\mathbf1,\mathbf1)_{0}.
\end{aligned}
]
The dimensions are (6+3+3+2+1+1=16). In left-handed Weyl notation these are (Q_L,u_R^c,d_R^c,L_L,e_R^c,\nu_R^c), including a right-handed-neutrino conjugate field.

A genuine Bagua-to-SO(10) construction must reproduce more than 16 basis states. It must specify:
1. ten Clifford generators (or equivalently the relevant (mathrm{Spin}(10)) Lie algebra generators) and their action;
2. a chirality operator and the correct complex representation, including its conjugation properties;
3. commuting or embedded gauge actions yielding the stated (SU(3)_C\times SU(2)_L\times U(1)_Y) quantum numbers;
4. the hypercharge/electric-charge operator on every state;
5. the map from T/V and sheet labels to the Weyl fields, with antiparticles/conjugates treated consistently;
6. an interaction/dynamical sector if claims about particle physics are made.

The current additive toy charge (n_Te/3) has only four nonnegative values (0,e/3,2e/3,e), with multiplicities (1,3,3,1) on the eight states. It does not reproduce the signed hypercharges and color/weak representation content above. Adding a second sheet merely duplicates these assignments unless a new, explicitly defined charge/conjugation operator is introduced.

## 5. The permutation trap: (S_3) is not (SU(3)_C)

Permuting the three positions acts through the finite group (S_3). Its three-dimensional permutation representation decomposes as a one-dimensional trivial representation plus a two-dimensional irreducible representation. It is not the fundamental representation of the continuous gauge group (SU(3)_C), and the three arrangements of TTV or TVV do not automatically constitute QCD color triplets.

To claim color, one must construct eight Hermitian generators satisfying the (su(3)) commutation relations and show that the state space carries the required representation. Merely having three permutations is insufficient.

## 6. Status register

| ID | Claim | Status | Upgrade condition |
|---|---|---|---|
| BAGUA-TV-001 | The eight T/V words form ({T,V}^3), with the (Q_3) adjacency graph. | EXACT_CERTIFICATE | Finite enumeration and edge/degree audit. |
| BAGUA-TV-002 | Hamming-weight multiplicities are (1,3,3,1). | EXACT_CERTIFICATE | Finite enumeration. |
| BAGUA-TV-003 | Three T/V bits plus a two-sheet bit define a 16-dimensional space. | EXACT_CERTIFICATE | Tensor-product dimension and explicit basis. |
| BAGUA-SO10-004 | The four-bit Bagua-sheet space is the chiral (mathbf{16}) of (mathrm{Spin}(10)). | OPEN | Construct the Spin(10) action and verify all representation data; dimension alone is not evidence. |
| BAGUA-SO10-005 | Adding a fifth fermionic mode yields a 32-dimensional Clifford module split into two 16-dimensional chiral sectors. | EXACT_CERTIFICATE (standard Clifford construction) | Audit verifies the Jordan–Wigner relations and chirality multiplicities. |
| BAGUA-SO10-006 | The Bagua/Rishon labels reproduce one Standard Model generation. | HYPOTHESIS | Explicit bijection preserving gauge representations, chirality, and all charges. |
| BAGUA-SO10-007 | The three permutations of a two-T/one-V word are QCD color. | REJECTED AS AN INFERENCE | A separate (SU(3)_C) representation and generators are required. |

## 7. What the audit does and does not establish

Run:
```bash
python audits/bagua_rishon_so10_exact_checks.py
```

The audit checks:
- eight distinct T/V words and the (Q_3) edge/degree counts;
- Hamming-weight multiplicities;
- the 16-state tensor-product count;
- ten Jordan–Wigner gamma matrices on a 32-state Fock basis;
- the Clifford anticommutation relations;
- the (16+16) chirality split.

It does **not** establish a physical rishon model, a QCD color representation, a Standard Model embedding, an SO(10) unification model, or any experimental prediction. Those remain open.

## 8. Primary references

- H. Harari, “A Schematic Model of Quarks and Leptons,” *Physics Letters B* **86** (1979), 83–86, DOI: [10.1016/0370-2693(79)90626-9](https://doi.org/10.1016/0370-2693(79)90626-9).
- M. A. Shupe, “A Composite Model of Leptons and Quarks,” *Physics Letters B* **86** (1979), 87–92, DOI: [10.1016/0370-2693(79)90627-0](https://doi.org/10.1016/0370-2693(79)90627-0).
- H. Harari and N. Seiberg, “The Rishon Model,” *Nuclear Physics B* **204** (1982), 141–167, DOI: [10.1016/0550-3213(82)90426-6](https://doi.org/10.1016/0550-3213(82)90426-6).
- For the Clifford/Fock construction and SO(10) spinor representation, use standard Lie algebra and grand-unification references; the dimension argument here is independent of any proposed Bagua identification.

---
**Conclusion:** the Bagua proposal gives a clean eight-state combinatorial object, and the two-sheet extension gives a clean 16-state internal space. The standard SO(10) chiral spinor is also 16-dimensional, but the present construction has not yet supplied its Spin(10) action, chirality, or Standard Model quantum numbers. The next mathematically meaningful step is to define those operators explicitly and test representation equivalence—not to equate the dimensions.


## 9. The role of the imaginary unit: complex structure versus physical rotation

The factor (i) is not merely decorative. On a complex coordinate (z=x+iy), multiplication by (i) acts as
[
i z=-y+ix,
qquad
\begin{pmatrix}x\\y\end{pmatrix}
\longmapsto
\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
]
The real matrix
[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
]
satisfies (J^2=-I). It is a complex structure and, after choosing a Euclidean metric and orientation, is a quarter-turn (90 degrees) in each complex coordinate plane. The continuous phase (e^{i\theta}) gives the corresponding planar rotation by angle \(\theta\).

This observation is relevant to the Bagua/PSU proposal, but it must be interpreted carefully:

- Multiplication by (i) rotates the real and imaginary components of a complex amplitude. It does **not** by itself prove a rotation in physical three-dimensional space or spacetime.
- A physical spatial rotation is represented by a specified group action, e.g. (R(\theta)=e^{-i\theta J_z}) on a state space, with the angular-momentum generator (J_z) defined and its transformation law tested.
- In the ten-dimensional Euclidean Clifford construction, the product (P=\gamma_1\cdots\gamma_{10}) of ten Hermitian anticommuting gamma matrices is anti-Hermitian and obeys (P^2=-I). Therefore (\Gamma_*=iP) is Hermitian and squares to (I). Here the (i) makes the chirality operator have real eigenvalues \(\pm1\); it is tied to the orientation/Clifford volume element, not an independently established physical rotation.
- Spin rotations are generated by bivectors, schematically (\exp(\frac{\theta}{2}\gamma_a\gamma_b)) in a Euclidean plane (sign conventions depend on the representation). This is distinct from simply multiplying every state by (i).

The audit now includes finite checks that multiplication by (i) acts as (J^2=-I) on a realified complex plane, and that the chirality eigenvalues are \(\pm1\) with equal multiplicity. These checks certify the algebraic interpretation; they do not establish that the complex plane is a physical plane or that the Bagua bits encode a spatial angle.

**Status:** the complex-structure identity is **EXACT**; identifying it with a physical PSU rotation is **OPEN** until a geometric action, generator, metric, and observable transformation law are specified.
