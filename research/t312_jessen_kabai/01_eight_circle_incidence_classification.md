# T312 — Jessen eight-circle subfamilies versus the tetrahedral section candidate

**Status:** exhaustive standard-library audit executed successfully. The result is **zero** Jessen eight-circle subsets with the exact intersection graph derived from Kabai's supplied Wolfram-code extract: the eight face circles of the two interpenetrating tetrahedra. The exact similarity to the rational T308 section equations is certified; independent retrieval of the complete Cloud notebook and final graphics assembly remains pending.

## 1. Source attribution and scope

Sándor Kabai is the documented source of the eight-circle construction: *Eight circles of the sphere* (Wolfram Community, 20 September 2023), with a linked Wolfram Cloud notebook. The Cloud page currently does not expose readable source code. The supplied Wolfram-code extract nevertheless specifies the face-triangle scale, tetrahedral rotation and z-translation. T308 derives the resulting exact similarity to the rational section equations. The remaining source limitation concerns independent retrieval of the full notebook and confirmation of its final graphics assembly.

A related but distinct paper is T. Tarnai, P. W. Fowler, and S. Kabai, “Packing of regular tetrahedral quartets of circles on a sphere,” *Proceedings of the Royal Society A* 459 (2003), 2847–2859, DOI 10.1098/rspa.2003.1160. It studies N rigid tetrahedral quartets (4N circles), their packing graphs, symmetry, optimization, and rigidity. It is a distinct packing problem and is not the source of the 2023 construction's equations.

Primary references:
- https://community.wolfram.com/t/eight-circles-of-the-sphere/22848
- https://www.wolframcloud.com/obj/c9fd2b1f-6e82-4045-a4cb-d76873860326
- https://doi.org/10.1098/rspa.2003.1160

## 2. Exact circle-intersection criterion

For a sphere |x|^2=R^2 and two plane sections n1·x=d1, n2·x=d2, write a=d1/(R|n1|), b=d2/(R|n2|), and c=(n1·n2)/(|n1||n2|). For nonparallel planes, the squared distance from the origin to their intersection line, divided by R^2, is

    (a^2 - 2cab + b^2)/(1-c^2).

The two circle sections meet in two points exactly when this quantity is less than 1; equality is tangency; greater than 1 means no real intersection.

### Jessen

The sections are on |x|^2=5, with v·x=5/2 and |v|^2=5. Hence a=b=1/2, and for c=v·w/5,

    d(0,line)^2/R^2 = 1/[2(1+c)].

Thus distinct non-antipodal sections meet in two points iff c>-1/2, equivalently v·w>=-2 because the dot product is integral. Antipodal normals give distinct parallel planes and disjoint circles.

### Kabai/T308 tetrahedral face-circle model

The exact similarity derived in T308 sends Kabai's unit-edge tetrahedral face construction to |x|^2=3 and four tetrahedral direction vectors u_i=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1), with the eight face planes u_i·x=±1. The four pairs on the same axis are parallel and disjoint; sections on different axes intersect twice. Therefore the Kabai/T308 source-extract model has intersection graph K_{2,2,2,2}, the complete four-partite graph with four parts of size two; its complement is a perfect matching.

**Source boundary:** the graph is an exact consequence of the geometry in the supplied Wolfram-code extract and its certified T308 similarity. The complete Cloud notebook has not yet been independently retrieved, so the final eight-object graphics assembly and any extra curve labels remain to be checked against the full source.

## 3. Exhaustive Jessen subset search

There are C(24,8)=735471 candidate eight-element subsets. The script tests each subset using the exact integer predicate above. A subset matches the Kabai/T308 source-extract graph iff every selected Jessen circle has exactly one non-neighbor among the other seven selected circles.

The script then partitions any matches into orbits under the full signed-coordinate-permutation group of order 48.

### Executed result

Command:

    python3 scripts/audits/t312_jessen_kabai_eight_subsets.py

