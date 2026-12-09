# Q6 multifractal logarithm, paired anisotropic triplets, and Cartan torsion

**Status:** finite Q6 model specification and regression contract, based on the
existing reconstruction in
`research/PSU_Q6_FULLER_MULTIFRACTAL_RECONSTRUCTION_2026-11-28.md`
and `scripts/psu_q6_fuller_multifractal.py`. This note does not introduce a
new coordinate reconstruction and does not claim a continuum physical law.

## 1. The object under discussion: Cartan torsion, not homological torsion

There are two different meanings of “torsion” in this programme:

1. **Cartan/geometric torsion:** the covariant failure of a coframe to close
   around an oriented face when edge vectors are transported by an
   independent connection. This is the nonzero observable audited here.
2. **Integral homology torsion:** finite cyclic summands in a homology group,
   detected by Smith normal form of an integer boundary matrix.

The present multifractal construction concerns the first meaning. The
HNF/SNF discussion for the Q6 cubical chain complex is mathematically
separate. A determinant-one HNF certificate for the ordinary cubical
2-skeleton neither removes nor contradicts nonzero Cartan torsion.

## 2. Two paired anisotropic triplets on the 64-state carrier

Write each Q6 state as ((b,s)in\mathbb Z_2^3\times\mathbb Z_2^3).
The explicit base vectors and fibre sign action are those fixed in the
multifractal reconstruction:
[
p_b=\Gamma(t+Ab),\qquad
\Phi(b,s)=\operatorname{diag}((-1)^{s_1},(-1)^{s_2},(-1)^{s_3})p_b.
]

For each coordinate (j=1,2,3), the two types of Q6 edge are:

- base-bit edge: ((b,s)\to(b\oplus e_j,s)), assigned Fuller axis
  (m_j), with length
  [
  L^B_j=\|\Gamma A e_j\|;
  ]
- fibre-bit edge: ((b,s)\to(b,s\oplus e_j)), assigned Fuller axis
  (m_{j+3}), with state-dependent length
  [
  L^F_{b,j}=2|p_{b,j}|.
  ]

Thus the anisotropy is not one arbitrary six-vector: it is a **paired
3+3 directional structure**. The base triplet is
[
\mathbf L^B=(L^B_1,L^B_2,L^B_3),
]
and the fibre triplet varies with the base state,
[
\mathbf L^F_b=(L^F_{b,1},L^F_{b,2},L^F_{b,3}).
]
The three coordinate labels are paired, while the Fuller axes distinguish
the base and fibre sectors. The fibre triplet is genuinely state-dependent;
it must not be replaced by an isotropic average.

## 3. Multifractal logarithm as the edge-scale cocycle

With parent scale (L_*=4), define
[
r_e=\frac{L_e}{L_*},\qquad 0<r_e<1.
]
The logarithmic scale increment is
[
\ell_e=\log r_e<0.
]
For a directed edge, let (\epsilon_e=+1) in its chosen orientation and
(-1) on the reversed edge. With (\kappa=1), the independent rotational
connection is
[
\boxed{
\Omega_e=\exp\!\left(
\epsilon_e\,\ell_e\,[m_{a(e)}]_\times
\right),\qquad
\Omega_{\bar e}=\Omega_e^{-1}.
}
]
Here (a(e)=j) for a base edge and (a(e)=j+3) for a fibre edge.
The same scale cocycle enters the pressure matrix
[
M(q,\tau)_{vw}=P(v\to w)^q r_{vw}^{-\tau},
\qquad
\mathcal P(q,\tau)=\log\rho(M(q,\tau)).
]
The pressure spectrum and the connection therefore use the same edge
scales, but play distinct roles: pressure controls path statistics and
dimension; the logarithmic rotation controls parallel transport.

## 4. Cartan torsion from the transported coframe closure defect

The oriented edge displacement is
[
\delta_e=\epsilon_e L_e m_{a(e)}.
]
For the square with lower vertex (v), directions (i,j), and opposite
vertex (v_{ij}), define the two developed path displacements in the frame
at (v):
[
d_{ij}=\delta_{v v_i}
       +\Omega_{v v_i}^{-1}\delta_{v_i v_{ij}},
\qquad
d_{ji}=\delta_{v v_j}
       +\Omega_{v v_j}^{-1}\delta_{v_j v_{ij}}.
]
The discrete Cartan torsion observable is
[
\boxed{\mathcal T_{ij}(v)=d_{ij}-d_{ji}.}
]
The based curvature holonomy is separately
[
H_{ij}=P_{ji}^{-1}P_{ij},\qquad
P_{ij}=\Omega_{v_i v_{ij}}\Omega_{v v_i},\quad
P_{ji}=\Omega_{v_j v_{ij}}\Omega_{v v_j}.
]
Curvature and torsion are not identified: (H_{ij}-I) is rotational
holonomy, whereas (\mathcal T_{ij}) is the transported coframe closure
defect. Under local frame changes they transform respectively by conjugation
and vector action at the base vertex.

The existing audit evaluates all 240 positively based Q6 square faces and
checks
[
\min_p\|H_p-I\|>0,\qquad
\min_p\|\mathcal T_p\|>0
]
for the declared reconstruction, (L_*=4), and (\kappa=1). This is a
finite, parameter-specific numerical statement. It is not a theorem that
every anisotropic triplet or every logarithmic connection produces torsion.

## 5. What the regression tests now protect

`tests/test_q6_multifractal_triplet_cartan_torsion.py` checks:

1. the base/fibre 3+3 axis pairing and the state-dependent fibre triplets;
2. the exact logarithmic angle convention used by the Rodrigues connection;
3. inverse transport under edge reversal;
4. strictly contracting scale ratios and negative logarithmic increments;
5. nonzero curvature and Cartan torsion on all 240 elementary squares.

The full numerical reconstruction remains reproducible with:
```bash
python scripts/psu_q6_fuller_multifractal.py --spectrum
python -m unittest discover -s tests -p "test_q6_multifractal_triplet_cartan_torsion.py" -v
```

## 6. Scientific boundary

- **Finite model:** explicit 64-state coordinates, paired anisotropic
  triplets, edge-scale cocycle, independent (SO(3)) connection, and
  facewise Cartan torsion observable.
- **Numerical result:** all 240 square faces have nonzero curvature and
  nonzero Cartan torsion for the stated parameter choices.
- **Not established:** uniqueness of the reconstruction, derivation from
  historical PSU coordinates, a Euclidean (\mathbb R^3) coding, a
  Lorentzian continuum limit, or a physical constitutive law.
- **Not the claim:** nontrivial integral homology torsion of the ordinary
  Q6 cubical complex.

The decisive next mathematical extension is to vary the two triplets and
(L_*,\kappa) independently, locate the zero-torsion locus, and establish
which nonzero-torsion conclusions are stable under admissible changes of
frame assignment and gauge.
