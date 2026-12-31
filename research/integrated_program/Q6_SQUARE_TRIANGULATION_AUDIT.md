# Q6_SQUARE_TRIANGULATION_AUDIT — Diagonal Splits, Freudenthal & Symmetry Obstruction

**Certificates:**  
- Python: [`scripts/audits/q6_square_triangulation_symmetry_audit.py`](../../scripts/audits/q6_square_triangulation_symmetry_audit.py) (`EXACT_CERTIFICATE`)  
- GAP: verified `|B_6| = 46080`, `|S_6 x C_2| = 1440` (index `32`)  
- Cross-repo reference: `BBGN-Research/dossiers/bridges/BRIDGE_01_square_freudenthal_chain_map.md` (PR #17)

## 1. Two Triangles per Square & Boundary Cancellation
Every cubical square $Q(x; i, j)$ ($i < j$, $x_i = x_j = 0$) of $Q_6$ admits two diagonal splits:
1. **Increasing diagonal (Freudenthal triangulation):** diagonal $(x, x + e_i + e_j)$, triangles $T_1 = [x, x_i, x_{ij}]$ and $T_2 = [x, x_{ij}, x_j]$.
2. **Decreasing diagonal:** diagonal $(x_i, x_j)$, triangles $[x, x_i, x_j]$ and $[x_i, x_{ij}, x_j]$.
In both cases, $\partial(T_1 + T_2) = \partial Q$ cancels the internal diagonal identically over $\mathbb{Z}$ on all **240 squares** (producing **480 triangles** and **240 diagonals**).

## 2. Symmetry Obstruction under $B_6 = (\mathbb{Z}_2)^6 \rtimes S_6$ (`EXACT_CERTIFICATE`)
- **Non-existence of a global $B_6$-equivariant diagonal choice:** Flipping a single coordinate bit $e_i \in (\mathbb{Z}_2)^6$ maps an increasing diagonal $(x, x+e_i+e_j)$ to a decreasing diagonal $(x+e_i, x+e_j)$. Out of all $64$ bit-flip masks in $(\mathbb{Z}_2)^6$, **only** `mask = 0` (identity) and `mask = 63` (global antipode $J$) preserve the set of increasing diagonals globally.
- **Maximal preserving subgroup:** All $720$ coordinate permutations in $S_6$ preserve the increasing-diagonal choice. Therefore, the maximal subgroup of $B_6$ (order $46,080$) preserving the Freudenthal triangulation of $Q_6$ is:
  $$S_6 \times \langle J \rangle \cong S_6 \times C_2 \qquad (\text{order } 1440,\; \text{index } 32 \text{ in } B_6).$$
- **Consequence:** A diagonal choice is **not** canonically invariant under individual bit-flips; any $B_6$-covariant operator on $Q_6$ must either average over both triangulations or stay on the cubical 2-skeleton.
