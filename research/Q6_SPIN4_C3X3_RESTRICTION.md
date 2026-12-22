# Q6 restricted Spin(4) bridge: the C3 x C3 sector

**Status:** exact finite character audit; representation-theoretic existence of a 4D Spin(4) intertwiner after restriction to a specified subgroup.  
**Scope:** this does not contradict the full \(GL(3,2)^2\) no-go. It restricts each factor to an explicit cyclic subgroup of order three.

## 1. The subgroup

Let \(A\in GL(3,2)\) cyclically permute the three bit coordinates. Then \(A^3=I\), \(A\ne I\), and \(\langle A\rangle\cong C_3\). Use one copy in each Q6 factor:
\[
H=\langle A\rangle_L\times\langle A\rangle_R\cong C_3\times C_3.
\]
The generator has 8 fixed-point counts by powers \([8,2,2]\): the identity fixes all eight vectors, and either nonidentity power fixes exactly the zero vector and the all-ones vector.

## 2. Exact character decomposition

Let \(\omega=e^{2\pi i/3\}\). The 8-point permutation character of one factor has complex character multiplicities
\[
m_0=4,\qquad m_1=m_2=2.
\]
By the product action, the complex character multiplicity of \((p,q)\in\mathbb Z_3^2\) is \(m_p m_q\). Thus:
\[
m_{00}=16,\quad m_{10}=m_{20}=m_{01}=m_{02}=8,
\]
\[
m_{11}=m_{22}=m_{12}=m_{21}=4.
\]
The four nontrivial conjugate pairs give real 2D irreducibles with multiplicities \(8,8,4,4\), alongside the 16-dimensional trivial isotypic component. Every real irreducible multiplicity is divisible by four. Consequently the restricted real representation admits a commuting quaternionic structure: on each multiplicity space \(\mathbb R^m\), group the coordinates into blocks of four and use the standard real 4D quaternionic matrices. This gives an \(H\)-equivariant quaternionic vector space of quaternionic dimension 16.

## 3. The 4D Spin(4) module occurs inside Q6

Embed \(C_3\times C_3\) in \(SU(2)_L\times SU(2)_R\) by
\[
(a,b)\longmapsto
\left(e^{2\pi i a/3},e^{2\pi i b/3}\right).
\]
On \(\mathbb H\), the Spin(4) action is \(q\mapsto u_L q u_R^{-1}\). Its complexified character consists of
\[
(1,1),\ (2,2),\ (1,2),\ (2,1)
\]
in \(\mathbb Z_3^2\), each once. The Q6 permutation module contains each of these four complex characters with multiplicity four. Therefore it contains four copies of the real 4D defining Spin(4) module restricted to \(C_3\times C_3\).

Choose one copy of each real 2D conjugate pair \((1,1)\sim(2,2)\) and \((1,2)\sim(2,1)\). Their direct sum is a 4D invariant subspace \(W\subset\mathbb R[Q_6]\). An orthonormal choice of bases in these two planes defines an intertwiner
\[
\Phi:W\longrightarrow\mathbb H,
\qquad
\Phi\,\rho_{Q6}(a,b)=
(u_L^a)\,\Phi(\cdot)\,(u_R^b)^{-1}.
\]
This map exists by equality of the two real representation characters; it is noncanonical because the choice of copies and plane bases is not canonical. The current audit certifies the multiplicities and therefore the existence of \(W\) and \(\Phi\); it does not yet print the four basis vectors of \(W\) in the standard 64-state basis or a numerical 4-by-64 coordinate matrix for \(\Phi\). That explicit basis extraction remains the next implementation step.

## 4. What this establishes — and what it does not

- **PROVED:** a 4D Spin(4)-type intertwiner exists on a selected invariant subspace after restriction to \(C_3\times C_3\).
- **PROVED:** the full 64D restricted module admits a commuting quaternionic structure and is isomorphic, as an \(H\)-module, to \(\mathbb H^{16}\).
- **NOT PROVED:** the full \(GL(3,2)_L\times GL(3,2)_R\) action admits such a structure; the companion no-go proves the opposite.
- **NOT PROVED:** Q6 selects a 22.5-degree twist. The subgroup phases here are multiples of 120 degrees; \(\pi/8\) remains a separate continuous Spin(4) parameter unless a further mechanism selects it.
- **NOT PROVED:** a physical extra dimension or portal.

## 5. Reproducibility

Run `python audits/q6_spin4_c3x3_restriction.py` and `python -m unittest discover -s tests -p "test_q6_spin4_c3x3_restriction.py" -v`.
