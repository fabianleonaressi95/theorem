# GEOM-NARESSI-06V — Common Fano/Spinᶜ extension on the Q6 logical doublet

**Parent:** PR #2028. **Depends on:** 06T (Fano (H_1) representation), 06U (binary-dihedral lift), 06F (Q6 defect Spinᶜ transport), and PR #2013 (active logical doublet).

## 1. The compatibility problem

The three signs previously encountered are not identical objects:

- the Fano Wilson character is a one-dimensional sign;
- the binary-dihedral centre is the spinor scalar (-I);
- the Q6 defect lift has Spinᶜ determinant (-1), while acting non-scalarly on the logical doublet.

The goal is not to identify these signs by notation. It is to place the Fano generators and the Q6 defect lift inside one exact matrix group acting on the same active rank-two fibre.

## 2. Three operators on the active doublet

Use the PR #2013 logical Pauli convention (X_M,Z_M), and define
[
Y_M=iX_MZ_M.
]
The binary-dihedral lifts of the Fano (S_3) action are
[
R=exp(-ipi Z_M/3),qquad S=-iX_M.
]
They obey
[
R^3=S^2=-I,qquad SRS^{-1}=R^{-1}.
]
Thus (langle R,Sangle=mathrm{Dic}_3subset SU(2)), of order 12.

On the actual Q6 total-parity (+1), active (x_4=0) doublet, the 06F Spinᶜ defect operator is
[
D=U_Z=-Z_M.
]
It is the spinor action of the Spinᶜ element ([g,i]), (g=gamma_3gamma_4), and its determinant character is
[
det_{mathrm{Spin}^c}([g,i])=i^2=-1.
]
As a (2	imes2) unitary, (D^2=I) and (det D=-1).

The exact conjugation relations are
[
DRD^{-1}=R,qquad DSD^{-1}=-S=(-I)S.
]
Writing (z=-I), the common group has presentation
[
oxed{
egin{aligned}
mathcal E=langle R,S,D,zmid;&z^2=1, z {m central},R^3=z, S^2=z, SRS^{-1}=R^{-1},\
&D^2=1, DRD^{-1}=R, DSD^{-1}=zSangle.
end{aligned}}
]
It has order 24 and is represented faithfully on the active doublet by the displayed matrices.

## 3. Exact group structure and the two distinct characters

Every element has a unique normal form
[
R^kS^epsilon D^delta,qquad
kinmathbb Z/6,quadepsilon,deltainmathbb Z/2.
]
Therefore (|mathcal E|=24). The determinant is the homomorphism
[
chi_{det}(R^kS^epsilon D^delta)=(-1)^delta.
]
Its kernel is precisely (mathrm{Dic}_3), of order 12. In particular,
[
chi_{det}(D)=-1,qquad chi_{det}(z)=+1.
]
This is the key distinction: the defect/Wilson sign is the determinant character, while the central spinor sign is the element (z=-I). They are not equated.

The central quotient is
[
mathcal E/langle zanglecong S_3	imesmathbb Z_2.
]
The first factor is the Fano stabilizer action on the even-weight plane; the second records the order-two defect generator. Before quotienting, the two factors are coupled by the central relation (DSD^{-1}=zS).

## 4. Wilson character and Spinᶜ determinant

For the selected Q6 defect loop (C), the 06F cocycle has
[
W(C)=(-1)^{langle a,Cangle}=-1.
]
Its edge transport is (D^{a(e)}), so
[
prod_{ein C}D^{a(e)}=D.
]
Taking determinants gives
[
det!left(prod_{ein C}D^{a(e)}ight)
=det(D)=-1=W(C).
]
Thus the Wilson character is realized by the determinant character of the common (U(2)) image. Meanwhile, the Fano (S_3) lifts act through (mathrm{Dic}_3), whose central element is the scalar (-I).

This is a common algebraic extension on the active logical fibre. It is stronger than an abstract coincidence of group names: all three generators are explicit matrices on the same (mathbb C^2).

## 5. Sector boundary

The construction is for the (x_4=0), (P_4=-1) active (SU(2)_{23}) doublet in the total-parity (+1) Q6 sector. The other (x_4=1) sectors are singlets for this (SU(2)); they do not carry the same faithful two-dimensional Fano action. The sign of the block-parity restriction in 06F must be retained.

The CSS representative of the defect operator remains
[
U_Z=S_4Z_L
]
on the full parity-fixed Q6 image, with the exact 192-edge supports recorded in 06E/06F. This dossier does not claim that the Fano generators (R,S) have already been compiled as CSS or DQI gates.

## 6. Epistemic register

- **PROVED:** the displayed relations define a group of order 24 with normal forms (R^kS^epsilon D^delta); its determinant kernel is (mathrm{Dic}_3); its central quotient is (S_3	imesmathbb Z_2).
- **EXACT_CERTIFICATE:** the 2×2 matrices over (mathbb Q(i,sqrt3)) satisfy all relations, are 24 distinct matrices, and reproduce (det D=-1), (det(-I)=+1).
- **EXACT_CERTIFICATE (representation bridge):** the Fano binary-dihedral generators and the specific Q6 Spinᶜ defect operator act on the same active logical doublet and generate the common (U(2)) image (mathcal E).
- **OPEN:** derive the selected Fano (S_3) generators as actual geometric transports from the original 06S chain complex and its canonical quotient basis, rather than only from the isomorphism type of its even-weight module.
- **OPEN:** derive the (A_2) metric/isometry and the Spinᶜ phase from the Naressi geometric construction itself.
- **OPEN:** construct the corresponding CSS/DQI gate implementation for the Fano generators and prove compatibility with the 192-edge defect representative.
- **OPEN:** extend the active-doublet construction to a global bundle over all Q6 sectors without falsely assigning the (SU(2)) doublet action to the singlet sectors.

## Reproduction

Run `python scripts/audit_geom_naressi_06v_common_extension.py`.
