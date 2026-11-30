# Q6-LATTICE: geometric carrier, code-based decoding research, and PQC interface

**Status:** research specification v0.1 (design only; no new cryptosystem or security claim).  
**Parent work:** Q6–PRISM ledger prototype and proof-carrying Cartan face audit.  
**Purpose:** define a reproducible bridge from Q6 cochains and multifractal geometry to code-based decoding experiments, while keeping deployed cryptography on reviewed post-quantum primitives.

## 1. Security objective and central distinction

The design investigates whether a Q6/PRISM-derived family of sparse codes can support a hard decoding problem and whether the multifractal geometry can provide useful spectral shaping, audit structure, or key-dependent representations.

The intended adversary may:
- observe all public transactions, block headers, Q6 incidence data, face responses, and public code parameters;
- inject, replay, reorder, corrupt, or withhold messages;
- attempt syndrome decoding, key recovery, distinguishing attacks, and chosen-ciphertext attacks;
- possess quantum computational capabilities consistent with the security model used to evaluate the selected PQC primitive.

The desired properties must be stated separately:
- **Integrity/authentication:** EUF-CMA security of the transaction/block signature scheme.
- **Confidentiality/key establishment:** IND-CCA security of the KEM or authenticated channel construction.
- **Code-based hardness:** work-factor estimates for the precisely parameterized decoding problem, including classical and quantum attack variants.
- **Geometric validity:** deterministic independent verification of the declared Q6/Cartan state.
- **Consensus/finality:** a separate distributed protocol with explicit fault, synchrony, and persistence assumptions.

A geometric invariant, multifractal spectrum, or hidden-looking correlation is not itself a cryptographic security definition. The statement “the structure cannot be broken, only scrambled” is therefore a research hypothesis, not an accepted premise. An attacker may infer structure, exploit leakage, or distinguish distributions without literally destroying the underlying geometry.

## 2. Q6 cellular carrier and exact algebra

Use the filled **2-skeleton** of the six-dimensional cube, with one canonical orientation for every cell:

\[
|V|=64,\qquad |E|=192,\qquad |F_2|=240.
\]

Let the binary boundary matrices be

\[
B_1\in\mathbb F_2^{64\times192},\qquad
B_2\in\mathbb F_2^{192\times240},
\]

with the chain identity

\[
B_1B_2=0.
\]

For a binary edge event vector \(x\in\mathbb F_2^{192}\):
- \(B_1x\) is its vertex-boundary/parity vector;
- \(B_2^\top x\) is its face-coboundary/parity vector.

The real-valued Hodge audit is a distinct calculation. With explicitly declared positive inner products \(W_0,W_1,W_2\), use the corresponding weighted adjoints and Laplacian; do not silently identify real Hodge decomposition with binary syndrome decoding.

### 2.1 Important negative result: the raw Q6 CSS code carries no logical bits

The two boundary maps define a valid CSS check pair on 192 edge qubits:

\[
H_X=B_1,\qquad H_Z=B_2^\top,
\qquad H_XH_Z^\top=B_1B_2=0.
\]

For the repository's filled Q6 2-skeleton, the reported ranks are

\[
\operatorname{rank}B_1=63,\qquad
\operatorname{rank}B_2=129.
\]

Thus the associated CSS dimension is

\[
k=192-63-129=0.
\]

Equivalently, \(\beta_1=0\). This is a useful exact consistency/audit structure, but **not a payload-bearing quantum error-correcting code** and not a public-key cryptosystem. The 111-dimensional \(\ker B_2\) contribution at degree two belongs to \(\beta_2\), not to encoded edge logical bits.

Any future code intended to carry information must specify a different complex, puncturing/relative boundary conditions, a lifted code, or a separate classical code construction, and then recompute its rank, distance, rate, and decoding behavior. Do not silently change the Q6 cell complex while retaining the same name or invariants.

## 3. Transaction-to-cochain encoding

A ledger event is an oriented Q6 edge traversal plus a canonical payload:

