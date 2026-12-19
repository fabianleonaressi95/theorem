# T147 — AntiTwin-induced U(1) connection

**Status:** EXACT_CERTIFICATE for the finite construction and its flatness; **OPEN** for identifying this pure-gauge connection with archived physical SO(3)/SU(2) transport.

## 1. Construction from the T143 AntiTwin phase field

Take the T143 diagonal extension
\[
u_g=a_g+ib_g\in U(1),\qquad u_{g\oplus7}=-u_g,
\]
with its three fixed antipodal pairs and 29 free representative phases. For every oriented Q6 edge \(g\to h\), define
\[
\boxed{U_{gh}=\overline{u_g}\,u_h.}
\]
Then \(|U_{gh}|=1\) and \(U_{hg}=\overline{U_{gh}}\), so this is a unitary edge transport.

The AntiTwin map \(p(g)=g\oplus7\) is a graph automorphism because
\[
p(g)\oplus p(h)=g\oplus h.
\]
Moreover,
\[
U_{p(g),p(h)}
=\overline{-u_g}(-u_h)
=U_{gh}.
\]
Thus the induced transport is exactly invariant under the geometric AntiTwin involution.

## 2. Flatness: every loop holonomy is trivial

For any closed edge path \(g_0\to g_1\to\cdots\to g_{m-1}\to g_0\),
\[
\begin{aligned}
\operatorname{Hol}(g_0,\ldots,g_{m-1})
&=\prod_{j=0}^{m-1}U_{g_jg_{j+1}}\\
&=\prod_{j=0}^{m-1}\overline{u_{g_j}}u_{g_{j+1}}\\
&=1.
\end{aligned}
\]
The product telescopes. In particular every Q6 square (all 240 plaquettes) has holonomy 1, for every choice of the 29 angles. The connection is pure gauge / exact.

This is a no-go result for obtaining nontrivial curvature or nontrivial Wilson-loop holonomy from the vertex phases by this edge-difference prescription alone. The free angles change individual edge transports, but cannot change any closed-loop holonomy.

## 3. Restriction to the Vesica six-cycle

In the counterclockwise order established in T146,
\[
C=(3,14,5,4,9,2),
\]
the six fixed T143 phases are
\[
u_3=1,\quad u_{14}=e^{i\pi/3},\quad
u_5=e^{2i\pi/3},\quad u_4=e^{i\pi},
\quad u_9=e^{4i\pi/3},\quad u_2=e^{5i\pi/3}.
\]
Consequently each oriented cycle edge has the same transport
\[
U_{C_jC_{j+1}}=e^{i\pi/3}
\]
(indices modulo 6), and
\[
\boxed{H_{\rm Vesica}=\prod_{j=0}^{5}U_{C_jC_{j+1}}
=e^{i2\pi}=1.}
\]
Thus the T146 connection Laplacian, when induced by this canonical vertex-phase difference, is in the trivial-holonomy sector \(\Phi=0\). Its spectrum is exactly \(\{0,1,1,3,3,4\}\).

## 4. Gauge covariance and interpretation

If a vertex gauge \(g_v\in U(1)\) acts on the phase field by \(u'_v=g_vu_v\), then
\[
U'_{vw}=\overline{g_v}\,U_{vw}\,g_w,
\]
the usual edge-connection transformation. The corresponding section convention can be chosen as \(z'_v=\overline{g_v}z_v\), making the connection Laplacian gauge-covariant.

The 29 free AntiTwin angles therefore parameterize different vertex gauges / edge representatives of a flat connection under this prescription. They do not parameterize 29 independent curvature degrees of freedom, and they do not select a nonzero Vesica flux.

## 5. What would be needed for nontrivial holonomy

A nontrivial \(U(1)\) holonomy requires edge data not globally expressible as \(U_{gh}=\overline{u_g}u_h\), for example an independently specified link field with nonzero plaquette curvature, or a connection derived from a justified SO(3)/SU(2) transport law. Such a law must be checked against the archived transport matrices and their 240 plaquette holonomies. T143 explicitly records that this replay and phase-action map remain open.

**Conclusion:** AntiTwin gives a canonical, gauge-covariant, flat U(1) connection from any admissible T143 phase extension. It does not derive the nontrivial physical connection or holonomy contemplated in the broader programme. That distinction is the main result of T147.