Output:

    T312 exact eight-circle subset classification: PASS
    Jessen oriented circles: 24
    Target graph: K_{2,2,2,2} (Kabai/T308 source-extract model)
    Jessen 8-subsets with target induced graph: 0
    Orbits under signed coordinate permutations (order 48): 0
    Orbit-size distribution: empty

The run completed successfully using the Python standard library. The enumeration considered all 735471 eight-subsets; no subset satisfies the target induced graph. Since the candidate set is empty, the orbit decomposition is empty as well.

## 4. Interpretation

- **PROVED:** no eight-circle subfamily of the 24 Jessen sections defined in T311 has induced intersection graph K_{2,2,2,2}; hence no circle-incidence-preserving bijection, including a Möbius map of the sphere, can identify Kabai's eight-circle configuration with a Jessen eight-subfamily.
- This rules out a graph-isomorphism match between a Jessen eight-subfamily and the Kabai/T308 source-extract family. Since Möbius and projective transformations preserve curve intersection incidence, it also rules out such a transformation carrying the full eight-circle family onto a Jessen eight-subfamily.
- It does **not** rule out a different subset size, a different circle selection, a non-incidence-based correspondence, or a more general mapping of the full Kabai construction.
- It does not settle any broader correspondence involving only selected arcs, non-bijective maps, different Jessen objects, or additional structures not represented by the eight-circle incidence graph. Full notebook retrieval remains desirable to verify the complete rendering.
- Cross-ratios and S4-equivariance are not the next step for this empty candidate search. The next valid step is source extraction from Kabai's Wolfram Cloud notebook, followed by a fresh exact incidence graph computed from the actual source equations.


## 5. Exact S4 coupling with Jessen / Extended Jitterbug

T308's proper-rotation image is the rotational symmetry group of the cube, represented by the 24 signed permutation matrices in O(3) with determinant +1. Acting on the four tetrahedral directions
\[
u_1=(1,1,1),\quad u_2=(1,-1,-1),\quad
u_3=(-1,1,-1),\quad u_4=(-1,-1,1),
\]
each rotation induces a unique permutation \(\sigma\in S_4\) and a common sign \(\delta\in\{\pm1\}\):
\[
g u_i=\delta u_{\sigma(i)},\qquad \delta=\operatorname{sgn}(\sigma).
\]
Consequently the eight Kabai/T308 circle labels transform as
\[
(i,\varepsilon)\longmapsto
(\sigma(i),\operatorname{sgn}(\sigma)\varepsilon).
\]
The action is transitive on all eight circles and preserves the four nonedges of \(K_{2,2,2,2}\).

The Jessen vertex set is
\[
V_J=\operatorname{CycPerm}(\pm2,\pm1,0),\qquad |V_J|=24.
\]
By T310, this is exactly \(\sqrt6\) times the Extended Jitterbug vertex set at \(\theta=210^\circ\). The same 24 proper cube rotations act transitively on \(V_J\). The stabilizer of \((2,1,0)\) is trivial, so this is a **regular** \(S_4\)-action: each Jessen vertex is reached by exactly one group element from the base vertex.

Now take the diagonal action on
\[
V_J\times\mathcal C_K,\qquad
|V_J\times\mathcal C_K|=24\cdot8=192,
\]
where \(\mathcal C_K=\{(i,\varepsilon):i=1,\ldots,4,\ \varepsilon=\pm1\}\).
The exact enumeration gives
\[
\boxed{V_J\times\mathcal C_K
=\mathcal O_1\sqcup\cdots\sqcup\mathcal O_8,\qquad
|\mathcal O_k|=24.}
\]
There are exactly eight diagonal orbits, each of size 24. Each orbit has a unique representative of the form
\[
((2,1,0),(i,\varepsilon)),
\]
one for each of the eight Kabai circle labels. This is a finite-group coupling: it classifies relative S4 positions of a Jessen/EJ vertex and a Kabai circle. Since the same S4 action persists on the generic continuous Extended Jitterbug branch, the eight-orbit decomposition persists at every interior phase, not only at 210 degrees.

