# Q6 four-channel operator — T246 research note

This note fixes a reproducible 64-state convention and keeps the four proposed channels separate. It supersedes informal constructions that paired a Fano point and a Fano line by an arbitrary lookup or treated the ordinary Q6 cube graph as the Kristall graph.

## Corrected structural choices

1. **Fibonacci:** the weighted six-bit potential uses weights (1,1,2,3,5,8). The T245 no-adjacent-00 composition code is a second, distinct Fibonacci layer (21 admissible words, reversal involution). Neither is silently identified with the other.
2. **Fano:** on the 49 mixed states (u,v) with nonzero three-bit vectors, the seven diagonal pairs have no line assignment; each of the 42 off-diagonal ordered pairs determines the unique line {u,v,u xor v}. The seven line fibres each contain six ordered pairs.
3. **Kristall:** the required 64x64 graph is not present in the recovered Krist-All package. The missing equivalence relation, canonical representative generator, and K matrix are explicitly recorded in reports/KRISTALL_RECOVERY_STATUS.md. The Q6 cube graph is only a software control.
4. **Complement:** the bitwise antipodal involution s -> 63-s is separate from the T245 word-reversal involution.

## Operator

With a future provenance-identified Kristall adjacency A_K, set L_K=diag(A_K 1)-A_K and
\[
P=\alpha D_F+\beta L_F+\gamma L_K+\delta C.
\]
The finite audit certifies the first, second and fourth channels and the software interface for the third. The complete coupled spectrum remains open until the actual Kristall input is supplied.

## Reproduction

Run the T246 audit script and unittest module in the repository.

No claim is made that the Tetraktys generates Fano. The exhaustive Tetraktys–Fano test in research/vesica_spacetime_audit/08_tetraktys_fano.md found zero Fano configurations in the triangular lattice.
