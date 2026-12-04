# Issue #399 — metric-induced Ehresmann connection: exact law and conditional selector

**Status:** DERIVED conditional construction; application to the 64-TG/Jitterbug immersion remains OPEN.
**Scope:** local differential geometry only. This note does not claim that the required immersion or ambient metric has already been constructed.

## 1. Geometric setting

Let \(\pi:P\to B\) be a smooth submersion. In a local trivialization use coordinates \((x^\mu,y^m)\), with vertical bundle \(V=\ker d\pi\) spanned by \(\partial_m\). An Ehresmann connection is a complement \(TP=H\oplus V\). In a base frame \(e_a=e_a{}^\mu\partial_\mu\), write its horizontal lift as
\[
H_a=e_a{}^\mu\partial_\mu+A_a{}^m\partial_m,
\qquad
\theta^m=dy^m-A_a{}^m e^a,
\qquad \theta^m(H_a)=0.
\]
The coefficients \(A_a{}^m\) describe a choice of horizontal complement; the submersion alone does not select one.

## 2. Exact fibre-coordinate transformation law

Keep the base frame fixed and change fibre coordinates by a local diffeomorphism
\[
y'^r=f^r(x,y),\qquad \det(\partial f/\partial y)\ne0.
\]
The same geometric horizontal vector field must be represented in the new coordinates. Since
\[
H_a= e_a{}^\mu\left.\partial_\mu\right|_{y'}
       +H_a(f^r)\partial_{y'^r},
\]
the transformed coefficient is
\[
\boxed{A'_a{}^r=e_a{}^\mu\partial_\mu f^r
                 +A_a{}^m\partial_m f^r.}
\]
This is the affine connection law for a fibre-dependent coordinate change; the inhomogeneous term is essential. For a base-frame change \(e'_a=M_a{}^b e_b\), the same horizontal distribution has \(A'_a{}^m=M_a{}^b A_b{}^m\) when the fibre chart is unchanged.

The curvature is defined by
\[
[H_a,H_b]=C^c{}_{ab}H_c+F^m{}_{ab}\partial_m,
\]
where
\[
F^m{}_{ab}=e_a(A_b^m)-e_b(A_a^m)
+A_a^n\partial_nA_b^m-A_b^n\partial_nA_a^m-C^c{}_{ab}A_c^m.
\]
Under the fibre-coordinate change above,
\[
\boxed{F'^r{}_{ab}=F^m{}_{ab}\partial_m f^r.}
\]
This follows directly by pushing forward the bracket: the vertical part of \([H_a,H_b]\) transforms as a vertical vector. Under a base-frame change it transforms as an antisymmetric covariant 2-tensor in the base-frame indices. Thus \(F\) is the vertical-valued curvature of the horizontal distribution, not Cartan torsion.

## 3. A geometric selection principle, conditional on a metric

If the total space is supplied with a (pseudo-)Riemannian metric \(G\) whose restriction to the vertical bundle is nondegenerate, there is a canonical choice:
\[
H:=V^{\perp_G}.
\]
In coordinates write
\[
G=g_{\mu\nu}dx^\mu dx^\nu
+2g_{\mu n}dx^\mu dy^n+g_{mn}dy^m dy^n,
\]
with invertible vertical block \((g_{mn})\). Orthogonality of
\(H_\mu=\partial_\mu+A_\mu{}^m\partial_m\) to every vertical vector gives
\[
0=G(H_\mu,\partial_n)=g_{\mu n}+A_\mu{}^m g_{mn},
\]
hence the unique metric-induced connection
\[
\boxed{A_\mu{}^m=-g_{\mu n}(g_V^{-1})^{nm},
\qquad A_a{}^m=e_a{}^\mu A_\mu{}^m.}
\]
This construction is coordinate invariant: it defines the subbundle \(V^{\perp_G}\), and the coefficients above are merely its local expression. It provides a genuine selection principle, but only after \(G\) (or an immersion inducing \(G\)) is specified. It does not determine \(A\) from phase data alone.

### 3.1 If an immersion is available

For an immersion \(\iota:P\hookrightarrow(\mathcal M,\bar G)\), the induced metric is \(G=\iota^*\bar G\). If its vertical restriction is nondegenerate, the above orthogonal complement defines \(A\) uniquely. This is the precise conditional route from panel/64-TG kinematics to an Ehresmann connection. The current repository does not yet provide the required full immersion \(\iota\) for issue #401, so no numerical or physical \(A\) is claimed.

## 4. Non-flat example and flat control

Take \(P=\mathbb R^4\) with coordinates \((x^1,x^2,y^1,y^2)\) and metric
\[
G=(dx^1)^2+(dx^2)^2+(dy^1+a x^1dx^2)^2+(dy^2)^2,
\qquad a\ne0.
\]
The vertical block is the identity and the mixed block gives
\[
A_1{}^1=0,\qquad A_2{}^1=-a x^1,\qquad A_\mu{}^2=0.
\]
Thus
\[
H_1=\partial_{x^1},\qquad
H_2=\partial_{x^2}-a x^1\partial_{y^1},
\qquad [H_1,H_2]=-a\partial_{y^1},
\]
so \(F_{12}{}^1=-a\ne0\). This is a genuine non-flat metric-induced Ehresmann connection.

For the flat control, take the product metric
\[
G_0=(dx^1)^2+(dx^2)^2+(dy^1)^2+(dy^2)^2.
\]
Then \(g_{\mu n}=0\), so \(A_\mu{}^m=0\) and \(F_{12}{}^m=0\).

These examples establish that the metric-orthogonal selector can produce both flat and non-flat connections; they do not establish that the user's Jitterbug/64-TG metric has either property.

## 5. What this resolves and what it does not

| Issue #399 requirement | Result |
|---|---|
| Fibre-coordinate transformation law | DERIVED exactly |
| Curvature transformation law | DERIVED exactly |
| Separation from Cartan torsion | DERIVED: vertical bracket curvature versus coframe torsion |
| A non-arbitrary selector for \(A\) | DERIVED conditionally from a specified nondegenerate vertical metric |
| Non-flat example and flat control | DERIVED analytically |
| Selector induced by the actual Vesica/Jitterbug phase-to-panel map | OPEN: requires the full immersion/induced metric |
| Time-dependent \(A(q(t),t)\) from actual 64-TG kinematics | OPEN: requires the configuration-space map and trajectory |

## 6. Required next input from the geometry, not from curve fitting

To instantiate the selector in the project, the #398/#401 work must provide:
1. a smooth configuration manifold and projection \(\pi:P\to B\);
2. a full-rank panel/vertex immersion \(\iota\) (or an explicitly declared total-space metric);
3. proof that the induced metric is nondegenerate on vertical directions;
4. the coordinate convention and units for base and fibre variables.

Then \(A\) is computed from the metric blocks, and \(F\) follows without fitting. If no such metric/immersion is part of the intended model, the connection is additional structure and cannot be uniquely inferred from the current phase graph.

## 7. Epistemic boundary

The transformation and curvature formulas are exact differential-geometric identities. The metric-orthogonal selector is a standard construction proved here in local coordinates. Its relevance to the specific 64-TG/Jitterbug system is a conditional proposal, not a validated physical law. No torsion, dynamics, or physical coupling follows from the selector alone.
