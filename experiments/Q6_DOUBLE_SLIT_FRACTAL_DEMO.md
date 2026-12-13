# Q6 / double-slit / branching-tree demonstrator

**Status: NUMERIC (toy model).** This experiment is a reproducible finite-dimensional construction. It does not derive quantum mechanics from Q6, establish a physical PSU–Anti-Twin mechanism, or show that the branching tree is a physical spacetime fractal.

## What is implemented

- Two internal sectors, each with seven complex modes: \(\mathcal H_A=\mathbb C^7\), \(\mathcal H_B=\mathbb C^7\).
- A 14-dimensional direct-sum state space, with a positive-semidefinite, trace-one density matrix.
- A 7 × 7 cross-sector coherence block, containing 49 complex entries.
- A detector model with a continuous decoherence parameter \(\gamma\in[0,1]\).
- A separate deterministic binary recursive tree, whose geometric contraction can be inspected independently of the quantum toy model.

The 49 entries are the cross block of a 14 × 14 density matrix. They are **not** the full density-matrix dimension, and the bookkeeping identity \(64=1+7+7+49\) is not asserted to be a Hilbert-space dimension formula.

## Density matrix

Let \(a,b\in\mathbb C^7\) be normalized mode vectors, and let \(p\in[0,1]\). Define

\[
v_A=\sqrt p\,a,\qquad v_B=\sqrt{1-p}\,b.
\]

The model uses

\[
\rho(\gamma)=
\begin{pmatrix}
v_Av_A^\dagger & \gamma v_Av_B^\dagger\\
\gamma v_Bv_A^\dagger & v_Bv_B^\dagger
\end{pmatrix}.
\]

For real \(0\leq\gamma\leq1\), this matrix is Hermitian, positive semidefinite and has unit trace. Its off-diagonal block is 7 × 7, hence 49 entries. At \(\gamma=0\), the two sectors are block diagonal; at \(\gamma=1\), the cross-sector coherence is maximal for this rank-one construction.

## Detector pattern

For mode-response vectors \(h_A(x),h_B(x)\), the unnormalized detector density is

\[
P_\gamma(x)=
h_A^\dagger\rho_{AA}h_A+
h_B^\dagger\rho_{BB}h_B+
2\operatorname{Re}\left[h_A^\dagger C_\gamma h_B\right].
\]

The script constructs smooth slit envelopes and seven mode-dependent phase responses. It plots the normalized pattern at \(\gamma=1,0.5,0\). This is an illustrative detector map, not a fit to a particular laboratory apparatus.

## Separate branching-tree construction

A binary recursive tree is generated with a fixed branch angle and length contraction \(r\). For an ideal non-overlapping self-similar construction with two copies scaled by \(r\), the similarity-dimension candidate is

\[
D_{\mathrm{sim}}=\frac{\log 2}{\log(1/r)}.
\]

This is **not** a measured Hausdorff dimension of the finite rendered tree. The tree is intentionally separate from the density-matrix dynamics: the current implementation does not derive branching probabilities or branch creation from the quantum state.

## Run

Requirements: Python 3.10+, NumPy and Matplotlib.

~~~bash
python experiments/q6_double_slit_fractal_demo.py --check-only
python experiments/q6_double_slit_fractal_demo.py --output q6_double_slit_fractal_demo.png
~~~

The first command checks trace, Hermiticity, positive semidefiniteness, the 49-entry cross block, affine dependence of the unnormalized detector expression on \(\gamma\), and the expected segment count of the recursive tree. The second command also writes a diagnostic PNG.

## Scope and next falsifiable steps

1. Replace the illustrative mode-response functions with a specified optical propagation model and compare against measured fringe data.
2. Generalize the rank-one coherence block to a full admissible 7 × 7 complex matrix, enforcing positivity of the full 14 × 14 density matrix.
3. Define a physical branching rule and show whether its geometry is self-similar; do not infer a fractal merely from a branching picture.
4. Only after these steps, test whether Q6 adjacency, its 49 mixed modes, and a quantum channel can be related without arbitrary fitted choices.

## Result labels

- **EXACT (within the stated toy model):** matrix dimensions, trace, Hermiticity, positivity for \(\gamma\in[0,1]\), and the 49-entry cross block.
- **NUMERIC:** detector plots and finite tree rendering.
- **OPEN:** physical identification with Q6, PSU–Anti-Twin, actual double-slit experiments, or cosmological expansion.
