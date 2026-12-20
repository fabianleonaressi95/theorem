# T250 research note — the Möbius sign defect and flat extension

## Result

The T117 sign holonomy on \(Z_{12}\) cannot be the restriction of a flat rank-one sign local system on the full T247 ambient complex \(X=\Delta(B_6^\circ)\cong S^4\). Here the sign local system has fiber \(\mathbb Z\) or \(\mathbb R\), with structure group \(C_2=\{+1,-1\}\) acting by multiplication by the sign.

There are two equivalent proofs:

1. \(\pi_1(S^4)=0\), so every monodromy representation \(\pi_1(S^4)\to C_2\) is trivial; equivalently \(H^1(S^4;\mathbb F_2)=0\).
2. The parity cocycle \(a\in Z^1(X;\mathbb F_2)\) of a flat sign assignment would satisfy
   \[
   \langle a,Z_{12}\rangle
   =\langle\delta a,C_{24}\rangle=0,
   \]
   contradicting the T117 value 1.

The \(\mathbb F_2\)-cocycle records the sign-reversal character; it is not itself a sign local system, because \(-1=+1\) on an \(\mathbb F_2\)-fiber. Consequently, any extension of the cycle signs over the fixed filling must leave the flat-local-system category. T248 gives one explicit non-flat edge-sign cochain extension with \(F=\delta\omega\) and odd pairing. Its support size 14 is not asserted to be minimal.

## Careful comparison with Sagnotti

The Möbius band has a nontrivial orientation character and an orientable double cover (a cylinder) whose deck involution exchanges the two orientation sheets. This is a geometric model of sign reversal under transport.

Sagnotti's string-theory Möbius amplitude is different data: it is a one-loop world-sheet contribution in unoriented open-string models. Its consistency is considered together with the Klein-bottle and annulus amplitudes, and in anomaly/tadpole cancellation conditions. The crosscap is not the same thing as our simplicial filling chain.

The safe dictionary is:
- T117 sign holonomy ↔ orientation-reversal/twist character;
- T248 curvature ↔ obstruction to a flat extension on the chosen filling;
- Sagnotti Möbius amplitude ↔ world-sheet projection/consistency contribution.

No equality between the discrete pairing and a string-theory anomaly or tadpole condition has been established.

## Next exact construction

If we want a genuine double-cover model, define the base first:
- the cycle \(Z_{12}\), where the two-sheeted sign cover is immediate;
- or an explicitly specified defect complement \(X\setminus D\), where \(D\) and its topology must be supplied.

A connected nontrivial two-sheeted cover of the full \(S^4\) is impossible. Do not claim that the cycle cover extends over all of \(X\).

## Reproducibility / status

This is a short topological proof, not a numerical experiment. No new code or CI claim is attached. T250 is **EXACT_CERTIFICATE** for the flat-extension obstruction and **OPEN** for any physical crosscap realization.
