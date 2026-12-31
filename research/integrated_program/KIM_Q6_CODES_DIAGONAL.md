# KIM_Q6_CODES_DIAGONAL — Diagonal-Coherent Codes, 64 States & Adiprasito–Kim Map

**Sources:** `BBGN-Research/dossiers/bridges/BRIDGE_03_KIM_DIAGONAL_COHERENT_CODES.md`, `scripts/audits/q6_bridge03_diagonal_coherent_codes.py`, `tests/test_q6_bridge03_diagonal_coherent_codes.py` (`EXACT_CERTIFICATE` + `PROVED`).

## 1. Binary 64 States, Diagonal $\Delta$, and $[6,3,3]$ / $[8,4,4]_2$ / $[9,4,3]_2$ / $[8,5,3]_3$
- **64 states:** $Q_6 = (\mathbb{F}_2)^6 = \mathbb{F}_2^3 \oplus \mathbb{F}_2^3$, with diagonal $\Delta_3 = \{(u,u) : u \in \mathbb{F}_2^3\}$ ($|\Delta_3|=8$).
- **Certified Kim 2026 Problem Solutions (`PROVED` + `EXACT_CERTIFICATE`):**
  - **Problem 6.32 ($q$-ary, $d=3$):** $M_q(A,\varepsilon) = \begin{pmatrix} A & -A \\ \varepsilon & \varepsilon+\mathbf{1} \end{pmatrix}$ with $2\varepsilon_i+1 \neq 0$; `EQC-1` $[8,5,3]_3$ (`243` words, $|C\cap\Delta_4^{(3)}|=27=3^3$).
  - **Problem 6.30 ($d=4$):** Even-weight normal form $[8,4,4]_2$ (`16` words, $|C\cap\Delta_4|=8=2^3$). Case $d \ge 5$ remains **`OPEN`**.
  - **Problem 6.31 ($k\ge 3$ copies):** Zero-sum $k$-block parity check $[9,4,3]_2$ (`16` words, $|C\cap\Delta_3^{(3)}|=8=2^3$).
- **Deep holes & covering radius:** Binary parity-check codes on $Q_6$ have covering radius $R_{\mathrm{cov}}$ and coset leaders (deep holes) determined by syndrome cosets; these are **coding-theoretic** metric invariants under Hamming distance, **not** geometric triangulations or spinors.

## 2. Explicit Combinatorial Map to Adiprasito Structures (No Dimension-Only Conflation)
- **Codewords $\to$ Stanley–Reisner / Subcomplexes:** A linear subcode $C \subset \mathbb{F}_2^6$ selects a vertex subset $V_C \subset V(Q_6)$ inducing a subcomplex $Q_6[V_C]$; parity-check cosets $\mathbf{x} + C$ partition $V(Q_6)$ into $2^{6-\dim C}$ isometric coset fibres.
- **Diagonal $\Delta_m \to$ Suspension / Mirror:** The diagonal $\Delta_3 \subset Q_6$ is the fixed-point locus of the channel-swap involution $(L, R) \mapsto (R, L)$ (distinct from the antipodal map $J(v)=63-v$ which has **no** fixed points on $Q_6$).
- **Obstruction (`EXACT_CERTIFICATE`):** A binary linear code $C \subset \mathbb{F}_2^6$ does not automatically form a PL sphere or satisfy Adiprasito's railway (5′)–(6′) without an explicit ambient triangulation and homology-injection proof.
