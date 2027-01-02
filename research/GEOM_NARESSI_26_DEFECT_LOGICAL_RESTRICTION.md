# GEOM-NARESSI-26 — Restriction of the Q6 Z2 defect to the Majorana logical fibre

**Parent:** GEOM-NARESSI-24 / PR #2030  
**Cross-audit:** PR #2011, PR #2013, PR #2014.  
**Status:** exact restriction of the PR #2014 edge cocycle to the PR #2013 parity-fixed logical sector. This is not a physical Möbiuson or a Majorana braiding construction.

## 1. Freeze the coordinate convention

PR #2013 fixes the six-bit source order as
[
(x_1,x_2,x_3,x_4,x_5,x_0),
]
with active fermionic modes ((x_4,x_5,x_0)), and spectator labels ((x_1,x_2,x_3)). In its Jordan–Wigner convention,
[
P_f=i^3gamma_1cdotsgamma_6=-Z_4Z_5Z_0.
]
Thus on a computational basis state,
[
P_f(x)= -(-1)^{x_4+x_5+x_0}.
]
The selected SU(2)23 logical doublet is the (P_f=+1, x_4=0) fibre. Its two active occupation states are
[
|x_4x_5x_0angle=|010angle,quad |001angle.
]
On it PR #2013 certifies (X_M=-2T_{23,x}) and (Z_M=-2T_{23,z}).

PR #2014 places its unique negative edge on
[
000000leftrightarrow100000,
]
i.e. the (x_1) edge with ((x_4,x_5,x_0)=(0,0,0)). Its six-edge Wilson generator runs in the spectator coordinates (x_1,x_2,x_3), with all active coordinates zero.

## 2. Exact restriction calculation

Let (ain C^1(K';mathbb F_2)) be the PR #2014 edge cochain: it is 1 on that single edge and 0 on all other edges. For an edge loop (C),
[
W(C)=(-1)^{langle a,Cangle}.
]

Every edge of the selected logical sector has odd active occupation (x_4+x_5+x_0equiv1pmod2). The unique negative edge has active occupation zero at both endpoints. Therefore
[
a|_{K'_{P_f=+1}}=0.
]
In particular, translate the six-step spectator loop to each of the two active states of the logical doublet. Neither translated loop contains the negative edge:
[
W(C_{010})=+1,qquad W(C_{001})=+1.
]
The induced holonomy on the (x_4=0, P_f=+1) logical doublet is consequently
[
oxed{U_{m log}=egin{pmatrix}1&0\0&1end{pmatrix}=I_2.}
]
Hence
[
U_{m log}X_MU_{m log}^{-1}=X_M,qquad
U_{m log}Z_MU_{m log}^{-1}=Z_M.
]
This is an exact negative result: the specific PR #2014 defect cocycle does **not** induce the nontrivial Wilson (-1) on the PR #2013 logical doublet under the natural scalar-local-system restriction.

## 3. Where the nontrivial sign actually lives

For comparison, in the opposite parity sector (P_f=-1) with (x_4=0), the two active states are (|000angle) and (|011angle). The same translated-loop calculation gives
[
W(C_{000})=-1,qquad W(C_{011})=+1,
]
so the corresponding two-state transport is (operatorname{diag}(-1,+1)). This is not the PR #2013 (P_f=+1) logical doublet and is not the defining SU(2)23 representation; it belongs to the even-occupation singlet/multiplicity sector.

The PR #2014 nontrivial class is therefore supported on a parity sector different from the selected logical doublet. The five removed squares also meet the parity boundary of this restriction, so the global (H_1(K';mathbb F_2)=mathbb F_2) certificate must not be silently transferred to the logical subcomplex.

## 4. Important correction: no gamma_1 gamma_2 gamma_3 shortcut

The identity
[
(gamma_3gamma_2gamma_1)^2=-I
]
is true for three distinct Euclidean Clifford generators. But it is **not** the transport of the PR #2014 loop in the PR #2013 frame: the loop toggles the spectator coordinates ((x_1,x_2,x_3)), whereas the six Majoranas of PR #2013 act on the active coordinates ((x_4,x_5,x_0)). The active Majorana frame does not assign (gamma_1,gamma_2,gamma_3) to those spectator toggles. Identifying the two would silently change the frame and the map.

Likewise, the signed Clifford regular action (L_i) on the 64-dimensional monomial module is not automatically the 8-dimensional spinor/Fock action or the logical-fibre transport. A Pin/Spin lift still requires an explicitly defined representation of the spectator transport and an intertwiner.

## 5. What this establishes and what remains open

- **EXACT_CERTIFICATE:** with the stated coordinate order and PR #2014 cochain, the restriction to (P_f=+1) has zero edge cochain; both basis loops of the (x_4=0) logical doublet have Wilson (+1); (U_{m log}=I_2).
- **EXACT_CERTIFICATE:** the original nontrivial Wilson loop is in the (P_f=-1) active-zero sector, not in the PR #2013 logical doublet.
- **PROVED:** the logical Pauli pair is fixed by conjugation under this restricted scalar transport.
- **OPEN:** a different defect cochain supported inside the (P_f=+1) subcomplex; a Fano-symmetric defect; a physically derived director-field connection; a Pin/Spin lift of spectator transport; and any non-scalar coupling to the logical doublet.
- **NOT CLAIMED:** a Majorana zero mode, physical braiding, a protected gate, or a realized nematic Möbiuson.

## 6. Reproduction

Run:
`python scripts/audit_geom_naressi_26_defect_logical_restriction.py`

The dependency-free exact test checks all four odd active configurations, the two logical basis loops, the opposite-parity comparison, and the resulting (2\times2) matrices.


## 7. Literature cross-check

1. H. Zhao, J.-S. B. Tai, J.-S. Wu, et al., “Liquid crystal defect structures with Möbius strip topology,” *Nature Physics* 19, 451–459 (2023), DOI: [10.1038/s41567-022-01851-1](https://doi.org/10.1038/s41567-022-01851-1). The experimental/numerical object is a three-dimensional nonpolar director texture with a 180-degree twist wall co-assembled with singular vortex/disclination lines; the authors reconstruct the director and minimize a Landau–de Gennes free energy. This supports treating the Möbiuson as a field configuration with energetic and singular-core data, not merely as a Z2 edge cocycle.
2. “Engineered platforms for topological superconductivity and Majorana zero modes,” *Nature Reviews Materials* (2021), DOI: [10.1038/s41578-021-00336-6](https://doi.org/10.1038/s41578-021-00336-6). Its Majorana-braiding discussion derives an exchange unitary from actual Hermitian zero-mode operators, parity conservation and a maintained ground-state degeneracy. A nematic director loop or a graph Wilson sign alone does not meet those hypotheses and does not establish a Majorana braid or protected gate.
3. The user's PR #2011 dossier itself explicitly records that no Hamiltonian with `[H,gamma_i]=0`, spatial localization, superconducting gap, braiding, or topological protection has been constructed. The present restriction result is consistent with that scope limit.

## 8. Interpretive consequence

The exact result is not “the Möbiuson is the identity.” It is narrower: **this particular PR #2014 defect cochain, when restricted to the PR #2013 (P_f=+1, x_4=0) logical doublet using the published coordinate convention, has trivial holonomy**. A physical Möbiuson could still induce other transport after a director-field connection and a parity-compatible defect placement are derived. That would be a new construction, not a reinterpretation of the current one-edge certificate.
