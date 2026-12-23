# T353 — Exact seventh infinitesimal mode

## Objective

Close the rank ambiguity left by T352 at the symmetric Stachel witness t=1/2.

## Exact tangent

In the sorted 20-body twist ordering used by T340/T352, the vector is recorded as 120 pairs (a,b), representing a+b sqrt(2). It is obtained by differentiating the explicit Stachel pose frames along the parameter t at t=1/2:

- panel origin: the centroid of the three normalized edge points;
- panel frame: (e1,e2,n), with e1 along the first panel edge and n the outward unit normal;
- DAP origin: the common octahedral-edge point;
- DAP frame: the orthonormal frame determined by the two incident panel-normal axes.

The exact vector is stored in the audit, rather than approximated by a finite difference.

## Exact kernel check

The script reconstructs the T352 120x120 Jacobian row formulas over Q(sqrt(2),sqrt(3)) and evaluates every row against the tangent using rational arithmetic in the basis (1,sqrt(2),sqrt(3),sqrt(6)). All 120 residual rows are identically zero.

The tangent is nonzero. Its reduction under sqrt(2)->439 and sqrt(3)->149 in F_1009 has rank 7 when appended to the six global SE(3) gauge generators. Therefore the exact tangent is not a global rigid motion.

## Rank conclusion

T352 supplies an exact nonzero 113x113 minor, hence rank >= 113. T353 supplies seven exact independent kernel vectors (six gauge directions plus this tangent), hence rank <= 113. Therefore:

```
rank(J(t=1/2)) = 113
nullity(J(t=1/2)) = 7
```

This is an **EXACT_CERTIFICATE** at the single symmetric witness.

## Epistemic boundary

This does not prove constant rank on a neighborhood, classify singular strata, or establish global continuation from M_O to M_T. Integrability of arbitrary infinitesimal directions remains a separate question; the exhibited vector is the differentiated M_O branch mode.
