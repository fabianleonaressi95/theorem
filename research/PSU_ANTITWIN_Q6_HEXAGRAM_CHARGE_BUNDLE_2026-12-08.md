# PSU–Anti-Twin Q6 Hexagram Charge Bundle

**Date:** 2026-12-08  
**Status:** exact finite algebra + implementation; throat dynamics and physical interpretation OPEN.  
**Branch:** `research/psu-antitwin-q6-hexagram-charge-2026-12-08`

## 1. Purpose and relation to existing work

This note adds the six-line hexagram charge operators to the existing PSU–Anti-Twin two-sheet framework. It is an extension, not a replacement, of:

- `research/PSU_ANTI_TWIN_TWO_SHEET_GEOMETRY_2026-12-07.md`;
- `theorems/T176-q6-two-sheet-configuration-geometry.md`;
- `src/q6_u1_antitwin_electrostatics.py`.

The present module treats Q6 as a 64-state internal carrier on each sheet. It does not identify Q6 with a four-dimensional spacetime mesh. The finite charge spectrum is structural; its interpretation as electric charge remains open.

## 2. State space and conventions

Write a hexagram as (v=(b_0,ldots,b_5)in{0,1}^6), with lower and upper trigrams
[
L=(b_0,b_1,b_2),qquad U=(b_3,b_4,b_5).
]
The bit convention is fixed as (b_i=0mapsto-1) (yin) and (b_i=1mapsto+1) (yang). Thus
[
\tau_i=2b_i-1,quad
S_L=\sum_{i=0}^2\tau_i,quad S_U=\sum_{i=3}^5\tau_i,
]
[
Q_{\rm tot}=S_L+S_U,qquad Q_\Delta=S_L-S_U,qquad
Q_\times=S_LS_U.
]
Also (P=(-1)^{\sum_i b_i}), and (Q_H=\sum_i b_i-3=Q_{\rm tot}/2).

The two-sheet internal state space is
[
\mathcal H_{\rm bundle}=\mathbb C^{64}\otimes\mathbb C^2_{\rm sheet},
\qquad \dim\mathcal H_{\rm bundle}=128.
]
The ordered sheet basis is ((+, -)=(\mathrm{PSU},\mathrm{Anti!-!Twin})). This is a finite-dimensional internal bundle/doublet, not a claim that the two sheets are independent spacetime manifolds.

## 3. Three distinct involutions

### 3.1 Sheet exchange

On the sheet factor define
[
J_{\rm sheet}=I_{64}\otimes\tau_1,qquad
Q_{\rm sheet}=q_0 I_{64}\otimes\tau_3.
]
Then, exactly,
[
J_{\rm sheet}^2=I,qquad
J_{\rm sheet}Q_{\rm sheet}J_{\rm sheet}^{-1}=-Q_{\rm sheet}.
]
This is the sheet-odd doublet generator already used in the two-sheet specification. (q_0) is a scale parameter, not fixed by Q6.

### 3.2 Internal trigram exchange

Define (T_{\rm hex}|L,U\rangle=|U,L\rangle). Then
[
T_{\rm hex}^2=I_{64}.
]
For the four reference subspaces (K,1,2,M), with dimensions (1,7,7,49),
[
T_{\rm hex}P_KT_{\rm hex}^{-1}=P_K,quad
T_{\rm hex}P_1T_{\rm hex}^{-1}=P_2,quad
T_{\rm hex}P_2T_{\rm hex}^{-1}=P_1,quad
T_{\rm hex}P_MT_{\rm hex}^{-1}=P_M.
]
The charge operators transform as
[
T_{\rm hex}Q_{\rm tot}T_{\rm hex}^{-1}=Q_{\rm tot},quad
T_{\rm hex}Q_\Delta T_{\rm hex}^{-1}=-Q_\Delta,quad
T_{\rm hex}Q_\times T_{\rm hex}^{-1}=Q_\times.
]
For (Q_{\rm sec}=P_1-P_2), one has (T_{\rm hex}Q_{\rm sec}T_{\rm hex}^{-1}=-Q_{\rm sec}).

### 3.3 Yin/yang complement

The bit complement (C|b_0\ldots b_5\rangle=|1-b_0,\ldots,1-b_5\rangle) sends
[
S_L\mapsto-S_L,quad S_U\mapsto-S_U,quad
Q_{\rm tot}\mapsto-Q_{\rm tot},quad Q_\Delta\mapsto-Q_\Delta,
quad Q_\times\mapsto Q_\times.
]
Since there are six bits, (P=(-1)^{\sum b_i}) is unchanged. This complement maps the all-yin reference to all-yang and does not preserve the chosen (1+7+7+49) partition. It is not the sheet exchange and not the trigram exchange.

The combined operation (T_{\rm hex}\otimes\tau_1) may be studied as a *twisted* sheet exchange, but it is a separate model choice. It must not be silently identified with (J_{\rm sheet}).

## 4. Spectral facts

For (Q_{\rm tot}), the exact eigenvalues and multiplicities are
[
(-6,-4,-2,0,2,4,6),qquad (1,6,15,20,15,6,1).
]
For each trigram magnetization (S_L,S_U), the eigenvalues are ((-3,-1,1,3)) with multiplicities ((1,3,3,1)). These statements follow directly from the six independent binary labels. The code returns the full diagonal arrays and projectors.

