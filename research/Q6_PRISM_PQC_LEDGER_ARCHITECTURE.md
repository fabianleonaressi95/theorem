# Q6–PRISM post-quantum ledger: architecture and prototype

**Status:** research prototype / specification v0.1. Not a production blockchain, not a quantum blockchain, and not a cryptographic security proof.

## Decision

The first implementation is a **hybrid post-quantum ledger**:

- Q6 supplies a finite, auditable state/adjacency carrier: 64 vertices and 192 undirected edges, with a transition allowed only when two 6-bit labels differ in one bit.
- PRISM is reserved for a later multi-scale / product-complex extension. It is not silently identified with Q6.
- Existing Q6 cochain, Hodge, and Cartan work supplies optional audit layers over recorded events. These layers do not establish consensus or transaction validity by themselves.
- Classical Byzantine-fault-tolerant (BFT) consensus orders blocks. Post-quantum signatures authenticate transactions and validator votes.
- Quantum networking, QKD, or quantum random-number generation are optional transport/entropy experiments, not prerequisites for this design.

## Layered architecture

| Layer | v0.1 choice | Security / mathematical boundary |
|---|---|---|
| State carrier | Q6 vertices 0..63; edges differ by one bit | A finite topology, not a cryptographic lattice |
| Event encoding | Canonical UTF-8 JSON; SHA-256 transaction IDs | Serialization must be deterministic and schema-versioned |
| Integrity | Domain-separated Merkle root and hash-linked blocks | Hash security assumptions are conventional; no Q6 hardness claim |
| Identity/signatures | NIST ML-DSA-65 profile as initial candidate | Must use a vetted implementation and exact FIPS 204 encoding |
| Key establishment | ML-KEM-768 for authenticated channel setup | KEM does not sign transactions; authentication is separate |
| Ordering | Classical BFT (e.g. a carefully specified 3f+1 validator protocol) | Liveness/safety require synchrony assumptions, quorum rules and validator governance |
| Geometric audit | Q6 edge cochains; later DEC/Hodge and Cartan observables | Audit metadata only; never a consensus oracle in v0.1 |
| PRISM extension | Product-complex / multiscale event projection | Open until incidence maps and compatibility tests are specified |

The NIST profiles are candidates, not an assertion that the repository contains a conformant implementation. The prototype exposes a signer/verifier boundary and uses a clearly labelled test-only fake signer in unit tests. Do not deploy that fake signer.

## Minimal mathematical model

Let (V(Q_6)=\{0,1\}^6), (|V|=64), and
[
E(Q_6)=\{\{u,v\}: d_H(u,v)=1\},\qquad |E|=6\,2^5=192.
]
A ledger event is an oriented traversal (e=(u,v)) of an underlying undirected Q6 edge, plus an application payload (m). The signed message is a canonical serialization (C(e,m)). The transaction identifier is
[
\operatorname{txid}=H(\texttt{Q6TX}\parallel C(e,m,\text{key-id},\text{signature})).
]
For a block with ordered transaction identifiers (t_1,\ldots,t_n), compute a domain-separated Merkle root (R=\operatorname{Merkle}(t_1,\ldots,t_n)). Its header commits to height, previous block hash, ordered transaction IDs and (R); the block hash is a domain-separated hash of the canonical header.

For future cochain auditing, an event count or signed flow may be represented as (x\in C^1(Q_6;\mathbb R)). With chosen oriented incidence matrices (B_1:C^1\to C^0) (boundary convention) and (B_2:C^2\to C^1), verify (B_1B_2=0) before defining
[
\Delta_1=B_1^\top B_1+B_2B_2^\top.
]
The Hodge decomposition into exact, coexact and harmonic components is a diagnostic of flow structure. It is not a proof that a transaction is valid, that validators agree, or that a ledger is immutable.

The 240 square 2-cells of the filled cubical Q6 complex can support plaquette/holonomy diagnostics. Keep these diagnostics distinct from the ordinary graph ledger and from Cartan torsion: geometric torsion is not homological torsion.

## Threat model and non-goals

Threats in scope: forged event submissions, unauthorized keys, payload alteration, block reordering/truncation, replay, validator equivocation, denial of service, compromised endpoints, and future quantum-capable attackers.

Required controls before any deployment:
1. Bind chain ID, protocol version, network, nonce/sequence, expiry and transaction type into the signed domain-separated message.
2. Use ML-DSA via a maintained, audited library; define key rotation, revocation, backup and compromise recovery.
3. Use ML-KEM only for key establishment; authenticate the peer and bind the transcript to the channel identity.
4. Specify BFT messages, quorum certificates, view changes, finality, synchrony assumptions and validator membership. Do not call a single-process append-only list a distributed consensus protocol.
5. Define canonical payload schemas, maximum sizes, replay policy, rate limits and data-availability rules.
6. Run independent cryptographic review, test vectors, fuzzing, interoperability tests and performance benchmarks.

