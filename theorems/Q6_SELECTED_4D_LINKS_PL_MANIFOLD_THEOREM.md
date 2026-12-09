# Conditional PL manifold recognition for selected Q6 four-dimensional links

**Status:** CONDITIONAL. The abstract vertex-link implication is proved; the finite Q6 audit determines which selected states satisfy its hypotheses.

## 1. Theorem

**Theorem 1.1 (Vertex-link criterion in dimension four).**  
Let \(K\) be a finite pure 4-dimensional simplicial complex. Suppose that for every vertex \(v\in K\), the link \(\operatorname{lk}_K(v)\) is a PL 3-ball or a PL 3-sphere. Then every nonempty proper face link of \(K\) is a PL sphere or PL ball of the expected dimension. Consequently, by the dimension-independent all-face recognition theorem, \(|K|\) is a PL 4-manifold with boundary.

### Proof

Let \(\sigma\) be any nonempty proper face of \(K\), and choose a vertex \(v\in\sigma\). The simplicial link identity gives
\[
\operatorname{lk}_K(\sigma)
=
\operatorname{lk}_{\operatorname{lk}_K(v)}(\sigma\setminus\{v\}).
\]
A face link in a PL ball or PL sphere is a PL ball or PL sphere of the expected dimension. By the hypothesis on vertex links, the right-hand side is therefore a PL ball or PL sphere. This proves the required link condition for every nonempty proper face. The all-face recognition theorem now implies that \(K\) is a PL 4-manifold with boundary. \(\square\)

## 2. Q6 specialization

Let \(\sigma\) be an ambient edge of the explicit combinatorial \(S^6\), and let \(K_{\sigma,r}\) be the selected 4-dimensional subcomplex of \(\operatorname{lk}_M(\sigma)\) at republic-order cut \(r\).

For every vertex \(v\in K_{\sigma,r}\), its link in \(K_{\sigma,r}\) is exactly the selected 3-dimensional link associated with the ambient 2-face
\[
\tau=\sigma\cup\{v\}
\]
at the same cut \(r\), normalized to the last distinct 3D threshold not exceeding \(r\). The preceding 3D shelling audit certifies such a link when it is either:
- a full ambient \(S^3\); or
- a proper selected PL 3-ball with an explicit boundary-disk shelling.

Thus the Q6 specialization of Theorem 1.1 is valid for every selected 4D state for which all its vertex-link keys \((\tau,r)\) occur in the certified 3D-state set.

## 3. Finite audit

The audit reconstructs all ambient-edge links and enumerates every nonempty threshold state. It invokes the 3D shelling audit with state-key output, then checks every vertex of every selected 4D state against that certified set.

A state is recognized as a PL 4-manifold with boundary only if every vertex link is certified as a PL 3-ball or full ambient \(S^3\). A missing 3D certificate blocks recognition; it does not prove that the 4D state is not a manifold.

The audit separately classifies complete ambient links as \(S^4\), using the ambient combinatorial \(S^6\) certificate. It does not infer a 4-ball or 4-sphere from homology or Euler characteristic.

## 4. Scope boundary

This result is conditional and partial. It does not:
- prove that every selected 4D link is a PL 4-manifold;
- recognize selected 4D links as 4-balls or 4-spheres;
- establish PL recognition of selected 5D links;
- construct the codimension-zero métro \(U\);
- prove railway Conditions (1)–(3), Adiprasito's injections (5′)–(6′), or Theorem 9.2.

## 5. Reproducibility

- Audit: \`scripts/audits/q6_selected_4d_link_manifold_audit.py\`
- 3D certificate source: \`scripts/audits/q6_selected_3d_link_shellings.py\`
- Tests: \`tests/test_q6_selected_4d_link_manifold_audit.py\`
