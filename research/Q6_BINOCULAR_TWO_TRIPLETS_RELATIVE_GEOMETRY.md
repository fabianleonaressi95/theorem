# Dossier 23 — Supplement D: binocular geometry on the two Q6 Majorana triplets

**Parent:** PR #2019, Hodge-compatible singlet-pair code.  
**Purpose:** insert the binocular observer layer before the Lorentz-boost/Rindler stage.  
**Status:** exact frame-geometry identities; identification with biological vision and a Clifford realization of the relative pose remain CONDITIONAL/OPEN.

## 1. The two triplets are already present

Use the existing six Majoranas, without changing their Jordan–Wigner representation:
\[
\Gamma_{\rm L}=(\gamma_1,\gamma_2,\gamma_3)^T,
\qquad
\Gamma_{\rm R}=(\gamma_4,\gamma_5,\gamma_6)^T.
\]
The observer rotation previously constructed acts diagonally:
\[
\Gamma_{\rm L}\mapsto S\Gamma_{\rm L},\qquad
\Gamma_{\rm R}\mapsto S\Gamma_{\rm R},
\qquad S\in SO(3),
\]
or \(\rho(S)=\operatorname{diag}(S,S)\). This is a genuine representation on the six-dimensional Majorana vector space. It does **not**, by itself, prove that the two triplets are physically the left and right eyes.

## 2. Relative orientation is a separate invariant

Let \(R_{\rm L},R_{\rm R}\in SO(3)\) describe the two eye-frame orientations relative to a common spatial frame. Under a common change of spatial frame \(S\),
\[
R_{\rm L}\mapsto SR_{\rm L},\qquad
R_{\rm R}\mapsto SR_{\rm R}.
\]
Therefore
\[
\boxed{Q_{\rm bin}=R_{\rm L}^{-1}R_{\rm R}}
\]
is unchanged. It is the relative orientation, not a second copy of the common rotation. The six-dimensional diagonal representation supplies the two vector channels; \(Q_{\rm bin}\) is additional relational data.

## 3. Baseline and exact triangulation equations

Let the eye positions be \(r_{\rm L},r_{\rm R}\), the baseline be
\[
b=r_{\rm R}-r_{\rm L},
\]
and a scene point be \(P\). Define unit sight directions in the respective local eye frames:
\[
u_{\rm L}^{\rm L}
=R_{\rm L}^{-1}\frac{P-r_{\rm L}}{|P-r_{\rm L}|},
\qquad
u_{\rm R}^{\rm R}
=R_{\rm R}^{-1}\frac{P-r_{\rm R}}{|P-r_{\rm R}|}.
\]
The baseline expressed in the left frame is \(b_{\rm L}=R_{\rm L}^{-1}b\). Since the right sight direction, expressed in the left frame, is \(Q_{\rm bin}u_{\rm R}^{\rm R}\), the two rays intersect exactly when there are positive ranges \(\lambda_{\rm L},\lambda_{\rm R}\) such that
\[
\boxed{
\lambda_{\rm L}u_{\rm L}^{\rm L}
-\lambda_{\rm R}Q_{\rm bin}u_{\rm R}^{\rm R}
=b_{\rm L}.
}
\]
This is the calibrated two-ray geometry underlying triangulation. It makes clear that relative orientation alone is insufficient: the baseline is also required. Degenerate/near-parallel rays make depth poorly conditioned; no universal depth formula is asserted without camera calibration and scene assumptions.

Under a common spatial rotation, \(Q_{\rm bin}\), \(b_{\rm L}\), and both local ray directions are unchanged. Thus the equation is independent of the arbitrary common spatial frame.

## 4. What the Majorana representation does and does not encode

The diagonal action \(\operatorname{diag}(S,S)\) is the correct representation-theoretic carrier for two coupled vector channels. Cross-channel bilinears
\[
C_{ij}=i\gamma_i\gamma_{j+3}
\]
transform in the tensor product of the two vector representations. They are candidate algebraic observables for relational couplings between the channels.

However, no identification \(Q_{\rm bin}\leftrightarrow C_{ij}\), no specific bilinear coupling Hamiltonian, and no left/right biological interpretation follows from the representation alone. A geometric construction must specify how the relative frame and baseline are encoded, then verify covariance and compatibility with the already-defined Hodge complex structure, CSS isometry, logical operators, and stabilizers. This remains OPEN.

The Hodge complex structure pairs the two triplets componentwise:
\[
J_H\gamma_i=\gamma_{i+3},\qquad
J_H\gamma_{i+3}=-\gamma_i.
\]
Because the same \(S\) acts on both triplets, \(\operatorname{diag}(S,S)\) commutes with \(J_H\). This is the exact compatibility already established; it is not yet a derivation of binocular perception.

## 5. Three levels before Lorentz boosts

1. **Common observer frame:** one spatial \(SO(3)\) acting diagonally on the two triplets.
2. **Binocular frame:** two eye frames, their invariant relative orientation \(Q_{\rm bin}\), and the baseline \(b_{\rm L}\); calibrated ray geometry gives triangulation.
3. **Spacetime observer:** a tetrad and Lorentz connection, including boosts. This is the next stage, not an assumption built into the binocular construction.

## 6. Epistemic status

| Statement | Status |
|---|---|
| Six Majoranas carry the diagonal \(SO(3)\) representation \(3\oplus3\) | EXACT |
| \(Q_{\rm bin}=R_{\rm L}^{-1}R_{\rm R}\) is invariant under common left rotations | PROVED |
| Baseline and ray-intersection equation above | EXACT Euclidean geometry |
| Diagonal \(SO(3)\) commutes with the componentwise Hodge complex structure | EXACT |
| Cross-channel bilinears transform as a two-vector tensor | EXACT representation theory |
| The two triplets physically represent left/right eyes | CONDITIONAL |
| A specific encoding of \(Q_{\rm bin}\) and baseline in Q6/Clifford operators | OPEN |
| Compatibility of that encoding with the 192-qubit stabilizer code, logical sector, Fano/Singer and BBGN | OPEN |
| Lorentz boosts/Rindler extension | DEFERRED until the binocular layer is audited |

The optical/biological interpretation is a research hypothesis, not a proved identification. The present supplement fixes the geometry and the order of work without changing the existing Majorana frame or claiming a new logical qubit.