Not claimed: quantum-native consensus, QKD, quantum advantage, a new lattice-based signature/KEM, resistance based on Q6 geometry, or security from Hodge/Cartan invariants.

## Prototype files

- `scripts/q6_pqc_ledger.py`: canonical encoding, Q6 transition validation, transaction signatures through an injected signer, Merkle root, hash-linked block append and verifier callback.
- `tests/test_q6_pqc_ledger.py`: deterministic test-only signer, edge validation, canonical encoding, Merkle behavior, chain verification and tamper detection.

## Validation plan / open gates

- **G0 — deterministic core:** unit tests for canonical encoding, Q6 adjacency, Merkle commitments and tamper detection.
- **G1 — PQC integration:** ML-DSA-65 adapter, FIPS 204 test vectors, key serialization and cross-implementation verification.
- **G2 — channel security:** ML-KEM-768 adapter, transcript binding and authenticated peer identity.
- **G3 — distributed consensus:** executable BFT state machine with adversarial scheduling and safety/liveness tests.
- **G4 — topology audit:** build Q6 incidence matrices from one canonical orientation; test (B_1B_2=0), Hodge identities and event-to-cochain mapping.
- **G5 — PRISM bridge:** specify projection/lift maps and prove preservation properties before using PRISM-derived state in validation.
- **G6 — performance and external review:** throughput, latency, storage growth, key/signature sizes, fuzzing and independent security audit.

The present code addresses only a small part of G0. G1–G6 remain open.


## BFT quorum-certificate prototype (v0.2)

The follow-on prototype fixes a four-validator configuration with (n=3f+1=4), (f=1), and quorum (q=2f+1=3). Votes are bound to a domain string, chain ID, height, view, phase, block hash and validator identity. A PREPARE quorum certificate must exist before COMMIT votes are accepted; a COMMIT certificate for the same block is the finality witness in this limited model.

The implementation contains a replica-local vote book that rejects duplicate votes and detects conflicting block hashes from one validator in the same height/view/phase. Certificate construction rejects mixed statements, duplicate validator identities, unauthorized validators, malformed signatures and insufficient quorums. Signatures are injected through a verifier callback; tests use an explicitly insecure deterministic test double.

**Scope boundary:** this is a deterministic quorum-certificate/state-machine component, not a complete PBFT deployment. It does not implement leader selection, proposal dissemination, network transport, timeout handling, view-change/new-view proofs, durable anti-equivocation storage, state transfer, validator admission, or crash/recovery. The safety argument relies on the standard (n=3f+1), (q=2f+1) intersection setting and honest replicas persisting their vote locks; the in-memory test object alone does not provide production persistence or liveness.

### Four-validator check

For (V=\{v_0,v_1,v_2,v_3\}), one faulty validator is tolerated ((f=1)); each certificate requires three distinct validators. Two quorums of size three intersect in at least two validators, exceeding (f). This intersection is the combinatorial safety basis, conditional on honest validators not signing conflicting statements in the same height/view/phase and on the protocol's lock/view-change rules, which remain to be implemented.

### New files

- `scripts/q6_bft_consensus.py`: vote domain, validator configuration, quorum certificates, anti-equivocation vote book and PREPARE→COMMIT coordinator.
- `tests/test_q6_bft_consensus.py`: quorum threshold, signature and membership checks, duplicate/equivocation rejection, phase ordering and finalization tests.


## Q6 face response map: 120 / 240 / 1/2 (research v0.1)

We add the exact scalar map

\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240},\qquad x\in[-1,1].
\]

The constants are structurally motivated by the Q6 square-face count (240), its half-count (120), and the balanced baseline 1/2. For a normalized signed face observable, the linear term retains orientation sensitivity while the quadratic term contributes an even correction. On the declared domain,
\[
f'(x)=\frac{1+x}{120}\geq0,\qquad
f([-1,1])=[119/240,123/240].
\]
The implementation uses exact rational arithmetic and applies the map independently to each of the 240 ordered face slots. It deliberately does not average the face profile, so anisotropy is retained.

