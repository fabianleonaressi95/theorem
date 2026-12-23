# T316 — Product cube/octahedron duality and Koszul signs

## Scope

This audit takes the signed local duality of PR #1750 and forms the Cartesian product of two copies. It is an exact cellular calculation on the product of two cube boundaries, hence on a cellulation of **S² × S²**. It is not the boundary of the 6-cube (which is S⁵), and it does not identify this product complex with the full 6-cube chain complex.

## Product cells

Each factor has primal cell counts (8, 12, 6) in dimensions 0, 1, 2. The product has the convolution f-vector

\[
(8,12,6)*(8,12,6)=(64,192,240,160,36).
\]

The dual product has reversed counts (36,160,240,192,64). In particular, its 64 dual 4-cells correspond to the 64 primal product 0-cells.

## Orientation and Koszul signs

Write a product cell as σᵖ × τᵠ, and order the ambient orientation as the left factor followed by the right factor. To make
\[
\operatorname{or}(σ×τ)\wedge\operatorname{or}(σ^*×τ^*)
=\operatorname{or}(S²×S²),
\]
the product dual cell orientation must include the shuffle factor
\[
h(p,q)=(-1)^{q(2-p)}.
\]

The local dual boundary in each factor raises the primal index by one. With the product dual-cell orientation above, the two contributions become:

- left-factor contribution: multiplied by \((-1)^q\);
- right-factor contribution: multiplied by \(+1\).

Equivalently, the usual tensor Koszul sign on the right factor is cancelled by the orientation shuffle. This is the sign audit; it is not permissible to replace it by an unsigned tensor product.

The script constructs all product dual boundary matrices and checks their exact integer entries and the three consecutive compositions \(\partial^2=0\). It reuses the signed local matrices from PR #1750 rather than recomputing the earlier homology or Hom audits.

## Classification

**EXACT_CERTIFICATE:** product cell counts, the stated orientation shuffle, the factorwise Koszul signs, and the product dual boundary condition for this specified product cellulation.

**Not claimed:** a chain equivalence with the boundary of the 6-cube, a global chain identification of the 64 Q6 states, or a physical interpretation.

## Reproduction

\`\`\`bash
python scripts/audits/t316_q6_product_koszul_duality.py
python -m unittest tests.test_t316_q6_product_koszul_duality -v
\`\`\`

Python standard library only.
