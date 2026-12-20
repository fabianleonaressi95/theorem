# Q6 complement transport through the antipodal CSS isometry (v0.1)

Follow-up to #1522. The antipodal relative CSS code `[[192,1,6]]` carries an
exact isometry `V: C[Q6] -> (C^2)^⊗192` as 32 orthogonal syndrome sectors of
dimension 2. This note records how the Q6 complement involution acts on that
image.

## Result

Write a Q6 basis state as `(x0,x1,...,x5)` with syndrome-sector label
`y=(x1,...,x5)` and logical bit `b=x0`, so

`V|x0,x1,...,x5> = E_y |b>_L`.

The Q6 complement `x -> (1-x0,...,1-x5)` induces on labels

`(y,b) -> (y+(1,...,1), b+1)` in `F_2^5 x F_2`.

On the CSS image this is exactly multiplication by

`R = E_{(1,...,1)} X_L`,

where `E_{(1,...,1)}` is the product of the five syndrome representatives.
It is a fixed-point-free involution on the 64-dimensional image: 32
transpositions, eigenvalue multiplicities `+1: 32`, `-1: 32`. Its `+/-1`
eigenspaces are the images under `V` of the T256 complement-parity sectors.

## Why it matters for Möbius / Anti-Twin

The finite avatar of sheet exchange is now explicit: the logical-sheet flip
is the `X_L` factor, while the syndrome translation by the all-ones syndrome
vector records transport between the 32 sectors. This gives a concrete
operator whose commutation with future Q6 channel operators can be tested
once Kristall supplies the missing four-channel data.

## Scope

- Exact finite GF(2)/Pauli certificate on the 64-dimensional image.
- Does **not** prove continuum Möbius transport, Kerr/Anti-Twin dynamics,
  fault-tolerant readout, or a canonical `(v,chi)` choice.
- Measuring the full stabilizer syndrome still destroys coherence between
  different syndrome sectors; coherent use of `R` requires preserving
  superpositions across sectors.
