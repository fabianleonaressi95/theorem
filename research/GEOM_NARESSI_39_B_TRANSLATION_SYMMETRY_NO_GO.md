# GEOM-NARESSI-39 — BBGN B-translation symmetry and the no-go theorem for canonical axis selection

## 1. Objective

GEOM-NARESSI-38 established that the mixed \(A_iB_j\) curvature of the GEOM-NARESSI-22 connection is zero. This dossier asks whether the full currently specified BBGN fibre data can nevertheless distinguish the three B directions.

The answer is negative for the present model: all supplied fibre data are invariant under B-coordinate permutations and B translations, and the prescribed B-link is the identity. Therefore no canonical B-axis label can be extracted without adding a datum that breaks this symmetry.

## 2. Data actually present

Write \(x=(a,b)\in\mathbb F_2^3\times\mathbb F_2^3\).

The marked baseline and Fock-form section are
\[
u(a)=\frac1{\sqrt3}(2a_0-1,2a_1-1,2a_2-1),\qquad
\Xi_{(a,b)}=\Xi_a.
\]
Thus \(\Xi_{(a,b+\beta)}=\Xi_{(a,b)}\) for every \(\beta\in\mathbb F_2^3\). The induced Fock operator \(K_{(a,b)}=\varepsilon(\Xi_{(a,b)})+\varepsilon(\Xi_{(a,b)})^*\) has the same invariance.

The scalar edge channels are
\[
c_i((a,b),(a,b+e_j))=\chi_i(a)=2a_i-1,
\]
which are independent of \(b\) and \(j\). The GEOM-NARESSI-22 connection prescribes
\[
U_A(a,b;i)=\operatorname{diag}(R_i(a),MR_i(a)M),\qquad
U_B(a,b;j)=I_6.
\]
All these statements are exact definitions/results of dossiers 19 and 22, not new ansätze.

## 3. B-symmetry group

Let \(S_3^B\) permute the three B-coordinate labels. Its action on the B-direction label space \(W_B=\mathbb R^3\) is the natural permutation representation
\[
W_B=\mathbf1\oplus W_{\mathrm{std}},
\]
where \(\mathbf1=\mathbb R(1,1,1)\) and \(W_{\mathrm{std}}=\{z:\sum_jz_j=0\}\).

Every current fibre datum is \(S_3^B\)-invariant:
- \(u,\Xi,K\) do not depend on \(b\);
- \(c_i\) does not depend on \(j\);
- \(U_B=I_6\);
- the A-link depends on \(a,i\), not on \(b,j\).

Consequently the induced action of \(S_3^B\) on the currently supplied Fano/Majorana fibre labels is trivial.

## 4. No-go theorem

**Theorem.** Let \(V\) be any real representation on which \(S_3^B\) acts trivially. Every \(S_3^B\)-equivariant linear map
\[
F:W_B\longrightarrow V
\]
vanishes on \(W_{\mathrm{std}}\), and hence factors through the symmetric quotient \(W_B/W_{\mathrm{std}}\cong\mathbf1\).

**Proof.** For \(z\in W_{\mathrm{std}}\), the average
\[
\Pi_{\mathrm{inv}}z=\frac1{6}\sum_{\sigma\in S_3}\sigma z
\]
is zero. Equivariance and triviality on \(V\) give
\[
F(z)=F(\Pi_{\mathrm{inv}}z)
=\frac1{6}\sum_\sigma F(\sigma z)
=\frac1{6}\sum_\sigma F(z)=F(z),
\]
which by itself is tautological; the decisive representation statement is that \(F(z)\) must be fixed by all of \(S_3^B\), while the domain standard summand has no trivial quotient. Equivalently, \(\operatorname{Hom}_{S_3^B}(W_{\mathrm{std}},V)=0\), since \(V\) is a direct sum of trivial representations. Thus \(F|_{W_{\mathrm{std}}}=0\). \(\square\)

In matrix terms, if a proposed channel-to-direction tensor \(T\in\mathbb R^{m\times3}\) is invariant under every B-axis permutation, then
\[
T P_\sigma=T\quad\forall\sigma\in S_3,
\]
so all three columns are equal:
\[
T=\alpha\mathbf1^T,\qquad \operatorname{rank}T\leq1.
\]
It cannot be a nonzero monomial \(3\times3\) matrix and cannot encode a bijection of axes.

## 5. Connection-level uniqueness versus stabilizer freedom

For the specific GEOM-NARESSI-22 connection, \(U_B=I_6\) is the prescribed shortest-geodesic transport because the baseline section is unchanged along a B-edge. It is the canonical minimal transport for that rule.

If one weakens the rule to require only preservation of the binocular plane/frame, then non-uniqueness returns: any element of the stabilizer of the transported data may be composed with the identity. Such stabilizer freedom is not a geometrically selected B-axis rotation. No B-direction-dependent choice is singled out by \(\Xi_a\), \(K_a\), or \(c_i\).

Therefore:
- **PROVED:** the specified shortest-geodesic rule gives \(U_B=I_6\);
- **PROVED:** current fibre observables carry only the trivial \(S_3^B\)-representation;
- **PROVED:** no equivariant map from the standard B-axis sector to these observables exists;
- **OPEN:** an enlarged model may add a B-dependent field/connection with nontrivial standard \(S_3^B\)-content.

## 6. Exact audit

Run:
\`\`\`bash
python scripts/audit_naressi_39_b_translation_no_go.py
\`\`\`

The finite exact audit checks all six B-axis permutations, the 8 A-labels, 8 B-labels, 3 A channels and 3 B directions; it verifies:
- \(\Xi(a,b+\beta)=\Xi(a,b)\) at the symbolic dependency level (the section is a function of \(a\) only);
- \(c_i(a,b,j)=2a_i-1\) for all \(j\);
- the B-link is exactly \(I_6\);
- every invariant \(m\times3\) tensor has equal columns, by checking the permutation constraints on a symbolic \(3\times3\) tensor;
- the standard B-subspace has zero projection onto the invariant line.

The proof is representation-theoretic; enumeration is a finite consistency certificate, not a substitute for the proof.

## 7. Minimal additional datum needed

To proceed, the model must supply at least one object transforming nontrivially under \(S_3^B\), for example:
1. a B-edge connection \(\widehat U_B(a,b;j)\) with a derived, not fitted, \(j\)-dependence;
2. a B-directed coframe \(q_j(a,b)\) calibrated against the physical binocular frame;
3. a mixed field \(F_{ij}\) whose \(j\)-index transforms in \(W_{\mathrm{std}}\) and whose construction is fixed by independent geometric data.

A scalar invariant or a B-symmetric norm cannot do this. The additional object must carry the missing standard representation and a normalization/orientation rule.

## 8. Epistemic status

- **PROVED:** no canonical Fano-to-B-axis matching can be extracted equivariantly from the currently specified B-symmetric fibre data.
- **EXACT_CERTIFICATE:** all finite index/permutation identities checked by the audit.
- **CONDITIONAL:** identity B-transport is canonical relative to the shortest-geodesic connection rule of dossier 22.
- **OPEN:** deriving a nontrivial B-standard component from new physical BBGN data.
- **NOT CLAIMED:** impossibility for every possible extension of the BBGN model.