\[
t=(u,v,\text{payload}),\qquad d_H(u,v)=1.
\]

The orientation is application data and must not be erased by the undirected graph edge canonicalization. For a batch of events, define an integer count flow \(z\in\mathbb Z^{192}\); its parity projection is

\[
x=z\bmod 2\in\mathbb F_2^{192}.
\]

The signed transaction domain must include at least:

- protocol/schema version and chain ID;
- network/domain identifier;
- source and target 6-bit vertex labels, preserving orientation;
- nonce or monotone sequence number, expiry, and transaction type;
- canonical payload bytes or their cryptographic digest;
- declared geometry model/version and, when present, the 240-face certificate commitment;
- signer key identifier and signature algorithm identifier.

The signature is over a domain-separated canonical encoding of all unsigned fields. The transaction identifier includes the signature and the canonical signed record. Replay prevention is a state-machine rule, not a property of the edge geometry.

### 3.1 Face response

For the existing Cartan audit, retain the ordered per-face profile:

\[
x_p=\frac{c_p+t_p}{2},\qquad
f(x_p)=\frac12+\frac{x_p}{120}+\frac{x_p^2}{240},
\quad p=1,\ldots,240.
\]

This \(f\) is a bounded deterministic response map, not a randomizer, KDF, PRF, signature, encryption algorithm, or entropy source. It must not be used as a vote weight or a security parameter. The face profile is public audit metadata unless a separate protocol explicitly defines otherwise.

## 4. Code-based cryptography research track

### 4.1 The actual decoding problem

For a binary parity-check matrix \(H\in\mathbb F_2^{r\times n}\), syndrome \(s\in\mathbb F_2^r\), and target weight \(w\), define the Syndrome Decoding (SD) search problem:

\[
\text{find }e\in\mathbb F_2^n
\quad\text{such that}\quad
He^\top=s,\qquad \operatorname{wt}(e)=w.
\]

A bounded-distance variant may use \(\operatorname{wt}(e)\leq w\), but the exact convention must be fixed in every experiment. Worst-case NP-hardness of general decoding does **not** by itself establish the average-case security of a particular structured public matrix. Security estimates must address the actual distribution and all known attack families.

At minimum, estimate classical and quantum work factors for applicable information-set decoding (ISD) families, including their memory/time trade-offs and success probabilities. Include parameter-specific analyses rather than citing NP-hardness as a security proof.

### 4.2 Candidate trapdoor form (research only)

A conventional code-based public-key pattern can be represented as follows. A private parity-check matrix \(H_{\rm sec}\) comes with a trapdoor decoder. Let \(S\in GL_r(\mathbb F_2)\) be an invertible row scrambler and \(P\) an \(n\times n\) permutation matrix. Publish

\[
H_{\rm pub}=S H_{\rm sec}P.
\]

A public syndrome instance is

\[
s=H_{\rm pub}e^\top.
\]

The private decoder applies \(S^{-1}\) to the syndrome, decodes in the private code, then undoes the permutation. The public attacker sees \(H_{\rm pub}\) and must solve the corresponding decoding problem.

This is only an abstract interface, not a proposed secure instantiation. The private code family, key generation, parameter set, decoder, decryption-failure probability, CCA transform, key sizes, and security reduction must all be specified and independently reviewed.

### 4.3 Where Q6 and the multifractal geometry may enter

The Q6/PRISM structure may be used to:
1. generate candidate Tanner-graph supports or protograph templates;
2. define graph lifts, covers, puncturing/shortening candidates, or incidence-inspired sparse matrices;
3. define public multiscale observables and reproducible code-instance metadata;
4. compare spectral gaps, cycle distributions, expansion, trapping sets, minimum-distance bounds, and decoding performance across ensembles;
5. provide a geometric audit of the instance-generation procedure.

It must **not** be assumed that a Q6-derived sparse matrix is hard to decode. Sparse, symmetric, quasi-cyclic, or otherwise highly structured matrices can create exploitable algebraic structure and may be easier to attack than random codes.

