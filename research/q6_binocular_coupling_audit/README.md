# Q6 binocular diagonal-coupling audit

Status: **NUMERIC**. This is a finite-dimensional computational audit, not a
perceptual or physical theorem.

## Model
States are pairs (l,r) in F_2^3 x F_2^3, encoded by index l + 8r.
The 64 states partition exactly as 1 + 7_L + 7_R + 49_M.

The coupling selector is the diagonal projector P_eq, supported on all eight
states l=r, including (0,0). Thus its nonzero mixed-sector support has seven
states; it must not be described as a seven-state diagonal including the origin.

For lambda=1, H = L_hamming(Q6) + P_eq, where L_hamming is the ordinary
six-dimensional cube-graph Laplacian.

## Reproduction
From this directory:
    python -m pip install numpy
    python q6_binocular_coupling_audit.py
    python -m unittest -v

The script writes q6_binocular_coupling_lambda1.json, including the complete
eigenspectrum, swap-even/odd restrictions, matrix dimension and canonical
matrix SHA-256.

## Provenance and limitations
The matrix is constructed deterministically from the stated bit encoding.
The SHA-256 is over compact JSON serialization of the integer matrix H.
Floating-point eigenvalues are numerical (NumPy eigvalsh), rounded to 9
decimal places for multiplicity grouping.

The swap S(l,r)=(r,l) is an involution and H commutes with S.
The diagonal projector is invariant under the diagonal GL(3,2) action.
The cube Laplacian is not invariant under the full GL(3,2) action because
general invertible linear maps do not preserve Hamming adjacency.

No binocular measurements, Panum calibration, Vieth-Muller mapping, discrete
connection, Cartan holonomy, or Weitzenbock curvature term are implemented.
