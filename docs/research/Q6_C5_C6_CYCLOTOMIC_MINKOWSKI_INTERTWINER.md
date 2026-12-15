# Exact C5 × C6 compatibility in the cyclotomic Minkowski module

**Status:** EXACT_CERTIFICATE for the rank-eight cyclotomic module; NUMERIC for the real Minkowski-coordinate residuals; OPEN for transport to the rank-six Q6 module.

## 1. Cyclotomic field and integral module

Let \(\zeta=\zeta_{30}=e^{2\pi i/30}\). Since
\[
\mathbb Q(\zeta_{30})=\mathbb Q(\zeta_{15}),\qquad
\varphi(30)=8,
\]
the ring of integers is
\[
\mathcal O_K=\mathbb Z[\zeta],\qquad
\Phi_{30}(X)=X^8+X^7-X^5-X^4-X^3+X+1.
\]
Use the power basis \(1,\zeta,\ldots,\zeta^7\). Multiplication by \(\zeta\) is represented by an integral \(8\times8\) companion matrix \(C\), with its last column determined by
\[
\zeta^8=-\zeta^7+\zeta^5+\zeta^4+\zeta^3-\zeta-1.
\]
The relation \(\Phi_{30}(C)=0\) and \(C^{30}=I\) are exact integer-matrix identities.

## 2. Two commuting actions

The roots satisfy
\[
\zeta_5=\zeta_{30}^{6},\qquad
\zeta_6=\zeta_{30}^{5}.
\]
Define
\[
G_5=C^6,\qquad G_6=C^5.
\]
Then, exactly,
\[
G_5^5=I,\quad \operatorname{ord}(G_5)=5,
\qquad
G_6^6=I,\quad \operatorname{ord}(G_6)=6,
\]
and
\[
G_5G_6=G_6G_5=C^{11}.
\]
The product has order 30. Because \(\gcd(5,6)=1\), this realizes
\[
C_5\times C_6\cong C_{30}
\]
as commuting integral automorphisms of the rank-eight lattice \(\mathbb Z[\zeta_{30}]\). This is not an embedding of \(C_5\) into \(C_6\), nor an identification of their generators.

## 3. Minkowski intertwining

Choose representatives \(a=1,7,11,13\) for the four complex-conjugate pairs of embeddings of \(K\). The real Minkowski map sends a coefficient vector \(v=(v_0,\ldots,v_7)\) to the four pairs
\[
\left(\Re\sum_{k=0}^7v_k\zeta^{ak},
      \Im\sum_{k=0}^7v_k\zeta^{ak}\right).
\]
Call its real matrix \(B\). For \(m=5,6\), let \(D_m\) be the block-diagonal matrix whose \(a\)-th \(2\times2\) block is rotation by \(2\pi am/30\). The intertwining identities are
\[
BG_5=D_6B,\qquad BG_6=D_5B.
\]
The numerical implementation has full rank and residuals approximately
\[
\|BG_5-D_6B\|_\infty=2.01\cdot10^{-14},
\quad
\|BG_6-D_5B\|_\infty=1.51\cdot10^{-14}.
\]
The integral matrix identities and group orders are exact; only the floating-point embedding residuals are numerical.

The first conjugate pair gives a real physical plane \(\mathbb R^2\), and the other three pairs give an internal space \(\mathbb R^6\). Both actions preserve this \(2+6\) decomposition.

## 4. What this establishes—and what it does not

**Established:** a common rank-eight cyclotomic integer module on which order-five and order-six rotations act integrally, commute, and are simultaneously intertwined by the Minkowski embedding. This is a concrete compatibility theorem for the cyclotomic cut-and-project setting.

**Not established:** an order-five/order-six action on the six-coordinate Boolean module \(Q_6=\{-1,+1\}^6\); an equivariant map from that module to \(\mathbb Z[\zeta_{30}]\); compatibility of these actions with the separate golden \(6D\to3D+3D\) projection; or an action on the 49-dimensional mixed-mode sector. Those require a new intertwiner and remain OPEN.

In particular, the \(2+6\) Minkowski split here is not the same construction as the \(3+3\) orthogonal split in the companion Q6 projection audit. Their relation must be built and tested, not assumed.

## 5. Reproduction

\`\`\`bash
python experiments/q6_c5_c6_minkowski_intertwiner_audit.py
python experiments/q6_minkowski_cut_project_c5_c6_audit.py
\`\`\`

The first script verifies the cyclotomic polynomial relation, exact integer orders and commutation, product order 30, and the two numerical Minkowski intertwining residuals. The second checks the separate Q6 \(6D\to3D+3D\) orthogonal decomposition and its 64 vertices / 192 edges.
