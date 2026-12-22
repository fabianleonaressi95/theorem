# Q6 binocular Fano characters: exact classification of the 24 mixed translations (v0.1)

## Result

Fix the two local characters
\[
\chi_L(x)=x_3,\qquad \chi_R(y)=y_3,
\]
and the global character
\[
\chi(x,y)=\chi_L(x)+\chi_R(y)\pmod 2.
\]
In each local \(\mathbb F_2^3\), the nonzero kernel points are
\[
L=\{100,010,110\},
\]
and the complementary affine fibre is
\[
L^c=\{001,101,011,111\}.
\]
Thus the local character has three nonzero zero-points and four one-points.

For nonzero \(v=(v_L,v_R)\) with \(\chi(v)=1\), there are exactly 32 possibilities:
- 12 with \(v_L\in L^c\), \(v_R\in L\) (family A);
- 12 with \(v_L\in L\), \(v_R\in L^c\) (family B);
- 4 pure-left vectors \((v_L,0)\) with \(v_L\in L^c\);
- 4 pure-right vectors \((0,v_R)\) with \(v_R\in L^c\).

The mixed set is therefore exactly \(24=12+12\), not all 32 admissible translations.

## Orbit theorem

Let
\[
G_\chi=\operatorname{Stab}_{GL(3,2)}(\chi_L)
\times\operatorname{Stab}_{GL(3,2)}(\chi_R).
\]
Each local stabilizer has order 24. It acts transitively on the three nonzero vectors of \(\ker\chi\) and transitively on the four vectors in the affine fibre \(\chi^{-1}(1)\). Hence the mixed translations form exactly two product-group orbits:
\[
\mathcal O_A=L^c\times L,\qquad
\mathcal O_B=L\times L^c,
\]
with
\[
|\mathcal O_A|=4\cdot3=12,\qquad
|\mathcal O_B|=3\cdot4=12.
\]
The eye-exchange involution \(\sigma(v_L,v_R)=(v_R,v_L)\) exchanges the two orbits. No orbit is fixed by eye exchange.

Representatives are
\[
v_A=(001,100),\qquad v_B=(100,001).
\]

## Relation to the qubit Pauli pair

For every admissible pair \((v,\chi)\) with \(\chi(v)=1\), the translation and character operators satisfy
\[
X_v^2=Z_\chi^2=I,\qquad X_vZ_\chi=-Z_\chi X_v.
\]
Consequently each choice gives a factorization
\[
\mathbb C[Q_6]\cong\mathbb C^{32}\otimes\mathbb C^2.
\]
This is a family of factorizations; the orbit classification does not choose a unique logical qubit. It is also distinct from the explicit \((v,\chi)=(e_0,x_0)\) choice in the existing antipodal CSS isometry audit.

## Quaternionic multiplication: what it does and does not decide

The three nonzero vectors in each local kernel plane can be labelled \(i,j,k\), with the zero vector labelled by 1, to describe a quaternion basis after an orientation/sign convention is fixed. The resulting local quaternion multiplication closes within that four-element set (in the corresponding algebraic model).

That local multiplication does not define a product between a left-eye quaternion and a right-eye quaternion. In particular, it supplies no operation comparing the mixed placements
\[
L^c\times L\quad\text{and}\quad L\times L^c.
\]
Thus **within the specified local quaternion structures**, multiplication does not select A over B. The eye swap remains an exact equivalence. A selector would require additional binocular data, such as a specified bilinear coupling, a joint algebra representation, or an exchange-odd observable with an independently defined operational meaning.

This is deliberately not a claim that every possible extension (for example, a chosen tensor-product or Cayley-type structure) must preserve the equivalence. Such an extension is additional mathematical structure and must be stated and audited separately. Also, the Fano incidence plane alone does not determine quaternion multiplication signs: an orientation/sign convention is required.

A simple algebraic discriminator is
\[
D(v)=\chi_L(v_L)-\chi_R(v_R).
\]
It equals +1 on A and -1 on B and changes sign under eye exchange. It labels the two branches but is not, by itself, a physical measurement or dynamical selection mechanism.

## Exact audit

The executable audit enumerates all 168 elements of \(GL(3,2)\), the 24-element stabilizer of the fixed character, and the 24\(\times\)24 product stabilizer. It checks:
- local transitivity on the 3-point kernel fibre and 4-point affine fibre;
- exact global counts 32 = 12 + 12 + 4 + 4;
- equality of the two product-group orbits with the two mixed families;
- disjointness and eye-exchange correspondence;
- the values +1 and -1 of the imbalance discriminator.

## Epistemic status

- Finite vector counts and orbit decomposition: **EXACT_CERTIFICATE** (finite enumeration; no CI claim until workflow execution).
- Quaternionic non-selection: **CONDITIONAL / STRUCTURAL** within the stated local-only quaternion algebras; no cross-eye multiplication is supplied.
- Physical/dynamical selection of one branch: **OPEN**.
- Relation of these 24 candidates to the existing CSS isometry choice: **OPEN**; no identification is asserted.
