# T276-I — C60/Q6: three diagonal axes, radial zero label, and golden-section cosine

**Status:** exact combinatorial audit of the label partition; exact Stachel golden-parameter identities recovered from T276-E; geometric interpretation conditional on a chosen spherical frame; C60/Q6 graph and operator intertwiners remain open/obstructed as stated below.

## 1. Recovering the actual prior construction

The primary source is `research/C60-Q6-KINEMATIC-001.md` (linked to issue #1332). It defines the proposed count as

\[
64=60\; (\text{C60 labels})+3\; (\text{axis labels})+1\; (\text{radial label}).
\]

A Q6 state is a pair \((u,v)\in\mathbb F_2^3\times\mathbb F_2^3\), encoded by integers \(u,v\in\{0,\ldots,7\}\). The source's symmetry-selected choice is

\[
N=\{(0,0)\},\qquad
A=\{(1,1),(2,2),(4,4)\},\qquad
V=Q_6\setminus(N\cup A).
\]

Here 1,2,4 are the three coordinate basis vectors of \(\mathbb F_2^3\). Exact enumeration gives

\[
|N|=1,\quad |A|=3,\quad |V|=60.
\]

This is the precise meaning of the 3+1 exceptional labels. The three axes are the diagonal copies of the three coordinate basis vectors; the fourth label is the zero pair. It is not four eigenvectors of eigenvalue +1.

## 2. Meridian/equator geometry

Choose a spherical reference frame \((e_x,e_y,e_z)\). The two meridian planes \(xz\) and \(yz\) intersect in the polar \(z\)-axis. The equatorial plane \(xy\) intersects them in the \(x\)- and \(y\)-axes:

\[
(xz)\cap(yz)=\mathbb R e_z,\quad
(xz)\cap(xy)=\mathbb R e_x,\quad
(yz)\cap(xy)=\mathbb R e_y.
\]

The three Q6 labels \((1,1),(2,2),(4,4)\) encode these three frame directions. This is a chosen frame/gauge, not a canonical icosahedral triple. The fullerene's intrinsic symmetry axes are six 5-fold, ten 3-fold and fifteen 2-fold unoriented axes.

The extra label \((0,0)\) is the distinguished radial/zero anchor in the state partition. The actual spherical constraint is imposed on every fullerene vertex:

\[
r_i=c+R u_i,\qquad \|u_i\|=1
\quad\Longleftrightarrow\quad
\|r_i-c\|^2=R^2,\qquad i=1,\ldots,60.
\]

Thus the radial constraint is not an extra C60 vertex. The zero label is not a radial eigenmode. In particular it is **not** the constant function in \(\ker L(Q_6)\); that constant function is a vector in the 64-dimensional function space, not one state label.

## 3. Exact relation with the canonical Q6 partition

The standard decomposition of the labels by zero/nonzero factors is

\[
1+7+7+49.
\]

Removing \((0,0)\) and the three diagonal basis pairs leaves the exact residual block counts

\[
0+7+7+46=60.
\]

So the 60 labels consist of all seven left-only states, all seven right-only states, and 46 of the 49 mixed states. The three removed mixed states are exactly \((1,1),(2,2),(4,4)\).

This is a set partition, not a statement that the residual 60 labels inherit the C60 graph edges.

## 4. Symmetry audit

The exact finite audit enumerates all 168 elements of \(GL(3,2)\).

- The stabilizer of the three basis vectors as a set has order 6 and is precisely the coordinate-permutation subgroup \(S_3\).
- The diagonal action \(g\cdot(u,v)=(gu,gv)\) preserves the axis triple only for this \(S_3\), not for all of \(GL(3,2)\).
- Factor swap \((u,v)\mapsto(v,u)\) preserves the partition.
- Bitwise complement \((u,v)\mapsto(u+\mathbf1,v+\mathbf1)\) does not preserve the exceptional 3+1 set.

This matters: the 3+1 partition has a natural diagonal-coordinate symmetry and factor-swap symmetry, but not full \(GL(3,2)\) symmetry and not complement symmetry. These failures must be carried into any later equivariance claim.

## 5. C60 correspondence and graph obstruction

The rotational icosahedral group \(I\cong A_5\) acts regularly on the 60 C60 vertices, giving a set-level identification with a 60-element torsor after choosing a basepoint. A bijection from those vertices to \(V\) is possible as a set map. It is not automatically canonical or equivariant.

It cannot preserve graph adjacency when the target is the raw Q6 Hamming graph: C60 contains pentagonal 5-cycles, while Q6 is bipartite. This is a graph-theoretic obstruction, not an obstruction to a set bijection or to a different weighted/incidence operator.

## 6. Recovered golden-section factor in Stachel's cosine

This is the exact cosine observation already audited in T276-E / PR #1617. The key distinction is between two different angles in Stachel's Jitterbug motion.

For the edge-division parameter \(t\), put

\[
\ell(t)=\sqrt{3t^2-3t+1}.
\]

Stachel's face-rotation angle \(\tau(t)\), measured between a moving equilateral panel and its original octahedral face, satisfies

\[
\sin\tau(t)=\frac{t\sqrt3}{2\ell(t)},\qquad
\boxed{\cos\tau(t)=\frac{2-3t}{2\ell(t)}}.
\]

At the two golden-section parameters

\[
t=\frac1\Phi=\frac{\sqrt5-1}{2},
\qquad
t=\frac1{\Phi^2}=\frac{3-\sqrt5}{2},
\qquad
\Phi=\frac{1+\sqrt5}{2},
\]

the exact evaluations are

\[
\boxed{
t=\frac1\Phi:
\quad \cos^2\tau=\frac{7-3\sqrt5}{16}
}
\]

and

\[
\boxed{
t=\frac1{\Phi^2}:
\quad \cos\tau=\frac{\sqrt{10}}4.
}
\]

The first identity is deliberately stated for \(\cos^2\tau\), avoiding an unnecessary sign ambiguity. With Stachel's parameter convention \(0<t<1\), the cosine itself is positive at both displayed golden landmarks.

**Do not confuse this with the fixed dihedral angle** \(\varphi\) between adjacent moving triangular panels:

\[
\tan(\varphi/2)=\sqrt2,\qquad
\sin(\varphi/2)=\sqrt{2/3},\qquad
\boxed{\cos\varphi=-\frac13}.
\]

Thus the golden field enters the *parameter-dependent face-rotation cosine* \(\cos\tau(t)\), while the panel-to-panel dihedral cosine remains the rational constant \(-1/3\). These angles have different geometric definitions.

There is a second, independent golden-ratio identity in the Coxeter–Stott vertex family. The nonzero coordinate magnitudes are \(t\) and \(1-t\), so the positive shape ratio is

\[
s_{\rm shape}(t)=\frac{\max(t,1-t)}{\min(t,1-t)}.
\]

At \(t=1/\Phi\) or \(1/\Phi^2\),

\[
\boxed{s_{\rm shape}=\Phi.}
\]

At \(t=1/2\), this ratio is 1 (cuboctahedral landmark); at \(t=1/3\) or \(2/3\), it is 2 (Jessen vertex-shape landmark). The two golden parameters therefore select the regular-icosahedral shape in this family.

A familiar pentagonal chord identity expresses the same number in angular form:

\[
\boxed{\Phi=2\cos(\pi/5)}.
\]

This follows from the regular-pentagon diagonal/side ratio. It is a useful bridge between the pentagonal geometry and the golden field, but it is not by itself a derivation of Stachel's \(\tau\)-formula; that derivation comes from the moving-panel coordinates above.

### What this does and does not establish

- **EXACT:** the Stachel cosine formula and its two golden-parameter evaluations.
- **EXACT:** the Coxeter–Stott shape ratio equals \(\Phi\) at the same two parameter values.
- **EXACT:** the fixed panel dihedral has cosine \(-1/3\), independent of \(t\).
- **OPEN:** a direct operator intertwiner connecting this angle/cosine to the Q6 60-state residual representation.
- **OPEN:** a proof that the full completed Jessen polyhedron is reached by the same rigid-panel mechanism; the exact vertex-set match is not a complete mechanism proof.

Primary source: H. Stachel, “The HEUREKA-Polyhedron” (1991), pp. 448–450, [author's PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf). The exact parameter and vertex-set checks are recorded in [PR #1617](https://github.com/fabianleonaressi95/theorem/pull/1617).

## 7. Reproducibility

Run:

```bash
python -m scripts.audit_t276i_c60_q6_3axes_radial
python -m unittest tests.test_t276i_c60_q6_3axes_radial -v
```

The audit writes `research/T276I_C60_Q6_3AXES_RADIAL_AUDIT.json`.

## 8. Epistemic ledger

| Claim | Status |
|---|---|
| Label partition \(64=60+3+1\) | **EXACT_COMBINATORIAL** |
| Residual split \(7+7+46\) | **EXACT_COMBINATORIAL** |
| Stabilizer of axis triple is \(S_3\) of order 6 | **EXACT_COMBINATORIAL** |
| Frame interpretation via two meridians and equator | **CONDITIONAL** on chosen frame |
| Radial constraint for all 60 C60 vertices | **GEOMETRIC MODEL CONDITION** |
| Zero label equals Laplacian null eigenvector | **FALSE CATEGORY IDENTIFICATION** |
| C60-to-residual-label graph embedding preserving Hamming adjacency | **IMPOSSIBLE** |
| C60-to-residual-label set bijection/intertwiner | **OPEN** |
| Stachel golden-parameter cosine identities | **EXACT** |
| Golden cosine to Q6 operator intertwiner | **OPEN** |
| Full A5 or complement equivariance of this 3+1 partition | **NOT ESTABLISHED**; complement does not preserve it |

## References

- Internal primary source: `research/C60-Q6-KINEMATIC-001.md`, connected to issue #1332.
- H. Stachel, “The HEUREKA-Polyhedron” (1991), pp. 448–450, [author's PDF](https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf).
- H. S. M. Coxeter, *Regular Polytopes*, Dover.
- M. S. Dresselhaus, G. Dresselhaus, P. C. Eklund, *Science of Fullerenes and Carbon Nanotubes*, Academic Press (1996).
- H. H. Abu Bakar, *Icosahedral symmetry and its application to possible models of the fullerene molecule C60* (1993).
- Fan R. K. Chung, *Spectral Graph Theory*, CBMS (1997).
