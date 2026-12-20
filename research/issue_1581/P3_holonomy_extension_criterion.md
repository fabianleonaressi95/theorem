# Issue #1581 / P3 — Flat Z/2 extension criterion and the T117 obstruction

**Status:** EXACT_CERTIFICATE for the cohomological criterion and the T117→\(B_6^\circ\) obstruction. The criterion is a theorem about finite cell complexes; the T247 filling remains the explicit chain-level certificate.

## 1. Criterion

Let \(A\subset X\) be a subcomplex and let \(x_A\) be a flat \(\mathbb Z_2\) sign system on \(A\).  A flat extension to \(X\) exists if and only if
\[
[x_A]\in \operatorname{im}\!\left(H^1(X;\mathbb Z_2)\longrightarrow H^1(A;\mathbb Z_2)\right).
\]

**Necessity.**  A flat extension \(x_X\) restricts to a cocycle cohomologous to \(x_A\), so \([x_A]\) is in the image of restriction.

**Sufficiency.**  If \([x_A]=r[y]\), then \(x_A-r[y]=\delta_A z\) for some vertex cochain \(z\) on \(A\).  Extend \(z\) by zero to \(X\), and replace \(y\) by \(y+\delta_X\tilde z\).  The new cocycle still restricts to \(x_A\) on \(A\), so it is a flat extension.

This separates two kinds of statement that are easy to conflate:

- **Topological obstruction:** the monodromy class on \(A\) is not hit by any class on \(X\).
- **Connection-dependent data:** inside a fixed cohomology class, different edge-sign representatives differ only by vertex switching.

## 2. Certification on \(B_6^\circ\)

The order complex of the proper nonempty part of \(B_6\) has
\[
(V,E,F)=(62,540,1560)
\]
in dimensions \(0,1,2\).  Exact \(\mathbb F_2\) Gaussian elimination gives
\[
\operatorname{rank}\partial_1=61,\qquad
\operatorname{rank}\partial_2=479,
\]
and therefore
\[
\dim_{\mathbb F_2}H^1(B_6^\circ;\mathbb F_2)
=540-61-479=0.
\]
Thus the restriction map
\[
H^1(B_6^\circ;\mathbb Z_2)\to H^1(A;\mathbb Z_2)
\]
has image \(0\) for every subcomplex \(A\).

The T117 dual six-cycle embeds in \(B_6^\circ\) as a 12-edge subdivided cycle with sign product \(-1\).  Its class on the cycle is the nonzero element of \(H^1(C;\mathbb Z_2)\).  Since the image of restriction is zero, the criterion gives
\[
\boxed{\text{no flat }\mathbb Z_2\text{ extension of the T117 sign data to }B_6^\circ.}
\]

T247 supplies the explicit chain-level reason: the embedded cycle bounds a 24-triangle \(\mathbb F_2\) chain, and flatness would force the boundary holonomy to be \(+1\), contradicting \(-1\).  The present criterion explains why the obstruction is not an artifact of that particular filling: it is the vanishing of \(H^1\) on the ambient simply connected complex.

## 3. Minimal examples

- **Positive:** a cycle bounding a disk, with an even number of \(-1\) edges, has trivial boundary class and extends flatly to the disk.
- **Negative:** the same cycle with an odd number of \(-1\) edges has nonzero boundary class; since \(H^1(\mathrm{disk};\mathbb Z_2)=0\), no flat extension exists.
- **T117/B6:** the embedded subdivided cycle is the negative case in a much larger simply connected complex.

## 4. Scope

**Proved/certified:** the necessary-and-sufficient cohomological criterion; exact \(H^1(B_6^\circ;\mathbb Z_2)=0\); the T117 embedded cycle product \(-1\); and the consequence that no flat sign extension exists.

**Not claimed:** a unique geometric embedding of the T117 surface, a physical fibre interpretation, or a continuum limit.  The obstruction is a finite topological statement about the declared cell structures.

## 5. Reproduction

```bash
PYTHONPATH=. python3 -m pytest tests/test_devin1581_holonomy_extension.py -q
PYTHONPATH=. python3 scripts/audits/devin1581_holonomy_extension.py
```

The audit writes `reports/DEVIN1581_P3_HOLONOMY_EXTENSION.json`.
