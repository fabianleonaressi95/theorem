# Q6-LATTICE — Minimal formal specification, levels 1+2

**Classification:** design specification (normative document). No implementation is asserted by this document; every interface below is a contract to be implemented and tested.
**Status:** draft for review. Nothing in this document claims quantum resistance, blockchain security, or BFT guarantees.
**Scope:** the deterministic ledger core (level 1: Q6 state complex) and the cryptographic envelope (level 2: NIST post-quantum primitives). Levels 3–5 (Hodge audit layer, consensus, optional quantum channels) are referenced but specified elsewhere.

## 0. Non-negotiable separation

| Layer | Provides | Does not provide |
|---|---|---|
| Q6 geometry (vertices, edges, faces, ∂₁, ∂₂, Δ₁) | Combinatorial structure, flow decomposition, coherence diagnostics | Authentication, non-repudiation, quantum resistance |
| PQC primitives (ML-DSA, ML-KEM, optionally SLH-DSA) | Signatures, key encapsulation, commitments | Geometric or topological structure |
| Hodge residuals (level 3, later) | Soft anomaly scores | Consensus validity or block acceptance |

A block that fails level-1/level-2 checks must be rejected regardless of quorum. Conversely, a quorum majority must never be able to "validate" a block whose geometric or cryptographic certificate is invalid — ordering and truth are separate gates (see PR #625 for the current proof-carrying-geometry direction).

## 1. Level 1 — the Q6 state complex (fixed definition)

### 1.1 Cell structure

The state space is the vertex set of the 6-dimensional hypercube:

```
V   = {0,1}^6                                  (64 vertices)
E   = { (v, v xor e_i) : v in V, i in 1..6 }    (192 edges)
F   = elementary coordinate squares             (240 faces)
     F = { square(v; i, j) : v in {0,1}^6, 1 <= i < j <= 6,
           v_i = v_j = 0 fixed orientation }
```

Cell counts verified independently: |V|=64, |E|=192, |F|=C(6,2)·2⁴=240. Betti data of the cubical 2-skeleton: (b₀,b₁,b₂)=(1,0,111); of the full cube: b₀=1, b_{k>0}=0 (see `theorems/Q6-hexagram-cubical-betti-bridge.md` and the referee certificate in `audits/q6_cubical_betti_exact.py`).

### 1.2 Orientations (normative)

- Each edge e_i(v) = (v, v⊕e_i) is oriented from v to v⊕e_i (i.e. 0→1 flip direction). This is the canonical cubical orientation and must be used by every implementation.
- Each square face is oriented by the boundary convention ∂(I_i × I_j) with the standard cubical sign rule; consistent orientations are mandatory because B₁B₂ = 0 depends on them.
- Any reorientation of a cell must be recorded as a signed gauge transformation and must leave all reported energies, Betti numbers and residuals invariant (regression-tested in `tests/test_qc_chain_hodge.py`).

### 1.3 Boundary operators

```
B1 : C1 -> C0   (64 x 192)   vertex-edge incidence, entries {-1,0,+1}
B2 : C2 -> C1   (192 x 240)  edge-face incidence, entries {-1,0,+1}
```

Required identities, to be verified exactly over ℤ in every audit run:

```
B1 @ B2 = 0        (chain identity)
rank(B1) = 63      (connected 1-skeleton)
rank(B2) = 129     (square boundaries span the cycle lattice — verified torsion-free over ℤ)
```

### 1.4 Transaction encoding as a 1-cochain

A transaction window W (a set of observed directed transfers between ledger entities mapped onto Q6 states) is encoded as an edge cochain

```
f_W ∈ R^{192},   f_W(e) = signed net flow on edge e within W
```

Normative rules:

1. The encoder E : (ledger event) → (edge index, sign) must be deterministic, publicly specified, and versioned. The encoding function itself is part of the block's canonical payload.
2. f_W is a *measurement*, not a proof: it records observed flows, not asserted validity.
3. For level 1+2 this document fixes only the encoding interface; anomaly semantics belong to level 3.

### 1.5 Hodge operators (level-1 diagnostics only)

```
Delta0 = B1 B1ᵀ
Delta1 = B1ᵀ B1 + B2 B2ᵀ          (192 x 192)
Delta2 = B2ᵀ B2
```

For every processed window, the implementation must be able to compute:

```
f = f_exact + f_coexact + f_harmonic     (orthogonal Hodge decomposition)
E(f)   = 0.5 fᵀ Delta1 f                  (Dirichlet energy)
C(f)   = exp(-beta E(f))                  (coherence, beta a declared parameter)
```

These quantities are **diagnostics published as metadata**. In levels 1+2 they carry no validity bit. Any future promotion of a residual to a hard gate requires a separate specification and adversarial test suite (level 3+).

## 2. Level 2 — cryptographic envelope (NIST PQC only)

### 2.1 Primitive selection

| Purpose | Primitive | Standard |
|---|---|---|
| Block/transaction signatures | ML-DSA (Dilithium) | FIPS 204 |
| Session key establishment | ML-KEM (Kyber) | FIPS 203 |
| Hash-based fallback signature | SLH-DSA (SPHINCS+) | FIPS 205 (optional) |

Rules:

- No custom lattice/code-based scheme may be substituted for these primitives without a published reduction to a standard hard problem (LWE/SIS/Module-LWE or syndrome decoding). A geometric construction alone — Q6, PRISM, Cartan multifractal weights, logarithmic scales — provides **no** decoding hardness and must never be described as contributing cryptographic security.
- Private keys never appear in the geometric layer, in Hodge residuals, or in any published audit artifact.

### 2.2 Signed payload (normative layout)

Every block header contains, at minimum:

```
header = {
  version            : uint32,
  prev_hash          : bytes32,          // hash chain
  merkle_root        : bytes32,          // transaction commitments
  q6_state_root      : bytes32,          // commitment to (encoder version, f_W summary)
  geometry_commit    : bytes32,          // OPTIONAL at level 2; REQUIRED if level-3 gate enabled
  signer_id          : bytes32,          // ML-DSA public key identifier
  signature          : ML-DSA signature over canonical(header || payload)
}
```

`canonical(...)` is a fixed serialization (e.g. length-prefixed fields, no ambiguity) that every verifier must reproduce bit-exactly. The signature covers the geometry commitment when present, binding the geometric profile to the block identity — this is the level-2 half of the proof-carrying-geometry design in PR #625.

### 2.3 Verification order (normative)

A replica MUST reject a block at the first failing check, in this order:

1. **Structural:** header parses; version supported; hash chain links to accepted tip.
2. **Cryptographic:** ML-DSA signature verifies under `signer_id`; key is authorized for the proposing role.
3. **Geometric-commitment consistency (if present):** `geometry_commit` recomputes from the declared encoder version and flow summary; mismatch → reject.
4. **State transition:** payload applies cleanly to the replica's local state (double-spend, balance, sequence checks).
5. **Consensus:** only after 1–4, the block enters BFT ordering (level 5, out of scope here).

Quorum votes are collected **after** steps 1–4. A PREPARE vote on a block that fails any earlier check is invalid by definition and must not be counted.

## 3. Interfaces to be implemented (contract list)

| ID | Interface | Owner layer | Acceptance test |
|---|---|---|---|
| I-1 | `q6_complex()` → (B1, B2) exact integer boundary matrices | 1 | B1B2=0 over ℤ; ranks 63/129; Betti (1,0,111) on 2-skeleton |
| I-2 | `encode_window(events, encoder_version)` → f ∈ ℝ¹⁹² | 1 | deterministic; versioned; documented edge-index map |
| I-3 | `hodge_diagnostics(f, B1, B2)` → {exact, coexact, harmonic, E, C} | 1/3 | reconstruction residual < tol; components orthogonal |
| I-4 | `sign_block(header_payload)` / `verify_block(...)` via ML-DSA | 2 | round-trip; tamper-evident; wrong-key rejection |
| I-5 | `geometry_commit(encoder_version, f_summary)` → bytes32 | 2/3 | stable under reorientation gauge; changes when profile changes |
| I-6 | `validate_block(header, payload, state)` implementing §2.3 order | 2 | each rejection path has a dedicated negative test |

## 4. Explicit non-goals for levels 1+2

- No claim that Hodge residuals, Betti numbers, curvature, or coherence detect fraud.
- No claim that the Q6 encoding is a proof system.
- No claim of post-quantum security beyond the selected NIST primitives.
- No persistent-homology or TDA pipeline in this level.
- The golden-ratio/fractal-security intuition (harmonic peaks vs. log-scale compensation) is **heuristic motivation only**; any security claim derived from it requires an explicit reduction, which does not currently exist.

## 5. Open items before level 3

1. Fix the encoder E for transaction windows on real ledger data (currently abstract).
2. Choose canonical serialization and commitment scheme for `q6_state_root` / `geometry_commit`.
3. Decide whether `geometry_commit` is mandatory at level 2 or gated behind the level-3 certificate path.
4. ML-DSA parameter set selection (ML-DSA-44/65/87) and key-rotation policy.
5. Reference implementation language and constant-time requirements for signature handling.

---

*This specification separates structure from secrecy on purpose: geometry organizes and diagnoses; NIST primitives authenticate. Security claims beyond that separation are out of scope until separately specified and adversarially tested.*
