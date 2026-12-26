# Q6 Cartan: factorial ablation of the cubical 2+2 / Palatini gap

## Status and reproducibility

**EXACT_ASSEMBLY_IDENTITY (within the implemented finite-dimensional action and floating-point tolerance):** the action-matched cubical 2+2 contraction agrees with the implemented Palatini curvature-sector directional derivative in all 144 sampled link-generator cases for both placement conventions when the curvature is averaged over all four complementary faces, the bivector is built from cell-averaged coframes, and the full derivative of transport is included.

CI: [run #18](https://github.com/fabianleonaressi95/theorem/actions/runs/47162638980), commit `4b28c5c0685346e6344ed62ec2204b73dfe51e38`. The 16-way audit evaluated 2,304 cases; the matched-kernel and factorial tests passed (5 tests). The full matrix is a numerical computation using the implemented 80-term logarithm polynomial, up to floating-point arithmetic.

## Design

The 16 configurations independently vary four binary factors:

- **P — placement:** Alexander–Whitney (AW: lower I / upper J) or symmetric mean of AW and reverse placement.
- **A — curvature sampling:** one placement-selected complementary face or the average of all four parallel complementary faces.
- **B — bivector:** Whitney face-cochain bivector or half-antisymmetrized wedge of cell-averaged coframes.
- **T — transport derivative:** frozen base transport or full derivative of (P\Omega P^{-1}), including (dP) and (d(P^{-1})).

Each configuration has the same 144 cases: 24 representative links (six coordinate directions, base Hamming weights 0, 1, 2, 5), six real \(\mathfrak{sl}(2,\mathbb C)\) generators per link, and ten incident 4-cells per varied link.

All factorial contractions use the action-matched normalization: half-antisymmetrized bivector and internal contraction with (1/\eta_d). The historical raw pairing in PR #730 used a different normalization; its raw pairing values must not be directly equated to the values in this factorial matrix.

## Results

Residual means absolute difference between the factorial pairing and the implemented Palatini curvature-sector derivative. Zero means residual at most (10^{-10}).

| Placement | Sampling | Bivector | Transport | Zero residual / 144 | Max abs. residual | Mean abs. residual |
|---|---|---|---|---:|---:|---:|
| AW | single | Whitney | frozen | 0 | 6.0645517168 | 1.3717673311 |
| AW | single | Whitney | full | 0 | 6.0645517168 | 1.3721020954 |
| AW | single | cell | frozen | 0 | 6.0520172711 | 1.3744011193 |
| AW | single | cell | full | 0 | 6.0520172711 | 1.3746041236 |
| AW | four-face | Whitney | frozen | 0 | 0.0554298019 | 0.0155163647 |
| AW | four-face | Whitney | full | 0 | 0.0451909014 | 0.0086363330 |
| AW | four-face | cell | frozen | 36 | 0.0600852002 | 0.0115271193 |
| **AW** | **four-face** | **cell** | **full** | **144** | **5.5511151231e-15** | **1.1184177860e-15** |
| symmetric | single | Whitney | frozen | 0 | 2.5227728312 | 0.7735921426 |
| symmetric | single | Whitney | full | 0 | 2.5404271397 | 0.7740149216 |
| symmetric | single | cell | frozen | 0 | 2.5096463359 | 0.7663141299 |
| symmetric | single | cell | full | 0 | 2.5179012284 | 0.7671997086 |
| symmetric | four-face | Whitney | frozen | 0 | 0.0620278822 | 0.0127824943 |
| symmetric | four-face | Whitney | full | 0 | 0.0188452529 | 0.0046529602 |
| symmetric | four-face | cell | frozen | 36 | 0.0600852002 | 0.0115271193 |
| **symmetric** | **four-face** | **cell** | **full** | **144** | **5.5511151231e-15** | **1.1184177860e-15** |

## Interpretation of the ablation

1. **Four-face sampling is the dominant correction.** Moving from one selected face to the four-face average sharply reduces the residual in every matched pair of the other factors. In the sampled matrix, this is the large structural change.
2. **The cell-averaged coframe bivector is necessary for the exact matched corner.** With four-face averaging and full transport, the Whitney bivector retains a nonzero residual (mean (8.6363\times10^{-3}) for AW and (4.6530\times10^{-3}) for symmetric placement); the cell bivector reduces it to roundoff.
3. **Differentiating transport is necessary for the exact matched corner.** With four-face averaging and cell bivector but frozen transport, 36/144 cases happen to fall below threshold, while the maximum residual remains (6.0085\times10^{-2}). Including (dP) and (d(P^{-1})) yields all 144 residuals at roundoff.
4. **AW versus symmetric placement does not affect the matched identity** for the four-face / cell-bivector / full-transport corner: both give the same 144/144 identity result and same residual statistics.

The earlier PR #730 mismatch therefore is not repaired by changing only the face placement. The successful action-matched assembly requires the combination of four-face curvature averaging, cell-averaged coframe bivectors, and full transport differentiation.

## One-cell numerical identity gate

For the single-cell regression case ((mathrm{free},mathrm{base})=((0,1,2,3),0)), varied link ((0,1)), generator 0, CI reports:

- matched pairing: (0.5096402422031999);
- Palatini curvature sector: (0.5096402422031998);
- residual: (1.1102230246251565\times10^{-16});
- coframe-transport sector: (-0.0015055232587578944);
- total directional derivative: (0.508134718944442).

This confirms the decomposition
\[
D S = D S_{\mathrm{coframe}} + D S_{\mathrm{curvature}}
\]
for that regression cell and the assembly identity of the matched kernel.

## Epistemic limits

- **Verified by CI:** the 2,304-case factorial program completed; the two focused test files passed (5 tests); the matched one-cell identity gate passed.
- **Numerical:** the 144-case equality across each matched-corner configuration is established for the configured non-flat background and the implemented 80-term logarithm polynomial, within floating-point tolerance.
- **Not established:** an independent discrete Stokes theorem, a cochain-map theorem for arbitrary cubical data, convergence, a continuum Palatini/Einstein–Cartan equivalence, or a universal identity beyond the tested implementation and domain.
- **No causal overclaim:** the factorial matrix isolates which implementation choices are needed for this tested action-matched identity; it does not prove that these choices are uniquely forced by a general geometric principle.
