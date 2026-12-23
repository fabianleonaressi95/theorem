# T303d — Continuous path lifting of the two tetrahedral parity classes

## Mathematical point

For the covering map
\[
p:S^3\cong\operatorname{Spin}(3)\longrightarrow SO(3),
\]
every continuous path \(U:[0,1]\to SO(3)\), together with a chosen initial lift \(q(0)\in p^{-1}(U(0))\), has a unique continuous lift \(q:[0,1]\to S^3\). This is the covering-space path-lifting theorem.

Thus a relative rotation passing through angle \(\pi\) does not obstruct path lifting. It obstructs a pointwise *principal representative* rule because the two axis orientations meet at scalar part zero. T303c proves that the initial axis orientation cannot be selected from the half-turn matrix alone in an SO(3)-equivariant way.

## Algorithm

For every oriented edge of each of the six four-cycles in the two sign-parity tetrahedra, define
\[
U_{ab}(s)=R_a(s)^T R_b(s).
\]
At the initial pseudo-arclength sample, select one quaternion representative by an explicit gauge: nonnegative scalar part, and at scalar zero lexicographically positive axis. At each next sample, choose between \(q\) and \(-q\) to have positive inner product with the preceding quaternion. This is the numerical continuation of the unique covering-space lift from the chosen initial value.

For each four-cycle, multiply the four lifted edge quaternions at every path sample. Since the SO(3) product telescopes to identity, the product must be central, \(+1\) or \(-1\). Continuity makes this sign constant along the path. The code checks constancy, centrality residual, and sampling resolution.

## Interpretation and limits

- The path-lift theorem is exact once a continuous path and an initial lift are specified.
- The computed frame field is a numerical pseudo-arclength reconstruction; the script audits its sampled transport.
- The initial gauge is explicit but not intrinsic. Reversing the initial lift on any one edge reverses the corresponding cycle product. Therefore the resulting cycle sign is a *based, gauge-dependent* quantity, not an absolute invariant of the unbased tetrahedral cycle.
- The two parity classes are not thereby identified with Q6's left/right seven-point Fano channels. That requires an explicit incidence-preserving and equivariant map.
- No physical spinor or actuator interpretation is claimed.

## Reproduction

    python -m unittest tests.test_t303d_continuous_parity_path_lift -v
    python scripts/audit_t303d_continuous_parity_path_lift.py

## Latest CI result (2026-12-22)

GitHub Actions run [51043066920](https://github.com/fabianleonaressi95/theorem/actions/runs/51043066920) completed successfully. The sampled path has 26 pseudo-arclength frames. All six four-cycles (three in each parity tetrahedron) have a constant transported Spin sign \(-1\) under the declared initial gauge. The maximum cycle-product noncentral residual is \(5.91\times10^{-16}\); the maximum adjacent lifted-quaternion step is about \(4.864^\circ\), and the minimum absolute adjacent quaternion dot product is \(0.999099\). These values support numerical continuity at the chosen sampling resolution; they are not an exact symbolic certificate for the underlying continuous Jitterbug path.

## Epistemic status

- **EXACT:** uniqueness/existence of the continuous lift from a chosen initial quaternion.
- **EXACT:** no canonical SO(3)-equivariant initial oriented axis can be extracted from a half-turn matrix alone (T303c).
- **NUMERICALLY AUDITED:** continuation of all six four-cycles along the sampled Jitterbug pseudo-arclength path, including centrality and sign constancy.
- **NOT CLAIMED:** gauge-independent cycle signs.
- **OPEN:** Fano-channel identification and physical spinor assignment.
