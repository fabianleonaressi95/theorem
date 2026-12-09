# Q6 two-sheet geometric ZPE: finite spectral audit

**Status: NUMERICALLY VERIFIED finite model; physical interpretation OPEN.**

This note replaces the earlier ad hoc scalar splitting parameter with geometric
data on the two sheets. It defines a reproducible finite-dimensional model.
It does **not** claim a derivation of the observed cosmological constant, a
continuum quantum field theory, supersymmetry, or Sakharov-induced gravity.

## 1. Base graph and massless reference

Let Q6 be the 6-cube graph, with 64 vertices and 192 unoriented edges. Its
combinatorial Laplacian has eigenvalues 2k with multiplicity binom(6,k).
For a massless scalar oscillator model, omitting the zero-frequency constant
mode, the reference coefficient is

\[
C_{Q6}=\frac12\sum_{k=1}^{6}\binom{6}{k}\sqrt{2k}
=76.16962533862151\ldots
\]

Thus E_ZPE = hbar * Omega * C_Q6 for this explicitly chosen normalization.

## 2. Discrete connection and coframe proxy

For each oriented edge x -> x+e_i (where x_i=0), assign a U(1) link variable

\[
U_i(x)=\exp(i\alpha_i(x)),\qquad
\alpha_i(x)=\sum_{j>i}F_{ij}x_j .
\]

The elementary i,j plaquette holonomy is exp(-i F_ij) in the orientation
convention of the implementation. Hence F_ij is a discrete curvature/flux
parameter, not a freely varying vertex potential.

Use a diagonal coframe proxy with edge lengths ell_i = exp(sigma_i).
The corresponding conductance is w_i = ell_i^{-2} = exp(-2 sigma_i).
This is an anisotropic metric proxy; it is not yet a full discrete tetrad or
Cartan connection.

The Hermitian magnetic graph Laplacian is assembled as a weighted incidence
operator D_U^* W D_U. The regulated positive operator on sheet s is

\[
K_s=L_{U_s,w_s}+\mu^2 I,\qquad \mu>0.
\]

The regulator makes all 64 eigenfrequencies positive and avoids ambiguity
from the constant mode. The regulated ZPE proxy is

\[
E_s=\frac{\hbar\Omega}{2}\operatorname{Tr}\sqrt{K_s}.
\]

## 3. Two-sheet grading and geometric residual

For the sheet grading Gamma = diag(+I_64,-I_64), define

\[
E_{res}=\frac{\hbar\Omega}{2}
\left(\operatorname{Tr}\sqrt{K_+}
-\operatorname{Tr}\sqrt{K_-}\right).
\]

If the two sheets have identical connection and coframe data, this residual
vanishes exactly. A nonzero residual therefore requires a genuine difference
in gauge-invariant geometric data (for example, different plaquette holonomies
or edge metric weights).

An important no-go check is included: for this complex scalar U(1) model,
L_A and L_{-A} are isospectral by complex conjugation. Merely assigning
opposite abelian connections does **not** generate a ZPE imbalance. The
sample instead uses different flux magnitudes and different anisotropic
coframe weights on the two sheets.

For a small Hermitian perturbation K_±=K_0±δK, functional calculus gives

\[
E_{res}=\frac{\hbar\Omega}{2}
\operatorname{Tr}(K_0^{-1/2}\delta K)
+O(\|\delta K\|^3)
\]

when the perturbation is sufficiently small and K_0 is strictly positive.
The expression is a first variation of the finite spectral functional.

## 4. Reproducible sample and checks

Run:

~~~bash
python3 audits/q6_geometric_zpe.py
~~~

With mu=0.25, hbar=Omega=1, and the explicit sample flux/coframe values
in the script, the expected output (rounded) is:

- E_plus = 76.913236826125
- E_minus = 76.671992084801
- E_res = 0.241244741323

The audit checks:
1. Q6 vertex and edge counts;
2. the exact-spectrum reference coefficient;
3. Hermiticity and positivity of the regulated operators;
4. exact cancellation for identical sheet data;
5. isospectrality under U(1) charge conjugation A -> -A;
6. a nonzero residual for the stated unequal geometric data.

## 5. Epistemic limits and next work

**Numerically verified:** the finite matrix construction and the listed spectral
identities/checks, to floating-point tolerance.

**Conditional/model-dependent:** interpreting sigma_i as a coframe proxy and
F_ij as a discrete U(1) curvature background.

**Open:** a full non-Abelian or Cartan connection; torsion and coframe transport
on Q6 faces; a principled dynamics selecting the two sheet geometries; a
continuum limit with controlled spectral convergence; renormalization of the
vacuum functional; identification of bosonic/fermionic sectors and a genuine
supersymmetry algebra; derivation of the Einstein-Hilbert term and a finite
cosmological term from the same effective action.

In particular, this finite graph residual is not a prediction for dark energy.
The regulator and normalization are model choices and must be replaced by a
continuum-consistent renormalization prescription before physical comparison.