The orthogonal projectors satisfy
[
P_K+P_1+P_2+P_M=I_{64},qquad
(\operatorname{rank}P_K,\operatorname{rank}P_1,
\operatorname{rank}P_2,\operatorname{rank}P_M)=(1,7,7,49).
]

## 5. Dynamics and the interface selection rule

For a two-sheet Hamiltonian
[
H=\begin{pmatrix}H_+&\kappa W\\
\kappa W^\dagger&H_-\end{pmatrix},
qquad
Q=\begin{pmatrix}Q_+&0\\0&Q_-\end{pmatrix},
]
the exact condition for conservation of (Q) is
[
[H,Q]=0.
]
In particular, the off-diagonal interface block must satisfy
[
\boxed{Q_+W-WQ_-=0.}
]
This is the charge-intertwiner/selection rule. It is not enough to connect equal-index vertices: (W) must intertwine the chosen charge representations. If (Q_+=Q_-=Q_{\rm tot}), this requires (W) to preserve total hexagram charge. If the chosen conserved generator is sheet-odd, a generic sheet-mixing term will violate conservation; the correct selection rule must be checked rather than assumed.

For unitary Schrödinger evolution,
[
i\hbar\partial_t|\Psi\rangle=H|\Psi\rangle,
quad [H,Q]=0
\quad\Longrightarrow\quad
\frac{d}{dt}\langle Q\rangle=0.
]
This is a conditional theorem: it proves conservation only after a concrete (H) and (Q) satisfying the commutator condition have been specified.

## 6. Hodge/FEEC gluing at the throat

Each Q6 sheet has its own finite cochain complex
[
C^0_\pm\xrightarrow{D^0_\pm}C^1_\pm
\xrightarrow{D^1_\pm}C^2_\pm,
\qquad D^1_\pm D^0_\pm=0.
]
The direct sum of two disconnected copies also satisfies (D^1_{\rm disj}D^0_{\rm disj}=0), but it has no interface coupling. To represent the throat, one must add interface degrees of freedom and incidence maps. The resulting block matrices must be built from a declared cell complex (or a chain mapping cone / pushout construction), not guessed by appending arbitrary matrix blocks.

Required exact checks for the glued complex:
1. every interface edge has a declared orientation and endpoints;
2. every interface 2-cell has a closed oriented boundary;
3. (D^1_{\rm glued}D^0_{\rm glued}=0) exactly over integers;
4. the sheet-exchange action is a chain map (or a declared chain anti-map);
5. the charge intertwiner commutes with the chosen cochain/Hodge operators when that is required by the dynamics.

Until these data exist, only the two separate sheet complexes and their direct sum are certified. A physical throat or wormhole is not established by (D^1D^0=0) alone.

## 7. Spinorial 720-degree condition

The 64-dimensional hexagram label space does not, by itself, specify a representation of (Spin(3)) or (Spin(1,3)). A spinorial lift requires explicit generators (J_i), their commutation relations and a representation (U) such that, for a (2\pi) rotation,
[
U(2\pi)\ne I,qquad U(4\pi)=I.
]
The sheet involution (J_{\rm sheet}) is not automatically the central (2\pi) spin rotation. The spinorial construction in the existing PSU/Q6 programme must be coupled by an explicit intertwiner and tested independently.

## 8. Implementation and audit

Implementation:
- `src/psu_antitwin_q6_hexagram_charge.py`: exact 64-state diagonal operators, four projectors, trigram-swap permutation, two-sheet exchange, interface intertwiner residual;
- `tests/test_psu_antitwin_q6_hexagram_charge.py`: tests of dimensions, involutions, projector ranks, operator parities and interface selection rule.

Run:
```bash
pytest -q tests/test_psu_antitwin_q6_hexagram_charge.py
```

The audit is intentionally limited to exact finite algebra. It does not claim:
- an experimentally calibrated elementary charge;
- a Maxwell/QED continuum limit;
- a conserved physical charge without a specified Hamiltonian;
- a completed throat cell complex;
- a Lorentzian wormhole, a stable solution, or a 720-degree spin representation.

## 9. Epistemic register

| Statement | Status |
|---|---|
| 64-state hexagram operators and finite spectra | EXACT |
| (1+7+7+49) orthogonal sector decomposition | EXACT |
| Trigram exchange involution and operator parities | EXACT |
| Independent two-sheet exchange and sheet-odd τ₃ | EXACT |
| Interface charge selection rule (Q_+W=WQ_-) | EXACT algebraic condition |
| Charge conservation for a specified (H) satisfying ([H,Q]=0) | CONDITIONAL THEOREM |
| Throat-glued FEEC complex | OPEN |
| PSU/Anti-Twin physical interpretation of the charge labels | OPEN |
| 720-degree spinorial lift from this bundle | OPEN |

**Bottom line:** Q6 now supplies an exact internal hexagram-charge algebra for the PSU–Anti-Twin doublet. The two-sheet structure, trigram exchange and yin/yang complement are explicitly separated. The next physical milestone is not another relabeling of charges: it is a throat coupling (W), together with a cell-level interface complex, that passes both the charge-intertwining and (D^1D^0=0) audits.