**Interpretation boundary:** the function is presently a bounded face-audit response map. The input (x) must be supplied by a separately specified and normalized geometric observable (for example, an oriented face-holonomy/curvature scalar); this PR does not claim that derivation is complete. The output is not a probability, consensus voting weight, validator stake, cryptographic hash, entropy source, or security parameter. BFT quorum remains unweighted at (2f+1=3) for the four-validator profile. A future coupling to Cartan/Hodge data must define units, orientation conventions, gauge covariance and refinement behavior before being used in consensus decisions.

Files: `scripts/q6_face_response.py`, `tests/test_q6_face_response.py`.


## Proof-carrying Cartan face audit (research v0.2)

The 240 Q6 face observables are reconstructed from the existing
`psu_q6_fuller_multifractal` discrete Cartan prescription, not supplied as
free input values. For each positively oriented square (p=(v;i,j)), the
implementation computes:

- the ordered SO(3) plaquette holonomy (H_p);
- its signed curvature channel (c_p=n_{ij}\cdot\operatorname{vee}((H_p-H_p^T)/2));
- the developed coframe closure defect (\tau_p=d_{ij}-d_{ji});
- its signed, dimensionless torsion channel
  (t_p=n_{ij}\cdot\tau_p/P_p), where (P_p) is the four-edge perimeter;
- the normalized observable (x_p=(c_p+t_p)/2\in[-1,1]);
- the exact rational response (f(x_p)=1/2+x_p/120+x_p^2/240).

The six Fuller axes determine the oriented normal (n_{ij}). The face slots
remain ordered and separate; no isotropic average is used. A deterministic
SHA-256 commitment binds the canonical 240-record profile. Verification
recomputes the complete profile from the declared model and rejects altered
records, missing faces, wrong schema, or mismatched commitment.

### Security boundary: validity is not majority

This audit is a **proof-carrying validity layer**, not a replacement for
distributed ordering. A block application can require a valid recomputed
geometry certificate before accepting a state transition; a validator majority
cannot make a geometrically invalid certificate pass this predicate. The BFT
quorum only orders/finalizes admissible candidates and retains its explicit
fault and synchrony assumptions.

The geometry commitment alone is not a cryptographic proof of the physical
model, does not prevent censorship or equivocation, and is not a signature.
For an actual stronger security architecture, the next integration must bind
the geometry commitment into the canonical block header and signed validator
statement, use a vetted post-quantum signature implementation (e.g. a
conformant ML-DSA implementation), persist anti-equivocation/lock state, and
provide independent reproducible verification. A 240-face profile computed
by one untrusted process is not enough.

**Epistemic status:** finite, deterministic audit of the declared Q6
multifractal Cartan prescription. The equal channel combination
(x_p=(c_p+t_p)/2) is an explicit model convention, not a theorem that
curvature and torsion have identical physical units or coupling. Continuum
convergence and physical interpretation remain open.

Files: `scripts/q6_geometry_audit.py`, `tests/test_q6_geometry_audit.py`.


### Block binding (validity gate to ledger commitment)

The geometry certificate can now be supplied to `Q6Ledger.append(...,
geometry_certificate=...)`. The ledger independently recomputes the 240-face
certificate before accepting the append, then places its commitment in the
canonical block header. Consequently the block hash changes when the Cartan
profile changes, and the existing BFT vote signature over that block hash
transitively binds the geometry commitment. During chain verification, a
certificate-bearing block is rejected unless a caller supplies an independent
`geometry_verifier` that recomputes and accepts the committed root. Legacy
blocks without a geometry certificate remain supported as explicitly
uncertified records.

This closes the data-binding gap for the prototype. It does not by itself
upgrade BFT fault tolerance, implement view-change, or make the SHA-256
commitment a proof of physical correctness. Production validators must run
the same independently audited geometric verifier before signing PREPARE.


### PREPARE hard gate

`BFTCoordinator.add_prepare_certified(vote, block, verifier,
geometry_verifier)` is the certified path: it requires a certificate-bearing
block, independently checks the geometry commitment, recomputes the canonical
block hash from its header, checks that the PREPARE vote names that exact hash,
and only then admits the vote to the PREPARE collector. A failed geometry
predicate is rejected before quorum counting. The legacy `add_prepare`
entrypoint remains for isolated BFT tests and uncertified experiments; a
production replica must expose only the certified entrypoint for state-changing
blocks. The geometry gate is deterministic and local to each verifier, not a
weighted vote.


The secure BFT configuration now sets
`BFTConfig.require_geometry_certificate=True` by default. In that mode the
ordinary `add_prepare` path refuses PREPARE votes; only
`add_prepare_certified` can admit one after the block-hash and geometry-root
checks. Legacy quorum-only tests/experiments must opt out explicitly with
`require_geometry_certificate=False`. Production deployments must not expose
that opt-out configuration.