### Extension along the continuous Extended Jitterbug vertex branch

T310 gives, for \(180^\circ\leq\theta\leq240^\circ\),
\[
s=\theta-180^\circ,\qquad
a(s)=\frac{1}{\sqrt2}\left(\cos s+\frac{\sin s}{\sqrt3}\right),\quad
b(s)=\frac{1}{\sqrt2}\left(\cos s-\frac{\sin s}{\sqrt3}\right).
\]
For every \(0<s<\pi/3\), one has \(a(s)>b(s)>0\): positivity of \(b\) follows from \(\tan s<\sqrt3\), and
\[
a(s)-b(s)=\sqrt{\frac23}\sin s>0.
\]
The signed-permutation orbit of \((a(s),b(s),0)\) therefore has 24 distinct vertices. The same 24 determinant-+1 signed permutation matrices act freely and transitively on that vertex set. Hence the S4 action is not restricted to the single phase \(210^\circ\): it is a fixed, parameter-independent, S4-equivariant action on the entire open Extended Jitterbug vertex branch \(180^\circ<\theta<240^\circ\).

At the two endpoints the orbit stratifies:
- \(s=0\) (\(\theta=180^\circ\)): \(a=b=1/\sqrt2\), so the distinct vertex set has 12 elements and the S4 stabilizer has order 2.
- \(s=\pi/3\) (\(\theta=240^\circ\)): \(b=0\), so the distinct vertex set has 6 elements and the S4 stabilizer has order 4.

Thus the generic 24-point S4 torsor degenerates at the endpoint configurations. This is an exact statement about the moving vertex set. It still does **not** identify individual Jitterbug panels, hinges, or their trajectories with Kabai's eight circles.

### What this does and does not mean

- **EXACT_CERTIFICATE:** the 24 proper cube rotations coincide with the T308 proper-rotation action; the induced action on the four tetrahedral axes is S4.
- **EXACT_CERTIFICATE:** the Jessen/EJ 24-vertex set is a regular S4-set under this same rotation group.
- **EXACT_CERTIFICATE:** the eight Kabai circles form one S4 orbit and their \(K_{2,2,2,2}\) graph is invariant.
- **EXACT_CERTIFICATE:** the 192 product pairs split into eight S4 diagonal orbits of size 24.
- This is not a Möbius map from Jessen circles to Kabai circles, nor does it contradict the zero-subset T312 obstruction. The orbit decomposition is on the Cartesian product of *Jessen vertices* and *Kabai circle labels*, not on eight selected Jessen circles.
- The result is static at the Jitterbug phase \(\theta=210^\circ\). It does not yet construct a time-dependent S4-equivariant motion, identify moving panels, or prove that the eight Kabai circles are traced by the Jitterbug.

Reproduce with:

    python3 scripts/audits/t312_s4_jessen_kabai_coupling.py

The script uses integer matrices and exact finite enumeration only; it checks group closure, the induced S4 permutation action, regularity on all 24 Jessen vertices, transitivity on the eight Kabai circles, preservation of \(K_{2,2,2,2}\), and the eight 24-element diagonal orbits.


## 6. Exact S4 phase cocycle on the eight Jitterbug panels and 24 edge states

T307's panel frame is intrinsic once the oriented tetrahedral axis is fixed. Write
\[
n=\frac{u}{\sqrt3},\quad
e_1=\frac{(-u_2,u_1,0)}{\sqrt2},\quad
e_2=\frac{(-u_3u_1,-u_3u_2,2)}{\sqrt6},
\qquad u_i\in\{\pm1\}.
\]
This is exactly T307's choice \(e_1=\operatorname{unit}(e_z\times n)\), \(e_2=n\times e_1\), because every tetrahedral axis has \(|n_3|=1/\sqrt3<0.9\).

