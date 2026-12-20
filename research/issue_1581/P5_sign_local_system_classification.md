# Issue #1581 / P5 — Classification of finite Möbius sign systems and double covers

**Status:** EXACT_CERTIFICATE for the finite cellular classification and the stated examples. No physical interpretation is asserted.

## 1. Conventions

Let \(X\) be a finite CW or regular cell complex with cellular cochain groups
\(C^i(X;\mathbb F_2)\).  An oriented 1-cell \(e\) carries a transport sign
\[
s_e\in\{+1,-1\},\qquad s_{\bar e}=s_e .
\]
Write \(x_e\in\mathbb F_2\) for the exponent defined by
\(s_e=(-1)^{x_e}\).  Thus \(x\in C^1(X;\mathbb F_2)\).

A vertex gauge is a map \(y:V(X)\to\mathbb F_2\), acting by
\[
x'_e=x_e+y_{\partial_0e}+y_{\partial_1e}.
\]
This is exactly addition of the cellular coboundary \(\delta_0y\).

The sign system is **flat** when its holonomy around every 2-cell is \(+1\).  In cellular notation,
\[
(\delta_1x)_\sigma=\sum_{e\subset\partial\sigma}x_e=0\qquad
\text{for every 2-cell }\sigma .
\]
Flat sign systems are therefore cellular 1-cocycles.  Two flat systems are gauge-equivalent exactly when they differ by \(\delta_0y\).  Hence
\[
\boxed{\{\text{flat sign systems}\}/\{\text{vertex gauge}\}
   \cong \ker\delta_1/\operatorname{im}\delta_0
   =H^1(X;\mathbb Z_2).}
\]

## 2. Finite algorithm

For a connected 2-complex:

1. Choose a spanning tree \(T\) of the 1-skeleton.
2. Gauge-fix every tree edge to \(+1\).  This representative is unique in its gauge class.
3. The remaining cotree variables are constrained only by the 2-cell equations
   \(\delta_1x=0\).
4. Solve that \(\mathbb F_2\)-linear system.  Its solution space has dimension
   \[
   b_1(X;\mathbb F_2)=|E|-\operatorname{rank}\partial_1-\operatorname{rank}\partial_2 .
   \]
5. There are \(2^{b_1}\) gauge classes.

The associated double cover has fibre \(\{\pm1\}\) over each vertex.  Across an edge with exponent \(x_e\), the two sheets are joined with the swap rule
\[
(v,s)\sim (w,s\oplus x_e).
\]
For a flat system on a connected base, the cover is connected iff the class \([x]\in H^1(X;\mathbb Z_2)\) is nonzero; if \([x]=0\), the cover has two components.

## 3. Certified examples

### 3.1 Cycle \(C_{12}\) and its double cover

For \(C_{12}\), \(H^1(C_{12};\mathbb Z_2)\cong\mathbb Z_2\).  There are two gauge classes:

- even number of \(-1\) edges: trivial class, double cover has two components;
- odd number of \(-1\) edges: nonzero class, double cover is connected.

The T255 choice — eleven \(+1\) edges and one closing \(-1\) edge — is the nonzero class.  Its connected double cover is \(C_{24}\to C_{12}\), in agreement with T254/T255.

### 3.2 T117 six-square complex

The T117 complex has
\[
(V,E,F)=(12,18,6),\qquad b_1(X;\mathbb Z_2)=1 .
\]
Thus there are exactly two flat sign gauge classes.  In the canonical spanning-tree gauge, the nonzero representative has transport \(-1\) on the two unoriented edges
\[
\{24,28\},\qquad \{56,60\},
\]
and \(+1\) on the remaining sixteen edges.  The system is flat on all six square faces, and its double cover is connected.  The trivial class gives two components.

This is a finite topological certificate only; it does not by itself construct a Pin structure, a physical fibre bundle, or a continuum limit.

### 3.3 Boolean order complex \(B_6^\circ\)

The order complex of the proper nonempty part of \(B_6\) has
\[
(V,E,F)=(62,540,1560),\qquad H^1(B_6^\circ;\mathbb Z_2)=0 .
\]
Consequently every flat sign system on this complex is gauge-trivial, and every flat double cover has two components.

The T117 dual six-cycle embeds in \(B_6^\circ\) as a 12-edge subdivided cycle with sign product \(-1\).  Since \(H^1=0\), no assignment of signs to all 1-cells can be flat and restrict to that \(-1\) cycle holonomy.  Equivalently, every extension must have nonzero curvature on the 2-skeleton; T247 exhibits an explicit 24-triangle filling with odd negative-curvature parity.

## 4. Relation to the literature map

This result is the cellular version of signed-graph switching: vertex gauges are diagonal \(\mathbb Z_2\) changes of sign, cycle products are gauge invariants, and the double cover is the topological object classified by the monodromy class.  For a 2-complex the additional hypothesis is face flatness \(\delta_1x=0\).  Without that hypothesis one has only a signed graph, not a local system on the complex.

## 5. Reproduction

```bash
PYTHONPATH=. python3 -m pytest tests/test_sign_local_systems.py -q
PYTHONPATH=. python3 scripts/audits/devin1581_sign_local_systems.py
```

The audit writes `reports/DEVIN1581_P5_SIGN_LOCAL_SYSTEMS.json`.

## 6. Scope

**Proved/certified:** the \(H^1(X;\mathbb Z_2)\) classification, the gauge-fixing algorithm, the connectedness criterion for the double cover, and the stated computations for \(C_{12}\), \(C_{24}\), T117 and \(B_6^\circ\).

**Not claimed:** a physical Möbius texture, a Kerr/quasinormal-mode identification, a continuum limit, or an extension of the T117 cycle as a flat local system on \(B_6^\circ\).
