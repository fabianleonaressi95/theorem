# GEOM-NARESSI-06 — Double-oriented infinity, celestial sphere and Poincaré compactification

**Status:** research dossier; exact elementary topology/algebra separated from proposed Naressi interpretation.  
**Scope:** reconcile the failed attempts to identify Fano incidence, Pascal configurations and oriented infinity without forcing incompatible structures together.

## 1. The key correction: three different constructions

Let (x\in\mathbb R^3), (r=\|x\|), and (n\in S^2).

1. **Radial (or Poincaré-hemisphere) compactification.** The maps
   [
   p_\pm(x)=\pm\frac{(x,1)}{\sqrt{1+\|x\|^2}}\in S^3\subset\mathbb R^4
   ]
   identify two open hemispheres (H_+\) and (H_-\) with two copies of \(\mathbb R^3\). Their closures are closed 3-balls. Their common boundary is the equator \(S^2\subset S^3\). Thus the two *interior sheets* are distinct, but their compactified closures meet along the equator. They are not two disjoint boundary spheres.

2. **Oriented directions.** The radial boundary of one copy of \(\mathbb R^3\) is \(S^2\): a direction \(n\) and its opposite \(-n\) are distinct. This is the natural celestial sphere of oriented directions for a chosen observer and Euclidean frame.

3. **Real projective directions.** The unoriented direction space is
   \[
   \mathbb{RP}^2=S^2/(n\sim -n).
   \]
   The map \(S^2\to\mathbb{RP}^2\) is the antipodal double cover. The projective plane at infinity of \(\mathbb{RP}^3\) is \(\mathbb{RP}^2\), not \(S^2\).

These spaces must not be conflated. In particular, the phrase “two sheets of infinity” can mean (a) two hemispherical copies of the affine chart in \(S^3\), or (b) the two oriented lifts \(n,-n\) of one projective direction. They are related but are not the same construction.

## 2. Exact compactification formula

For \(x=rn\), with \(r\geq0\) and \(n\in S^2\),
\[
p_+(rn)=\frac{(rn,1)}{\sqrt{1+r^2}}
\xrightarrow[r\to\infty]{}(n,0).
\]
For the second chart,
\[
p_-(rn)=-\frac{(rn,1)}{\sqrt{1+r^2}}
\xrightarrow[r\to\infty]{}(-n,0).
\]
As \(n\) ranges over \(S^2\), both limits range over the same equator. The sign labels the hemisphere/chart; the equatorial point also depends on the direction. The two closed hemispheres glue along this equator to form \(S^3\).

The inverse on the positive hemisphere is \(x=u/t\), where a point is written \((u,t)\in S^3\) with \(t>0\). On the negative hemisphere use the corresponding signed chart. This gives a precise atlas, not an assertion that the boundary consists of two disjoint copies.

## 3. Projective quotient

The standard double cover
\[
S^3\longrightarrow\mathbb{RP}^3,\qquad q\mapsto[q]
\]
identifies \(q\sim-q\). It restricts on the equator to
\[
S^2\longrightarrow\mathbb{RP}^2,\qquad n\mapsto[n].
\]
Consequently the projective boundary forgets the orientation of a direction. The oriented celestial sphere retains it.

The quotient is a deck transformation, not a physical operation. Whether an application treats antipodal directions as equivalent is additional modelling data.

## 4. Transformation audit

- A proper spatial rotation \(R\in SO(3)\) acts by \((u,t)\mapsto(Ru,t)\), preserves each hemisphere, and acts on the equator by \(n\mapsto Rn\).
- The central antipodal map on \(S^3\), \(q\mapsto-q\), exchanges the two hemispheres and induces the projective quotient.
- A spatial reflection \(A\in O(3)\setminus SO(3)\) acts by \((u,t)\mapsto(Au,t)\). It preserves the hemisphere label but reverses spatial orientation. It must not be confused with the central antipodal map.
- Time reversal, parity, eye exchange and sheet exchange are different operations unless an explicit representation identifies them.

This distinction is essential for the Q6/Majorana discussion: the known left/right (SO(3)_L\times SO(3)_R\) covariance does not, by itself, identify either factor with a sheet of infinity.

## 5. Relation to the fixed conic and the failed PR bridges

The Naressi quadric family
\[
Q_u:XZ-Y^2-uW^2=0
\]
has fixed boundary conic \(XZ-Y^2=0\) in \(W=0\). The fixedness of this conic is an exact algebraic fact. A lift of this conic to oriented directions, and its compatibility with Pascal/Brianchon configurations under the two-sheet construction, are **OPEN**.

The failed or incomplete bridges impose useful constraints:

- The Fano plane is a finite incidence structure; six generic points on a conic do not become its seven lines. Do not identify Pascal incidence with Fano incidence.
- A \(C_7\)-action or Fourier decomposition does not canonically select a real 2D sector without extra geometric data.
- The Fano module does not canonically split into two eye triplets. The Vesica/ordered binocular datum is additional structure, not a consequence of abstract incidence.
- The Q6 spherical chart construction was explicitly noncanonical. It cannot be promoted to a canonical map \(Q_6\to S^2\) without a new proof.

These are not reasons to abandon the construction. They tell us to keep base geometry, orientation cover, finite incidence fibre and binocular reduction as separately typed objects.

## 6. Five exact audit obligations

**T1 — Hemisphere chart.** Verify \(\|p_\pm(x)\|=1\), the sign of the last coordinate, injectivity on each chart, and the inverse formula.

**T2 — Boundary.** Verify the radial limit \(p_+(rn)\to(n,0)\), and show that the boundary is one \(S^2\) for each compactified affine chart. Verify that the two chart closures share the same equator.

**T3 — Projective quotient.** Verify that the antipodal quotient on the equator is exactly \(\mathbb{RP}^2\), and that each projective direction has exactly two oriented lifts.

**T4 — Group actions.** Verify separately proper rotations, spatial reflections and central antipodal sheet exchange. Do not conflate determinant sign with sheet label.

**T5 — Fixed conic.** Verify symbolically that the restriction of \(Q_u\) to \(W=0\) is independent of \(u\). This is only the boundary invariance certificate; no oriented lift or Pascal transport theorem is claimed.

## 7. Epistemic register

- **PROVED (elementary):** the hemisphere charts, their common equator, the antipodal cover \(S^2\to\mathbb{RP}^2\), and the stated group actions.
- **EXACT_CERTIFICATE (symbolic):** parameter-independence of the projective boundary conic.
- **OPEN:** a canonical oriented lift of the fixed conic; a canonical gluing/transition rule adapted to the user's E–N–Z axes; compatibility with Pascal/Brianchon; a canonical Q6 discretization; any identification of sheets with eyes, Majorana triples, positive/negative energy or physical time orientation.

## 8. References and conceptual anchors

- Standard real projective geometry: \(\mathbb{RP}^n=S^n/(x\sim-x)\), with the antipodal double cover.
- Poincaré compactification of dynamical systems: compactifies the affine chart by a sphere of directions; conventions differ between hemisphere, radial and projective models, so the convention must always be stated.
- Celestial sphere: observer-centred sphere of oriented spatial directions; antipodal points represent opposite sky directions.

This dossier records the precise mathematical interfaces first. Physical interpretations are hypotheses, not consequences of the compactification alone.
