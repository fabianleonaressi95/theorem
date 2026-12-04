# Kathara/Kristall geometry and rotating magnetic fields — exact bridge and open digitization

**Date:** 2026-12-04  
**Status:** exact planar and three-phase identities; diagram-to-graph reconstruction partial; Kathara/RGS constitutive coupling OPEN.  
**Related merged records:** [#209 S010](https://github.com/fabianleonaressi95/theorem/pull/209), [#210 S011](https://github.com/fabianleonaressi95/theorem/pull/210), [#832 synthesis](https://github.com/fabianleonaressi95/theorem/pull/832).  
**Companion geometry:** [KATHARA_KRYSTAL_SPIRAL_SQUARE_GEOMETRY.md](https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/blob/main/docs/KATHARA_KRYSTAL_SPIRAL_SQUARE_GEOMETRY.md).

## 1. Source diagram: what is and is not digitized

The source description *Spirals of Creation* states that the Kathara grid has 12 labelled centres, a central AzurA point, a central 1–12 column, and a width 6–7 equal to half the 1–12 length. It describes successive grids as rotating clockwise by 45 degrees and expanding by \(\sqrt2\); the new centre 9 overlays the previous centre 12, and at the second stage the new centre 6 overlays the stage-0 centre 12. These are source-document statements, not independent physical claims. See [Emerald Awakening — Spirals of Creation](https://emerald24.org/spirals-of-creation/).

The existing exact reconstruction in the companion repository uses only those stated constraints. With AzurA at the origin and width \(w>0\), it fixes
\[
p_6=(-w/2,0),\quad p_7=(w/2,0),\quad
p_1=(0,-w),\quad p_{12}=(0,w),
\]
and the two overlay constraints give
\[
p_9=Tp_6=(-w/2,w/2),\qquad
T=\begin{pmatrix}1&1\\-1&1\end{pmatrix}.
\]
Thus \(Tp_9=p_{12}\) and \(T^2p_6=p_{12}\). This is an exact **three-centre orbit reconstruction** conditional on the source's overlay statements. It is not a digitization of all twelve centres or all connecting lines.

### 1.1 Digitization status and required data

The Kathara Level-2 Crystal Seals Grid is identified in *Kathara 1 — Diagrams*, printed page 6; the “9th Silver Star Crystal Seal” is labelled on printed page 13. The *Kathara Levels 2 & 3 Foundations* source also uses the “Krist Code & Kathara Grid Proportions & Partiki Phasing” heading. These references document terminology and source claims; they do not prove a mathematical silver-ratio law. See [diagram collection](https://krysthl.org/Docs/SR_crystalSeal.pdf#page=5), [page 13](https://krysthl.org/Docs/SR_crystalSeal.pdf#page=12), and [foundations manual](https://krysthl.org/Docs/SR_PartikiPhas.pdf#page=16).

**Honest extraction boundary:** the indexed/OCR material identifies labels and page locations, but the source-image pixels were not available in the repository workspace in this run. Therefore no pixel coordinates, full twelve-node adjacency list, or image-derived angle measurements are claimed here. The full diagram digitization remains OPEN. The exact partial coordinates above come from the already-committed algebraic reconstruction, not from invented pixel measurements.

A **preliminary visual seed** has now been transcribed from the 512×512 preview reproduced at [Géométrie sacrée de la grille Kathara](https://www.les-ailes-du-karma.com/blog/articles/geometrie-sacree-de-la-grille-kathara). It is a secondary reproduction, not the primary Kathara scan. The twelve numbered node centres were visually estimated to the nearest few pixels and saved in [kathara_grid_visual_seed_2026-12-04.csv](data/kathara_grid_visual_seed_2026-12-04.csv), with a conservative \(\sigma=5\) px per coordinate. Three unnumbered bridge markers are recorded separately as Rajna, AzurA and Eumbi; this follows the source's separate description of the three bridging points and must not silently turn the twelve numbered centres into fifteen numbered centres. The visual estimate gives
\[
\frac{y_1-y_{12}}{x_7-x_6}\simeq\frac{427-41}{356-154}=1.911\pm0.075,
\]
where the uncertainty is propagated from the rough pixel localization. This is compatible with 2 at the resolution of this preview, but is **not** an exact measurement or proof of the 2:1 ratio. The source text independently states the ratio as exact. The line/edge set is not yet transcribed with enough confidence for an incidence certificate.

For a reproducible full extraction, preserve the original scan and record:
1. source URL, edition, printed page, PDF page index, file SHA-256, pixel dimensions and crop;
2. a calibration frame: AzurA origin, 1–12 axis, orientation sign, and the 6–7 width;
3. twelve centre coordinates with pixel uncertainty ellipses and label confidence;
4. every drawn line segment as an oriented edge, including intersections that are not labelled centres;
5. incidence hypotheses separately from visual line crossings;
6. angular and distance estimates with uncertainty propagated from pixel localization;
7. a versioned manual correction log.

The normalized geometric constraints to test against the digitization are
\[
p_{\rm AzurA}=(0,0),\quad
p_1-p_{12}\parallel \hat y,\quad
\|p_1-p_{12}\|=2\|p_6-p_7\|,
\]
and, for the spiral-stage overlay,
\[
T p^{(n)}_9=p^{(n)}_{12}\ \text{in the declared source convention},
\]
with the already reconstructed stage map \(T=\sqrt2R_{-\pi/4}\). The precise point/line conventions must be checked against the scan before converting these constraints into a full graph.

## 2. Kathara square similarity and spin lift

The source-derived planar map is
\[
T=\sqrt2R_{-\pi/4}
=\begin{pmatrix}1&1\\-1&1\end{pmatrix},\qquad
T^TT=2I,\quad \det T=2,
\]
\[
T^2=2R_{-\pi/2}.
\]
The scale-free rotation per stage is \(R_{-\pi/4}\); two stages give \(R_{-\pi/2}\). These are different from the unnormalized similarity \(T\).

A consistent unit-quaternion lift of one normalized clockwise 45-degree stage, with the rotation axis chosen as \(-\mathbf k\), is
\[
q_{K,45}=\cos(\pi/8)-\mathbf k\sin(\pi/8).
\]
It obeys
\[
q_{K,45}^2=\frac{1-\mathbf k}{\sqrt2}=q_{K,90},\qquad
q_{K,45}^4=-\mathbf k,\qquad
q_{K,45}^8=1.
\]
The previous S010 record focused on the two-stage quarter-turn lift \(q_{K,90}\); this note makes the one-stage 45-degree lift explicit. A scale factor \(\sqrt2\) is not part of a unit quaternion and must remain in the planar similarity or a separate scale representation.

## 3. Classical three-phase rotating magnetic field (Ferraris field)

Let the three stator magnetic axes be
\[
\alpha_k=\alpha_0+\frac{2\pi k}{3},\quad k=0,1,2,
\]
and let balanced phase currents produce fundamental field amplitudes
\[
b_k(t)=B_m\cos(\omega_e t-\alpha_k).
\]
With \(\mathbf n_k=(\cos\alpha_k,\sin\alpha_k)\), the air-gap fundamental is
\[
\mathbf B(t)=\sum_{k=0}^2 b_k(t)\mathbf n_k.
\]
For \(\alpha_0=0\), direct trigonometric reduction gives
\[
\boxed{\mathbf B(t)=\frac{3B_m}{2}
\begin{pmatrix}\cos\omega_e t\\ \sin\omega_e t\end{pmatrix}},
\qquad |\mathbf B(t)|=\frac{3B_m}{2}.
\]
The reversed phase sequence changes the sign of the second component:
\[
\mathbf B_{\rm rev}(t)=\frac{3B_m}{2}
(\cos\omega_e t,-\sin\omega_e t).
\]
Thus the phase order fixes the rotation orientation. Interchanging any two phase leads reverses the sequence.

This is the standard balanced three-phase result; it is not a Kathara-specific prediction. Sources for the 120-degree stator/time phase construction and Ferraris resultant include [IIT Kharagpur rotating magnetic field notes](https://www.idc-online.com/technical_references/pdfs/electrical_engineering/Rotating_Magnetic_Field_in_Three_-_phase_Induction_Motor.pdf#page=4) and [University of Pavia electrical-machines slides](https://cad.unipv.it/slide_PeAE/Electrical_machines%202020-21.pdf#page=12).

## 4. Pole pairs: keep mechanical and electrical angles distinct

Let \(P\) be the number of poles and \(p=P/2\) the number of pole pairs. Then
\[
\theta_e=p\theta_m,\qquad \omega_e=p\omega_m,\qquad
n_s=\frac{60f_e}{p}=\frac{120f_e}{P}\ {\rm rpm}.
\]
For a four-pole machine \(P=4\), \(p=2\):
- a 90-degree **mechanical** displacement corresponds to 180 degrees **electrical**;
- a 120-degree electrical phase displacement corresponds to 60 degrees mechanical between adjacent phase axes for the fundamental winding arrangement;
- the four pole sectors are spaced by 90 degrees mechanically.

This resolves a common ambiguity: “three phases 120 degrees apart” is an electrical phase statement; “four poles 90 degrees apart” is a mechanical pole-pattern statement. They are not competing angular claims.

## 5. Exact conditional bridge: Kathara stage versus a four-pole rotating field

Choose the Kathara stage orientation clockwise. A normalized one-stage map rotates a planar vector by \(-45^\circ\); two stages rotate it by \(-90^\circ\). In a four-pole field, if this planar angle is interpreted as the **mechanical** field-pattern angle, then
\[
\Delta\theta_m=-\frac{\pi}{2}
\quad\Longrightarrow\quad
\Delta\theta_e=p\Delta\theta_m
=2\left(-\frac{\pi}{2}\right)=-\pi.
\]
Therefore the corresponding electrical space-vector phase changes by 180 degrees, i.e. its complex phasor changes sign. This is an exact consequence of the standard pole-pair conversion **conditional on identifying the Kathara plane with the machine's mechanical field plane**. That identification is not supplied by either source and remains a model map to test.

For a single 45-degree Kathara stage, the four-pole electrical phase step is \(-90^\circ\). The corresponding unit-quaternion stage lift is \(q_{K,45}\); after two stages the lift is \(q_{K,90}\). Do not confuse these SU(2) lifts with the complex electrical phasor, nor identify the quaternion sign with a magnetic polarity without an explicit representation map.

## 6. Rotating field against a fixed anisotropic response: a controlled toy calculation

The balanced Ferraris field has constant magnitude. A time-varying scalar response at twice the rotation frequency appears only if a fixed anisotropic constitutive tensor is present. Write a symmetric planar response tensor as
\[
M=mI+\Delta
\begin{pmatrix}
\cos 2\alpha&\sin 2\alpha\\
\sin 2\alpha&-\cos 2\alpha
\end{pmatrix}.
\]
For \(\mathbf B(t)=B_0(\cos\omega t,\sin\omega t)\),
\[
\boxed{\mathbf B^TM\mathbf B
=B_0^2\left[m+\Delta\cos(2\omega t-2\alpha)\right].}
\]
If the material tensor co-rotates exactly with \(\mathbf B\), the relative angle is constant and this modulation disappears. If \(\Delta=0\), it also disappears.

**Critical provenance:** the earlier S009 external \(Q=\mathrm{diag}(q,-q,0)\) torsion-source ansatz was explicitly superseded in merged PR #209. This section does not reinstate that ansatz as an RGS law. Here \(M\) is a generic, independently measured constitutive response. To claim it is intrinsic to Kathara/RGS, one must derive it from the digitized grid or the archived RGS operator and reproduce the representation/leakage calculation.

## 7. Maxwell, MHD and the S011 candidate sector

Keep the following fields distinct:
- electromagnetic field strength \(F=dA\);
- magnetic induction \(\mathbf B\);
- fluid/medium vorticity \(\Omega=d(v^\flat)\);
- Cartan torsion \(T^a=de^a+\omega^a{}_b\wedge e^b\);
- Hopf curvature \(f_H\).

Standard induction in resistive MHD, for a conducting medium of velocity \(\mathbf u\), is
\[
\partial_t\mathbf B
=\nabla\times(\mathbf u\times\mathbf B)
+\eta_m\nabla^2\mathbf B,\qquad \nabla\cdot\mathbf B=0,
\]
under the usual constant-resistivity/incompressible simplifications. Faraday's law remains
\[
\nabla\times\mathbf E=-\partial_t\mathbf B.
\]
A rotating magnetic field can induce electric fields and Lorentz forces; it does not, by rotation alone, prove Cartan torsion or a new force law.

S011 (#210) contains a candidate gauge-invariant mixed term \( \lambda_{BF}F_{\mu\nu}\Omega^{\mu\nu}\). It is phenomenological, not a consequence of Maxwell theory or of the Kathara map. Its units, symmetries, passivity, stability and coefficient require derivation and independent measurement. The medium vorticity \(\Omega\) must not be renamed as electromagnetic \(F\) or Cartan torsion.

## 8. RGS 188D response and decisive tests

Merged S010 (#209) records archived numerical values for the selected 188D \(T_{2u}\) triplet:
\[
\operatorname{eig}(M_{\rm field})\simeq
(0.8272550,0.8272550,0.9512141),
\]
relative anisotropy about \(14.2715\%\), triplet invariance residual about \(0.7219434\), and leakage about \(0.3321124\). These are archived numerical observations, not a clean-room rerun in this change. The geometry-compressed tangent observable was reported isotropic to numerical precision.

The decisive bridge is still to recover the actual 188D representation \(\rho(q_{K,45})\), then compute
\[
[K_{\rm field},\rho(q_{K,45})],\quad
(I-J_0J_0^T)K_{\rm field}J_0,\quad
J_0^TK_{\rm field}^{+}J_0.
\]
For a rotating-field experiment/simulation, additionally record the phase sequence, pole count, electrical frequency, mechanical reference frame, \(B(t)\), \(E(t)\), current density, material tensor orientation, and relative angular velocity. Compare fixed and co-rotating material axes. The \(2\omega\) response is a falsifiable constitutive test, not a torsion detection.

## 9. Evidence ledger and acceptance gates

The circuit interpretation is extended in [AQUARIUS_OHM_KIRCHHOFF_Q6_2026-12-04.md](AQUARIUS_OHM_KIRCHHOFF_Q6_2026-12-04.md): Ohm is the edge constitutive law, KCL is the vertex balance, KVL is the face-circulation/Faraday law, and positive resistance gives a Joule-power identity. This is the finite circuit layer needed between a rotating magnetic flux and induced currents; it does not derive resistance or impedance from Kathara geometry.

| Item | Status | What promotes it |
|---|---|---|
| Kathara \(T^TT=2I\), \(T^2=2R_{-90^\circ}\) | EXACT conditional on source geometry | Already algebraically reconstructed; full 12-centre scan audit still needed |
| One-stage quaternion \(q_{K,45}\) and its powers | EXACT | Symbolic regression test |
| Balanced three-phase Ferraris resultant | EXACT standard electromechanics | Symbolic regression test and conventional machine reference |
| \(\theta_e=p\theta_m\), four-pole 90° mechanical = 180° electrical | EXACT kinematics | Symbolic regression test |
| Kathara-to-machine frame identification | OPEN / MODEL MAP | Explicit calibrated coordinate transform and orientation |
| Full Kathara 12-node graph and line incidence | OPEN | Source image, hash, point coordinates, edge list, uncertainty |
| Intrinsic Kathara/RGS anisotropy | NUMERICALLY REPORTED / NOT REPRODUCED HERE | Recover 188D arrays and representation; rerun commutator and leakage |
| \(F\)-\(\Omega\) mixed term | CANDIDATE phenomenological | Full variation, dimensions, stability, independent experiment |
| Rotating-field-induced Cartan torsion | OPEN; no derivation yet | A single covariant action with independent coframe/connection, varied consistently, and a measured nonzero coefficient |

No claim is made that the Kathara grid is a physical stator, that the 120-degree phase system derives from its 12 centres, or that rotating magnetic fields create torsion. The useful connection presently established is a precise **geometric phase-step comparison** and a set of falsifiable operator/constitutive tests.
