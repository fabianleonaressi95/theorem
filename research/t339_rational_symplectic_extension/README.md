# T339 — Rational symplectic extension of the marked Hesse carrier

## Question

Can the T338 cellular torus action, already identified with the T336
marked hyperbolic plane, be extended from that plane to the full
18-dimensional rational symplectic space (B^1\oplus B^2)?

## Construction

Use the perfect rational pairing (B^1\times B^2\to\mathbb Q) from
T326 and the T336 marked pair (e=(u,0)), (f=(0,\beta)), with
\(\langle u,\beta\rangle=1\). The ambient alternating form is

\[
\Omega((x,\alpha),(y,\gamma))
=\langle x,\gamma\rangle-\langle y,\alpha\rangle.
\]

The marked plane (H=\mathbb Qe\oplus\mathbb Qf) is nondegenerate.
Consequently

\[
B^1\oplus B^2=H\oplus H^{\perp_\Omega},
\qquad \dim H^{\perp_\Omega}=16.
\]

In a rational symplectic basis adapted to this decomposition, define

\[
\widetilde M_i=M_i\oplus I_{16}.
\]

The audit uses exact integer/rational arithmetic on the resulting
18-by-18 matrices and checks:

- \(\widetilde M_i^T\Omega\widetilde M_i=\Omega\);
- restriction to (H) is exactly the corresponding T334 matrix;
- the 16-dimensional symplectic complement is fixed pointwise;
- the ordered product \(\widetilde M_1\widetilde M_3
  \widetilde M_2\widetilde M_4=I_{18}\).

## Classification and boundary

**EXACT_RATIONAL_SYMPLECTIC_EXTENSION_RELATIVE_TO_MARKING:** every
T334 generator extends to the full rational symplectic vector space
by acting on the marked plane and trivially on its symplectic
orthogonal complement. This is a genuine 18-dimensional extension,
not merely a 2-dimensional carrier calculation.

**INTEGRAL_IN_ADAPTED_SPLITTING:** the displayed matrices have integer
entries in the adapted splitting.

**OPEN:** T336 certifies the rank-two lattice \(\mathbb Ze\oplus
\mathbb Zf\), but does not provide an integral unimodular basis for
the full 18-dimensional ambient lattice compatible with
\(H\oplus H^\perp\). Therefore integrality in the original T326
ambient basis is not claimed. Nor does this construction derive
monodromy from the face ring, triangulation, or a canonical
Gauss–Manin connection. The extension depends on the T336 marking
and the chosen complementary splitting.

T339 therefore closes the linear-algebraic extension problem over
\(\mathbb Q\), while leaving the arithmetic-lattice and naturality
problems open.

## Reproduction

\`\`\`bash
python scripts/audits/t339_rational_symplectic_extension.py
python -m unittest discover -s tests -p 'test_t339_*.py' -v
\`\`\`
