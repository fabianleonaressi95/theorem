# T346 — Cokernel-annihilator integral lift and a section avoiding 11

Let \(P:\mathbb Z^{15}\to\mathbb Z^9\) be the full-row-rank pairing map. Let \(D=|\operatorname{coker}P|\), computed as the exact index of its column lattice. The T342 invariant factors give an order with no prime factor 11.

The Smith decomposition \(A=S P T\), with \(S,T\) unimodular, gives an integer matrix \(X\) satisfying \(P X=D I_9\): in Smith coordinates, each diagonal invariant divides \(D\), so the coordinates of \(S(DI_9)\) divide exactly. Hence \(R=X/D\) satisfies \(P R=I_9\).

## Exact checks

- Reconstruct \(P\) from the T343 pairing data.
- Compute the Smith decomposition with unimodular transformations and verify \(A=S P T\).
- Verify \(P X=D I_9\) over the integers and \(P R=I_9\) over the rationals.
- Verify that the common denominator of \(R\) divides \(D\).
- Compute the index of \(\mathbb Z^{15}+R\mathbb Z^9\) over \(\mathbb Z^{15}\) by exact Hermite normal form.
- Check that both the section denominator and this overlattice index have 11-adic valuation zero.

## Epistemic boundary

**EXACT_CERTIFICATE:** integer lift, rational right inverse, and prime-11 exclusion for this explicitly constructed section and its generated overlattice.

**NONCANONICAL:** Smith transformations and the choice of free Smith coordinates do not define a preferred geometric section.

**OPEN:** geometric/functorial canonicity and any interpretation of the alternative overlattice beyond the exact lattice construction.
