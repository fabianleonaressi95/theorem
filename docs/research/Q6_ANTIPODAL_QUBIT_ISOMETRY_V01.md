# Explicit Q6-to-qubit isometry through 32 antipodal CSS syndrome sectors (v0.1)

## Result

For the antipodal relative CSS code on the cubical six-cube, with qubits on
relative edges and parameters `[[192,1,6]]`, we construct an explicit
64-dimensional subspace of the 192-qubit Hilbert space and an isometry
[
V:mathbb C[Q_6]longrightarrow (mathbb C^2)^{otimes192}.
]
The image is the orthogonal direct sum of 32 distinct syndrome sectors, each
isomorphic to the one-qubit CSS code space. The selected source Pauli pair is
intertwined exactly with the physical logical Pauli pair.

This is an isometry into the physical Hilbert space, **not** an embedding of
all 64 dimensions into the zero-syndrome code space: that code space has
dimension two. The remaining five source coordinates are carried by the
syndrome-sector label.

## Source factorization

Write (Q_6=mathbb F_2^6), choose
[
v=e_0=(1,0,0,0,0,0),qquad chi(x)=x_0,
]
so (chi(v)=1). Then
[
mathbb F_2^6=kerchiopluslangle vangle,qquad
mathbb C[Q_6]congmathbb C^{32}otimesmathbb C^2.
]
For (x=(x_0,x_1,ldots,x_5)), write (y=(x_1,ldots,x_5)) and (b=x_0).
The source Pauli pair is
[
X_v|y,bangle=|y,b+1angle,qquad
Z_chi|y,bangle=(-1)^b|y,bangle.
]
This is one explicit choice of ((v,chi)), not a canonical choice selected
by Q6 alone.

## Physical logical Pauli pair

Use the relative CSS convention
[
H_X=partial_1,qquad H_Z=partial_2^{mathsf T}.
]
A relative path is logical Z and a separating cut is logical X. Choose:

- (Z_L): the length-six monotone path from `000000` to `111111`, flipping
  coordinates 0 through 5 in order; edge indices (0-based):
  `(0,112,160,180,188,191)`.
- (X_L): the six-edge cut incident to `000000`; edge indices:
  `(0,32,48,56,60,62)`.

Their supports intersect in exactly one edge, so (X_LZ_L=-Z_LX_L).
The exact relative CSS data are `n=192`, `rank(H_X)=62`,
`rank(H_Z)=129`, `k=1`, and (d_X=d_Z=6).

## Five syndrome representatives

Order relative vertices lexicographically as in the executable audit:
all binary six-tuples except `000000` and `111111`. The first five X-check
vertices are
[
000001, 000010, 000011, 000100, 000101.
]
For each (i=1,ldots,5), choose a Z-type Pauli error (E_i) whose
syndrome is the unit vector on the corresponding X check, with all other
61 X-check syndromes zero. Its edge-index support is:

| Error | Relative-edge indices | Weight |
|---|---|---:|
| (E_1) | 31, 47, 55, 59, 61 | 5 |
| (E_2) | 31, 47, 55, 59, 60, 61, 62 | 7 |
| (E_3) | 31, 47, 55, 59 | 4 |
| (E_4) | 31, 47, 55, 56, 59, 61, 62 | 7 |
| (E_5) | 31, 47, 55, 57, 59, 61 | 6 |

Each error satisfies ([E_i,Z_L]=[E_i,X_L]=0). The first relation holds
because both operators are Z-type; the second follows from even overlap with
the cut. The five syndrome vectors are independent.

For (y=(y_1,ldots,y_5)inmathbb F_2^5), define
[
E_y=E_1^{y_1}cdots E_5^{y_5}.
]
Its syndrome is exactly ((y_1,ldots,y_5,0,ldots,0)inmathbb F_2^{62}).
Thus the 32 values of (y) label 32 mutually orthogonal syndrome sectors.

## The isometry

Let (|0angle_L,|1angle_L) be the logical-Z eigenbasis of the
`[[192,1,6]]` code, so
[
Z_L|bangle_L=(-1)^b|bangle_L,qquad
X_L|bangle_L=|b+1angle_L.
]
Define on the computational basis of (mathbb C[Q_6]):
[
oxed{
V|x_0,x_1,ldots,x_5angle
=E_{(x_1,ldots,x_5)}|x_0angle_L.
}
]

Distinct (y)'s have distinct stabilizer syndromes, hence their images are
orthogonal. For fixed (y), the two logical basis states are orthogonal.
Therefore the 64 basis images are orthonormal and (V^dagger V=I_{64}).
Moreover, every (E_y) commutes with both logical Paulis, so
[
VX_v=X_LV,qquad VZ_chi=Z_LV.
]
The source's selected (mathbb C^2) factor therefore acts as the physical
logical qubit, while the (mathbb C^{32}) factor labels the syndrome sector.

## Crucial limitation

The 32 sectors are not the zero-syndrome code space. Measuring the full
stabilizer syndrome would reveal (y) and destroy coherence between
superpositions of different sector labels. Thus this construction proves an
exact Hilbert-space isometry and an intertwining of one selected Pauli pair;
it does **not** yet give a protected five-qubit memory, a fault-tolerant
six-qubit encoding, or a physical preparation/readout circuit. A coherent
implementation must preserve superpositions across the 32 syndrome sectors.

The selected (v=e_0) and (chi=x_0) also choose one coordinate direction
and hence do not provide an L/R-exchange-canonical factorization. The
antipodal CSS boundary condition itself remains L/R-exchange invariant.

## Epistemic status

- Relative CSS code and logical pair: **PROVED / EXACT_CERTIFICATE** (from the
  relative chain complex and the existing antipodal audit).
- Five syndrome representatives: **EXACT_CERTIFICATE** (finite GF(2) solve,
  explicit supports and exact commutators).
- 64-dimensional isometry and Pauli intertwining: **PROVED** by orthogonality
  of distinct syndromes and the commutator identities.
- Canonical selection of ((v,chi)): **OPEN**.
- Coherent physical circuit, noise model, fault tolerance, and hardware map:
  **OPEN**.


## CI provenance

The dedicated GitHub Actions run completed successfully:
- Run #3: https://github.com/fabianleonaressi95/theorem/actions/runs/50462926875
- Regression tests: success.
- Exact GF(2) audit: success.
- JSON artifact upload: success; artifact ID `17299083000` (`q6-antipodal-qubit-isometry`).

The JSON certificate records this run and artifact under `verification`.