A candidate Q6 code family must publish a complete generator specification and be tested for:
- rank, rate, minimum-distance lower bounds/estimates, and dual-code structure;
- short cycles, stopping/trapping sets, automorphisms, and quasi-cyclic symmetries;
- information-set decoding work factors and quantum speedups;
- key-recovery, distinguishing, chosen-ciphertext, and decryption-failure attacks;
- sensitivity to parameter changes and structural leakage.

### 4.4 Binary field versus real multifractal scales

The real-valued log scales

\[
\ell_a=\log r_a,\qquad
\ell_\omega=\sum_a c_{\omega a}\ell_a
\]

and positive lengths \(r_\omega=e^{\ell_\omega}\) do not become coefficients in \(\mathbb F_2\) by declaration. A binary code construction must specify an explicit, deterministic map from geometric data to a finite-field support/matrix. If a nonbinary field \(\mathbb F_q\) is used, specify \(q\), field representation, arithmetic, and decoder.

A key-seeded permutation or scrambling of the multiscale profile is not automatically secure: the secret distribution, key entropy, leakage, and attack surface must be analyzed. If a PRF/KDF is used to derive masks or permutations, its security comes from the reviewed PRF/KDF construction and key management, not from the golden ratio or multifractal spectrum.

## 5. Spectral compensation hypothesis and the golden-ratio analogy

The proposed analogy is that a nonuniform hierarchy of scales may spread spectral concentration or reduce resonant peaks, much as a deliberately chosen spectral weighting can reshape a response. This is worth testing as a **signal/graph-spectral hypothesis**.

It is not yet a cryptographic argument. The experiment must:
1. define the exact weighted adjacency/Laplacian or transfer operator;
2. define the baseline and the golden-ratio/multifractal alternatives;
3. measure eigenvalue density, spectral peak ratios, localization, condition numbers, and response under injected periodic disturbances;
4. report whether peaks are reduced, shifted, or merely redistributed;
5. test whether the same structure creates distinguishers, low-weight codewords, automorphisms, or decoding shortcuts.

A reduction in harmonic peaks does not imply increased entropy, computational hardness, or secrecy. The analogy becomes relevant to cryptography only if a separate reduction or attack analysis connects the measured structure to a recognized hard problem.

## 6. Production cryptographic interfaces

The prototype must use audited, interoperable cryptographic implementations. The geometry layer is not permitted to replace them.

| Function | Primary interface | Status |
|---|---|---|
| Transaction/block signatures | ML-DSA (FIPS 204) | Standardized; integrate a vetted implementation and test vectors |
| Optional hash-based signatures | SLH-DSA (FIPS 205) | Standardized alternative |
| Key establishment | ML-KEM (FIPS 203) | Standardized KEM; authenticate and bind the handshake transcript |
| Code-based KEM research | HQC | NIST selected it for standardization in March 2025; treat as not yet a finalized NIST FIPS standard until publication |
| Q6 geometry | Cartan 240-face certificate and Hodge diagnostics | Independent validity/audit metadata; not cryptographic authentication |

BIKE was evaluated in NIST's fourth-round KEM process but was not selected for standardization; NIST selected HQC. Do not describe HQC as an already finalized FIPS standard or BIKE as a selected NIST standard.

References:
- NIST FIPS 203/204/205 and PQC status: https://csrc.nist.gov/projects/post-quantum-cryptography
- NIST HQC selection and rationale (11 March 2025): https://csrc.nist.gov/pubs/ir/8545/final
- NIST HQC announcement: https://www.nist.gov/news-events/news/2025/03/nist-pqc-standardization-process-hqc-announced-4th-round-selection

The transaction signature must bind the chain/network/version/nonce/payload digest/edge orientation and geometry commitment. The KEM transcript must bind both peer identities, protocol context, and negotiated algorithms. A KEM does not authenticate peers by itself.

## 7. Required API boundaries (interfaces, not implementations)

