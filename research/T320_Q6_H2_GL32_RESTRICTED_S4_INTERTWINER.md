# T320 — explicit intertwiner: concrete cubical Q6 H2 and the T316/T318 GL(3,2) model

**Status:** `EXACT_CERTIFICATE` — the exact audit passed on commit `8360e4ea67756d56a9393be10f62fc080777d40b` (GitHub Actions run 51363563225). The current branch is restoring that tested implementation for a clean final-head CI run.

## Objective

T316/T318 gives the abstract rational (GL(3,2))-module
\[
M=4(3+\bar3)_{\mathbb Q}\oplus6_A\oplus7\cdot7\oplus4\cdot8,
\qquad \dim M=111.
\]
T319 gives the concrete cubical (S_4)-module on
\[
H_2(Q_6^{(2)};\mathbb Q)=\ker(\partial_2),\qquad \dim=111.
\]

The purpose of T320 is to construct an explicit rational invertible matrix (T) satisfying
\[
\boxed{H(g)T=T D(g)\quad\text{for every }g\in S_4,}
\]
where (H(g)) is the action on the concrete cubical kernel basis and (D(g)) is the restriction to the embedded (S_4\le GL(3,2)) of the explicit T316/T318 direct-sum model.

## Construction

1. Rebuild the exact cubical boundary and the 111-dimensional kernel from T319.
2. Reconstruct the four rational GL(3,2) models from the T316/T318 scripts: the two inequivalent 6D modules, the 7D augmentation module, and the 8D central-isotypic module.
3. Form (M=4\cdot6_B\oplus6_A\oplus7\cdot7\oplus4\cdot8), then restrict its matrices to the same 24-element (S_4) point stabilizer used by the cubical axis action.
4. Extract matching (S_4)-isotypic bases of dimensions (1,7,10,36,57).
5. On each block, apply the exact Reynolds operator
\[
\Phi(X)=\frac1{24}\sum_{g\in S_4}H(g)X D(g^{-1}).
\]
A deterministic seed is accepted only when the resulting rational matrix has full rank.
6. Assemble the five block intertwiners into (T), prove its rank is 111 by exact rational elimination, and check (H(g)T=TD(g)) for all 24 elements.

The workflow also writes the complete (111\times111) rational matrix as a JSON artifact, including every entry as an exact fraction, and records its SHA-256 digest.

## Scope and interpretation

This establishes an explicit isomorphism of the two representations **after restriction to (S_4)**. It is a concrete bridge between the cubical homology basis and the T316/T318 abstract module model at the common subgroup.

It does **not** extend the cubical action to (GL(3,2)). The independent automorphism obstruction remains in force: (GL(3,2)) is not a symmetry subgroup of the cubical complex. It also does not solve the continuous 20-body/24-hinge HEUREKA kinematics.

## Reproduction

```bash
python3 scripts/audits/t320_q6_h2_gl32_restricted_s4_intertwiner.py
```


## First successful exact run

The first successful CI run reports:

- `intertwiner_shape = [111,111]`, exact rank (111);
- all 24 equations (H(g)T=TD(g)) pass;
- isotypic block dimensions ([1,7,10,36,57]);
- deterministic Reynolds seeds ([1,1,1,1,1]);
- matrix SHA-256: `16ee414742d6a130764ebf7cdd5d37e3703fda3259cf6d53c29ba1634b74cce4`.

The complete exact-fraction matrix is attached to [successful workflow run 51363563225](https://github.com/fabianleonaressi95/theorem/actions/runs/51363563225) as artifact `t320-q6-h2-gl32-restricted-s4-intertwiner`.