For a proper cube rotation \(g\in S_4\), the target oriented axis is \(u'=gu\). The transformed in-plane frame differs from the target frame by a rotation \(\phi(g,u)\). Integer dot products give
\[
\cos\phi=\frac C2,\qquad
\sin\phi=\frac S{2\sqrt3},
\]
where
\[
C=(-u_2',u_1',0)\cdot g(-u_2,u_1,0),\quad
S=(-u_3'u_1',-u_3'u_2',2)\cdot g(-u_2,u_1,0).
\]
The only possible pairs \((C,S)\) are
\[
(2,0),(1,3),(-1,3),(-2,0),(-1,-3),(1,-3),
\]
so \(\phi(g,u)=t(g,u)\pi/3\) with \(t\in\mathbb Z/6\mathbb Z\). This is an exact phase cocycle:
\[
\boxed{t(gh,u)=t(g,hu)+t(h,u)\pmod 6.}
\]
It was checked for every pair of the 24 rotations and all eight oriented axes.

The T307 triangle has vertices at in-plane phases \(\gamma+2\pi j/3\), \(j=0,1,2\). Therefore
\[
g:P(u,\gamma)\mapsto P(gu,\gamma+\phi(g,u)).
\]
The panel as an *unlabelled triangle* has period \(2\pi/3\). For a fixed panel configuration, the S4 stabilizer has order 3 (the phases 0, 120, 240 degrees about its oriented axis), hence its orbit has size
\[
|S_4|/3=8.
\]
Thus S4 is transitive on the eight panel configurations, but it does **not** preserve a fixed-time slice: a rotation generally shifts \(\gamma\) by a multiple of 60 degrees. This is an equivariance of the continuous panel family, not a claim that all eight panels at one common \(\gamma\) form a static S4-invariant configuration.

An individual edge remembers which of the three sides of the triangle is selected. Its phase is therefore the lifted coordinate
\[
\alpha=\gamma+\frac{2\pi j}{3}\pmod{2\pi}.
\]
The edge-state space is a three-fold cover of the unlabelled panel phase circle. The two nonidentity rotations in the oriented-axis stabilizer shift \(\alpha\) by 120 or 240 degrees and cycle the three edges; no nonidentity element fixes an individual edge state. Hence
\[
\boxed{|\operatorname{Orb}_{S_4}(\text{one edge state})|=24,\quad
|\operatorname{Stab}_{S_4}(\text{one edge state})|=1.}
\]
The 24 edge states in this orbit are the three edge choices on each of the eight oriented panels, reached at the phase shifts prescribed by the cocycle.

### Exact audit and epistemic status

Reproduce with:
`python3 scripts/audits/t312_s4_jitterbug_panel_edge_cocycle.py`

The integer-only audit verifies group closure, all six phase values, the cocycle identity for all \(24^2\times8\) cases, the eight-element panel orbit/stabilizer 3, and the 24-element edge-state orbit/stabilizer 1.

- **EXACT_CERTIFICATE:** S4 phase cocycle, panel orbit and edge-state orbit for the T307 parametrized panel family.
- **PROVED_FROM_PARAMETRIZATION:** the phase action on panel vertices and edges follows from the displayed moving-frame equations.
- **OPEN:** identification of this panel family with the full mechanical linkage including all bars/hinges, and a direct panel-to-Kabai-circle correspondence. The phase cocycle alone does not establish such an identification.


## 8. T306–T312 identification: the Fano local S4 is the Jitterbug rotation group

This is the precise bridge between the two cocycles. It is important not to
identify the seven nonzero Fano points with four tetrahedral axes: that would
be a cardinality error. Instead, **over each nonzero Fano point**, T306
identifies its order-24 point stabilizer with \(AGL(2,2)\cong S_4\).
The four affine points of this *local S4 fibre* are then identified with
the four unoriented tetrahedral axes
\[
[u_i]=\{u_i,-u_i\},\qquad
u_1=(1,1,1),\ u_2=(1,-1,-1),\
u_3=(-1,1,-1),\ u_4=(-1,-1,1).
\]
This uses exactly the affine-point and tetrahedron orderings in T306.

For \(p\in S_4\), let \(Q_p\in O(3)\) permute the four tetrahedral
vertices and let
\[
\rho(p)=\operatorname{sgn}(p)Q_p\in SO(3).
\]
This is the same proper-rotation representation used by T306 and the same
24-element cube-rotation group used by T312. The new audit verifies equality
of the two matrix sets, not merely abstract isomorphism.

Fix an affine point/axis label \(i\). Its stabilizer in \(S_4\) is
\[
S_3=\{p:p(i)=i\},\qquad |S_3|=6.
\]
The even subgroup \(A_3\cong C_3\) fixes the oriented axis \(u_i\);
the three odd elements reverse it:
\[
\rho(p)u_i=
\begin{cases}
 u_i,&p(i)=i,\ \operatorname{sgn}(p)=+1,\\
 -u_i,&p(i)=i,\ \operatorname{sgn}(p)=-1.
\end{cases}
\]
The T312 frame-phase cocycle resolves this distinction exactly:
\[
\begin{array}{c|c|c}
\text{local stabilizer}&\text{axis action}&t\in\mathbb Z/6\\
C_3\ (3\text{ elements})&u_i\mapsto u_i&\{0,2,4\}\\
S_3\setminus C_3\ (3\text{ elements})&u_i\mapsto -u_i&\{1,3,5\}
\end{array}
\]
Thus the order-6 unoriented-axis stabilizer and order-3 oriented-axis
stabilizer in T312 are precisely the point stabilizer and its alternating
subgroup in the T306 local affine S4 action.

For all four affine points, the audit verifies four distinct S3 axis-line
stabilizers and four distinct C3 oriented-axis stabilizers. It also checks
the phase cocycle identity for every pair of S4 elements and all four
positive tetrahedral axes. Since T306's induced isotropy element satisfies
\[
h(g_1g_2,u)=h(g_1,g_2u)h(g_2,u),
\]
and \(\rho\) is this same representation, the T312 phase cocycle composes
with the T306 induced cocycle. This gives a well-defined **derived
Fano-base × oriented-axis × frame-phase cocycle**. It does not create a
global embedding \(GL(3,2)\to SO(3)\); the global obstruction from T305
remains intact.

Reproduce with:
`python3 scripts/audits/t312_t306_fano_jitterbug_s4_identification.py`

- **EXACT_CERTIFICATE:** equality of the T306 local S4 rotation image and
  the T312 proper cube-rotation matrix group.
- **EXACT_CERTIFICATE:** affine-point \(S_3\)/oriented-axis \(C_3\)
  stabilizer correspondence and the even/odd phase split.
- **EXACT_CERTIFICATE:** S4 phase-cocycle composition on the four local
  tetrahedral axes.
- **NOT CLAIMED:** identification of the seven Fano base points with four
  tetrahedral axes, or a faithful global \(GL(3,2)\to SO(3)\) action.
- **OPEN:** physical realization of the derived cocycle by the complete
  moving bar-and-hinge mechanism and identification with Kabai's eight
  circles.


## 9. Binary-octahedral Spin(3) lift of the local Fano–Jitterbug S4

The 24 proper cube rotations have a canonical preimage under
\[
\operatorname{Spin}(3)=SU(2)\longrightarrow SO(3)
\]
of order 48: the **binary octahedral group** \(2O\). In quaternion form
its 48 elements are
\[
\{\pm1,\pm i,\pm j,\pm k\}
\;\cup\;
\left\{\frac{\pm1\pm i\pm j\pm k}{2}\right\}
\;\cup\;
\left\{\frac{\pm e_a\pm e_b}{\sqrt2}:0\leq a<b\leq3\right\},
\]
where \((e_0,e_1,e_2,e_3)=(1,i,j,k)\). Its projection has kernel
\(\{+1,-1\}\) and image exactly the 24-matrix T306/T312 rotation group.

The new audit uses exact arithmetic in \(\mathbb Q(\sqrt2)\), with
rational coefficients represented by Fraction. It verifies:
- all 48 displayed quaternions have norm one and form a group;
- their quaternion action on \(\mathbb R^3\) gives exactly the 24
  proper cube-rotation matrices;
- every rotation has exactly two preimages \(q,-q\);
- a deterministic section \(s:S_4\to2O\) defines a central sign
  \[
  s(g)s(h)=\epsilon(g,h)s(gh),\qquad \epsilon(g,h)\in\{\pm1\};
  \]
- associativity gives the exact 2-cocycle identity
  \[
  \epsilon(g,h)\epsilon(gh,k)
  =\epsilon(h,k)\epsilon(g,hk).
  \]

The audit exhausts all \(24^3=13,824\) triples for this identity. It
also rechecks the T312 \(\mathbb Z/6\) moving-frame phase identity on
all \(24^2\times4=2,304\) pairs/positive tetrahedral axes using the
same projected rotations. The two data are complementary, not
interchangeable: \(t(g,u)\) records the in-plane frame phase, whereas
\(\epsilon(g,h)\) records the sign ambiguity in composing Spin lifts.

This is the precise local spinorial extension:
\[
1\longrightarrow\{\pm1\}
\longrightarrow 2O
\longrightarrow S_4
\longrightarrow1.
\]
It supplies a genuine \(Spin(3)\) lift of each local Fano \(S_4\)
fibre and its Jitterbug rotation representation. It does **not** supply
a lift of the entire \(GL(3,2)\) group into \(Spin(3)\), nor does it
show that the ordinary Jitterbug interval is a closed physical spinor
cycle. As T307 establishes, the single-panel interval has relative
rotation \(2\pi/3\); only a full \(2\pi\) loop in \(SO(3)\) lifts
from \(+1\) to \(-1\), and a \(4\pi\) loop returns to \(+1\).

Reproduce with:
python3 scripts/audits/t312_binary_octahedral_spin_lift.py

- **EXACT_CERTIFICATE:** binary-octahedral group and double-cover projection.
- **EXACT_CERTIFICATE:** central sign 2-cocycle and its identity.
- **EXACT_CERTIFICATE:** local Fano S4 Spin(3) lift compatible with the
  T312 frame-phase cocycle after projection.
- **NOT CLAIMED:** a global \(GL(3,2)\to Spin(3)\) lift or a physical
  720-degree return of the complete Jitterbug linkage.

## 7. Epistemic labels

| Statement | Status |
|---|---|
| Jessen pair-intersection criterion v·w>=-2 | PROVED |
| Kabai/T308 source-extract face-circle graph is K_{2,2,2,2} | EXACT_CERTIFICATE |
| Exhaustive enumeration over all 735471 Jessen 8-subsets | EXECUTED / PASS |
| Number of matching Jessen subsets | EXACT_RESULT: 0 |
| Number of signed-permutation orbits | EXACT_RESULT: 0 |
| Exact graph of the supplied Kabai face-circle extract | EXACT_CERTIFICATE |
| Independent verification against the complete Cloud notebook's final graphics assembly | CONDITIONAL / OPEN |
| Möbius/projective equivalence with Kabai's actual construction | OPEN |
| Equivariant S4 action on the supplied Kabai face-circle model and Jessen/EJ vertex set | EXACT_CERTIFICATE |
| Fixed S4-equivariant action on the generic continuous EJ vertex branch | EXACT_CERTIFICATE |
| Exact S4 phase cocycle on T307 panel frames | EXACT_CERTIFICATE |
| S4 orbit of one panel configuration (size 8, stabilizer 3) | EXACT_CERTIFICATE |
| S4 orbit of one individual edge state (size 24, stabilizer 1) | EXACT_CERTIFICATE |
| Identification of moving panels/hinges with Kabai circles | OPEN |

No full geometric equivalence or physical interpretation is asserted.
