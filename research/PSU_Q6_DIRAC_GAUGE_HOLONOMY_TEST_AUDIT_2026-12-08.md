# Q6 Dirac test-strength audit: local SU(2), face holonomy, and Wilson form

**Status:** test-only strengthening on top of the two-sheet Q6 Dirac branch. The tests do not upgrade the physical scope of the operator.

## Corrections to weak tests

The former mode-decomposition test contained a tautological assertion comparing the literal tuple (1,7,7,49) with itself. It now constructs the four tensor-product projectors P00=P0⊗P0, P70=P7⊗P0, P07=P0⊗P7, P77=P7⊗P7, where P0 projects onto the constant trigram mode and P7=I−P0. The test checks ranks 1,7,7,49, that the corresponding columns of the returned basis lie in the correct ranges, pairwise orthogonality, and completeness.

The Wilson positivity test now extracts the Wilson contribution from the assembled Hamiltonian, W=H(rW=1)−H(rW=0), with other parameters held fixed. It checks Hermiticity and the smallest eigenvalue, rather than testing only a separately coded sum of edge squares.

## Local SU(2) gauge and all square faces

For a stored edge transporter U(i<-j), with i<j, a vertex gauge transformation g_v in SU(2) acts as U'(i<-j)=g_i U(i<-j) g_j†. The tests construct independent deterministic random SU(2) matrices at all 64 vertices, transform every link on both sheets, and verify on all 240 square faces per sheet that the face holonomy obeys H'_f=g_v0 H_f g_v0†. They also verify unitarity and determinant one for the resulting face holonomies.

The assembled Wilson operator is extracted by the same subtraction H(1)-H(0), and its local gauge covariance is tested with the same vertex transformation, applied identically to both sheets. Using the same gauge transformation on both sheets is deliberate: the current inter-sheet coupling is proportional to the identity and does not include an independent bifundamental link field.

## Explicit limitation: kinetic Dirac term

These tests do NOT claim full local Spin(3) covariance of the complete Dirac-Wilson Hamiltonian. The kinetic term contains fixed ambient matrices alpha·n_ij. Under a local change of spin frame, the tetrad/edge-frame data entering these matrices must transform along with the spinor and connection. The current API transforms the SU(2) links but does not yet accept vertex-frame/tetrad transformations. Claiming full local covariance of the complete kinetic operator would therefore be premature.

The next implementation gate is to carry a local orthonormal frame (or equivalent tetrad data) at vertices/edge midpoints, transform it consistently, and verify the full Dirac operator covariance. Until then, the established tests cover local gauge covariance of SU(2) link transport, conjugacy covariance of all 240 face holonomies, local gauge covariance and positive semidefiniteness of the assembled Wilson contribution, and the exact 1+7+7+49 projective decomposition. They do not establish a continuum limit, no-doubling theorem, intrinsic horizon Dirac operator, or full Spin(1,3) covariance.
