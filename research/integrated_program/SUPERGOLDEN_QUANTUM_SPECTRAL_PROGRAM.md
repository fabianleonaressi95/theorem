# SUPERGOLDEN_QUANTUM_SPECTRAL_PROGRAM — Pellis Core, Weber $S009$ & Operator Requirements

**Certificates:**  
- [`scripts/audits/spinor_720_and_supergolden_audit.py`](../../scripts/audits/spinor_720_and_supergolden_audit.py) (`EXACT_IDENTITY`)  
- `BBGN-Research/certificates/geom_bb_12_pellis_cartan_spectral_audit.py` (`EXACT_IDENTITY` / `PROVED`)  
- [`theorems/S009-weber-dedekind-eta-supergolden-class-invariant.md`](../../theorems/S009-weber-dedekind-eta-supergolden-class-invariant.md)

## 1. Exact Algebraic Results Preserved
1. **Pellis Core Expression (`EXACT_IDENTITY`):**
   $$P_{\mathrm{core}}(\varphi) = 360\varphi^{-2} - 2\varphi^{-3} + (3\varphi)^{-5} = \frac{264373 - 88447\sqrt{5}}{486} = 137.0359991647656393\ldots$$
   with $(3\varphi)^5 = 2694.9112963311\ldots$ (correcting `6158.64` in the source prose).
2. **Weber–Supergolden Identity (`S009`, `EXACT_IDENTITY` + 50-digit `NUMERIC`):**
   For $D=-31$ and $\psi^3-\psi^2-1=0$, $w = 1/\psi$ satisfies $w^3+w-1=0$, and $f(i\sqrt{31}) = \sqrt{2}\,\psi = 2.0726307127439694\ldots$.

## 2. Strict Operator & Physical Requirements (`OPEN`)
- **Non-claim:** Proximity of $P_{\mathrm{core}}(\varphi)$ to CODATA 2022 $\alpha^{-1} = 137.035999177(21)$ is **not** a physical derivation of the fine-structure constant.
- **Required for any physical/quantum model:** (i) Hilbert space $\mathcal{H}$ and measure; (ii) self-adjoint operator $A$ and dense domain $D(A)$; (iii) spectrum and eigenstate selection rule deriving $360, -2, 3^{-5}$ *independently* of $\alpha^{-1}$; (iv) gauge coupling, kinetic normalization, and renormalization scale. All four remain **`OPEN`**.
