# RGS–IDEAL: antipodal Z2 decomposition of the Q6 cochain complex

**Status:** exact finite combinatorial/operator-algebra result. No physical PSU–Anti-Twin interpretation is asserted.

## 1. Signed antipodal action

Represent a k-cell by a free-coordinate mask \(F\) and fixed bits on its complement. Use the canonical orientation in increasing coordinate order. The antipodal map complements all fixed bits and reverses each free coordinate. Its oriented action is therefore
\[
J_k(c)=(-1)^k J(c)_{\rm unoriented}.
\]
This gives a signed permutation matrix on each cellular chain/cochain degree. It is an orthogonal involution:
\[
J_k^2=I,\qquad J_k^T J_k=I.
\]

## 2. Chain and cochain compatibility

With the standard cubical boundary,
\[
\partial_kJ_k=J_{k-1}\partial_k.
\]
For the induced cellular coboundary \(d_k=\partial_{k+1}^T\), orthogonality gives
\[
J_{k+1}d_k=d_kJ_k.
\]
The audit checks both identities exactly, column by column, over integer coefficients.

Because \(J\) is orthogonal and commutes with \(d\), it also commutes with the adjoint \(\delta=d^T\), each cellular Hodge Laplacian
\[
\Delta_k=d_{k-1}\delta_k+\delta_{k+1}d_k,
\]
and the total Hodge–Dirac operator \(D=d+\delta\) on \(\bigoplus_k C^k(Q_6)\).

## 3. Exact sector dimensions

Over a field of characteristic different from two, define
\[
P_\pm=\frac12(I\pm J).
\]
These are complementary orthogonal idempotents, and their images form invariant subcomplexes because \(Jd=dJ\).

The exact dimensions are:

| k | dim C^k | dim C^k_+ | dim C^k_- |
|---:|---:|---:|---:|
| 0 | 64 | 32 | 32 |
| 1 | 192 | 96 | 96 |
| 2 | 240 | 120 | 120 |
| 3 | 160 | 80 | 80 |
| 4 | 60 | 30 | 30 |
| 5 | 12 | 6 | 6 |
| 6 | 1 | 1 | 0 |

The trace of \(J_k\) is zero in degrees 0 through 5 and one in degree 6. The top cell is fixed as an unoriented cell and has orientation sign \((-1)^6=+1\).

The alternating dimensions give
\[
\chi(C^*_+)=1,\qquad \chi(C^*_-)=0.
\]
These Euler characteristics are checks, not a computation of the individual cohomology groups. Since the full cubical complex is contractible, its cohomology is one-dimensional in degree zero; the constant class is even. It follows that the odd subcomplex is acyclic and the even subcomplex has the single degree-zero cohomology class.

## 4. Reproducible exact audit

Run:
\[
\texttt{python audits/rgs\_ideal\_q6\_cochain\_sectors.py}
\]
and
\[
\texttt{python -m pytest tests/test\_rgs\_ideal\_q6\_cochain\_sectors.py -q}.
\]

The script verifies cell counts, involution, chain-map and cochain-map identities, sector dimensions, and Euler characteristics using integer arithmetic only.

## 5. Interpretation boundary and next gate

**Established:** a canonical antipodal \(\mathbb Z_2\)-action on the entire cubical cochain complex; exact even/odd invariant subcomplexes; commutation with \(d\), its adjoint, the Hodge Laplacian and Hodge–Dirac operator.

**Not established:** that these eigenspaces are physical PSU and Anti-Twin sheets, that they coincide with the previously proposed gauge-fluid sectors, or that a continuum Lorentzian/gauge theory follows.

The next meaningful comparison is to import the actual PSU/Anti-Twin chain or cochain operators and test whether their sheet-exchange operator is conjugate to this canonical \(J\), degree by degree. If not, the discrepancy must be recorded rather than repaired by relabelling.