The research implementation should expose independently testable interfaces:

    def encode_event_to_q6_cochain(events, orientation, schema) -> BinaryCochain:
        """Map canonical oriented events to a versioned F_2^192 edge vector."""

    def build_candidate_code(seed, q6_template, lift, parameters) -> CodeInstance:
        """Deterministically generate H, metadata, and reproducible instance ID."""

    def syndrome(H, error_vector) -> BinaryVector:
        """Return H e^T over the declared finite field."""

    def decode_with_trapdoor(private_key, syndrome, weight) -> BinaryVector:
        """Decode only through the private code's declared trapdoor algorithm."""

    def estimate_decoding_work_factor(public_H, parameters, attack_catalog) -> AttackReport:
        """Report classical/quantum ISD estimates, memory and success probability."""

    def sign_transaction(ml_dsa_key, canonical_domain_message) -> bytes:
        """Call a vetted ML-DSA implementation; no home-grown signature code."""

    def verify_transaction(ml_dsa_public_key, canonical_domain_message, signature) -> bool:
        """Verify using the same explicitly versioned FIPS profile."""

The API signatures are specification sketches. No function above should be treated as implemented merely because it appears here.

## 8. Security claims and falsification gates

A Q6-derived code-based cryptosystem may not be called secure unless all of the following are supplied:

- a complete key-generation, encapsulation/encryption, decapsulation/decryption, and failure-handling specification;
- a precise hardness assumption and a security reduction or a carefully stated heuristic model;
- complete public/private parameter distributions and reproducible test vectors;
- best-known classical and quantum attack estimates, including ISD and structural attacks;
- IND-CCA (for a KEM/encryption scheme) or EUF-CMA (for signatures), with an explicit adversary model;
- side-channel, fault, chosen-ciphertext, malleability, and decryption-failure analysis;
- independent cryptanalysis and implementation audit.

The multifractal secrecy hypothesis is falsified if an attacker can recover the hidden permutation/seed, distinguish the encoded distribution with practical advantage, exploit low-weight structures, or decode below the claimed work factor. “Nonlocal correlation” is not a security property unless its public/secret status and leakage model are specified.

## 9. Minimal experiment plan

**E0 — Reconstruct the carrier.** Generate canonical \(B_1,B_2\); verify dimensions, \(B_1B_2=0\), ranks 63 and 129, and \(\beta_1=0\). Verify the CSS pair and \(k=0\).

**E1 — Establish baselines.** Compare random binary parity-check matrices, raw Q6 incidence-derived matrices, and Q6-derived lifted/protograph candidates at matched \((n,r,w)\).

**E2 — Multifractal ensemble.** Generate deterministic ensembles from declared log-scale rules and seeds. Keep the 240-face response as a public audit feature; do not use it as secret entropy.

**E3 — Attack benchmark.** Run or analytically estimate ISD and structural attacks; report work factor, memory, success probability, and scaling across parameters. Include classical and quantum estimates.

**E4 — Spectral study.** Test the golden-ratio/multifractal peak-compensation hypothesis independently of decoding hardness.

**E5 — Standard-PQC integration.** Keep ML-DSA/ML-KEM as the production cryptographic baseline. Add HQC only when an appropriate finalized standard and vetted implementation are available, or clearly label any pre-standard research implementation.

**E6 — Independent review.** No deployment or security claim before independent code-based cryptanalysis and cryptographic implementation review.

## 10. Decision record

1. Q6 topology and Cartan multifractal structure are retained as the geometric carrier and audit layer.
2. The raw Q6 CSS construction has \(k=0\); it is not the payload code.
3. A separate Q6-derived code ensemble may be investigated, but its decoding hardness is unproven and must be measured against ISD and structural attacks.
4. Golden-ratio/multifractal spectral shaping is a testable signal-processing hypothesis, not a source of cryptographic secrecy.
5. Production signatures and key establishment remain on standardized, vetted PQC.
6. No majority, geometry certificate, or hidden-looking correlation is allowed to substitute for cryptographic authentication or a formal security argument.
