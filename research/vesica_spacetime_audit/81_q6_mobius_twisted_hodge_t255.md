# T255 — Möbius sign holonomy as a twisted Hodge spectrum

Date: 2026-12-19.

This note records the finite spectral bridge following T254.

## Exact finite model

On the 12-cycle, choose a rank-one real local system with edge transports +1 on eleven edges and -1 on the closing edge. Its holonomy is -1. The twisted coboundary D has diagonal entries -1, forward-edge entries +1 except for the closing edge, which is -1. The graph Hodge Laplacians are D*D and DD*. In this model both are the same 12 by 12 integer matrix.

The connected cover C24 -> C12 has deck involution j -> j+12. The C24 graph Laplacian splits into two 12-dimensional deck eigenspaces. The even sector is the ordinary periodic C12 Laplacian; the odd sector is the twisted C12 Laplacian. Their exact characteristic polynomials are respectively
- 2(T_12(1-x/2)-1), with a zero mode;
- 2(T_12(1-x/2)+1), with constant term 4 and no zero mode.

Thus the Möbius sign is spectrally visible in the finite graph model. The exact audit and tests are in scripts/audits/q6_mobius_twisted_hodge_t255.py and tests/test_q6_mobius_twisted_hodge_t255.py.

## Scientific chain

Möbiusons in chiral nematic liquid crystals motivate the director identification n ~ -n and its Z2 sign transport. T117–T254 encode a related sign monodromy in a finite simplicial setting. T255 supplies the first exact Hodge-spectral realization of that monodromy on the cycle double cover.

The result is intentionally narrower than the proposed unified physical chain:
- it is a graph Hodge Laplacian, not yet the twisted simplicial Laplacian of the full order complex B_6^circ;
- the Weitzenböck curvature term has not been derived;
- the PL Hard Lefschetz theorem and Julius Giesler's toric Hodge work provide separate algebraic-geometric frameworks, not consequences of this graph computation;
- Frolov–Thorne weights and Kerr quasinormal frequencies have not been identified with these finite eigenvalues.

## Next mathematical step

Build the rank-one local coefficient system on the full simplicial complex, specify parallel transport on every oriented edge, verify flatness away from the defect, form the twisted boundary matrices in degrees 0, 1 and 2, and compute the deck-sector Hodge Laplacians with explicitly declared inner products. Only after this should one attempt a discrete Weitzenböck decomposition.
