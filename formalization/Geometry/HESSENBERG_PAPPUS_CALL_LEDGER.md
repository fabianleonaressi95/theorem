# Hessenberg proof transfer — exact Pappus-call ledger

This ledger fixes the exact carrier-point order for all six Pappus applications in the AFP proof. It supplements HESSENBERG_PROOF_TRANSFER.md and is the authoritative indexing table for the transfer.

The repository convention is:
- Pappus carrier 1: A,B,C;
- Pappus carrier 2: A',B',C';
- output points: X = AB' ∩ A'B, Y = AC' ∩ A'C, Z = BC' ∩ B'C.
The AFP source orders the output points as P = X, Q = Z, R = Y.

## H1: three applications

| Call | First carrier triple | Second carrier triple | Pappus outputs in source order (P,Q,R) | Required collinearity |
|---|---|---|---|---|
| H1.1 | C,C',R | Q,B,A | E,M,X | X,E,M |
| H1.2 | A',A,R | Q,B',C' | P,F,X | P,X,F |
| H1.3 | Q,E,F | X,C',A | M,N,P | M,N,P |

Here Q = AB ∩ B'C', E = AC ∩ RQ, X = AC' ∩ RB, and F = A'C' ∩ RQ. The letters P,Q,R in the source are local Pappus-output names in each application; they must not be confused with the global Desargues axis point P, the auxiliary point Q, or the center R. In an implementation, use fresh names per invocation (for example h1_1_out₁, h1_1_out₂, h1_1_out₃).

## H3: three applications

Assume triangle_circumscribes_triangle(A',B',C', A,B,C), and define S = C'P ∩ RA and T = C'P ∩ RB.

| Call | First carrier triple | Second carrier triple | Pappus outputs in source order (P,Q,R) | Required collinearity |
|---|---|---|---|---|
| H3.1 | R,C,C' | P,B,A | B',N,S | N,S,B' |
| H3.2 | R,C,C' | P,A,B | A',M,T | M,T,A' |
| H3.3 | S,A,A' | B,T,B' | P,M,N | P,M,N |

For H3.3 the three opposite-side intersections are exactly:
- P = ST ∩ BA;
- M = AB' ∩ TA';
- N = SB' ∩ BA'.

This last carrier assignment is essential: the carrier triples are S,A,A' and B,T,B'. It is not the unordered six-point list S,T,B',B,A',A.

## Per-call proof obligations

Each row must be expanded to a concrete repository PappusConfiguration.Data:
1. prove the first carrier triple collinear;
2. prove the second carrier triple collinear;
3. prove the six carrier points pairwise distinct;
4. prove the three endpoint pairs defining the cross-joins are distinct;
5. prove each pair of cross-join lines is distinct;
6. identify the three output points as the unique meets of those line pairs.

Only after these six items are available may the repository PappusTheorem be invoked. No output point is identified merely by a diagram.

## Status

This is an exact notation/obligation ledger extracted from the source proof. It does not claim that the six applications have already been discharged in the repository.
