# Q6 boundary datum and L/R symmetry breaking — v0.1

## Exact obstruction

Let sigma exchange T_L and T_R. It exchanges the two minimum-support branches: sigma(E,A)=(A,E), sigma(A,E)=(E,A). Neither branch is fixed.

An equivariant selector s from exchange-invariant input x would have to satisfy s(sigma x)=sigma s(x). Since sigma x=x, this implies s(x)=sigma s(x). But the output set {L,R} has no fixed point. Therefore no symmetry-respecting rule can select a unique branch from exchange-symmetric Q6 data alone.

This is a finite symmetry obstruction, not a claim that no physical experiment can distinguish the branches.

## Minimal external datum

Introduce an independently specified exchange-odd boundary/interface contrast Delta=g_L-g_R, with sigma(Delta)=-Delta. Define s(Delta)=L for Delta>0, R for Delta<0, and unresolved for Delta=0. Then s(-Delta)=sigma(s(Delta)) whenever Delta is nonzero.

Delta is a proposed type of datum, not an observed quantity. No values, apparatus, interaction Hamiltonian, or empirical asymmetry are asserted. To become physical, g_L and g_R must be defined by an independent measurement protocol, calibrated symmetrically, and measured with uncertainty; the sign of Delta must be distinguishable from zero.

## Epistemic status

- **PROVED:** the L/R exchange has no fixed point on the two candidate branches; no equivariant unique selector exists from exchange-invariant input alone.
- **CONDITIONAL:** an exchange-odd datum with nonzero contrast selects a branch by its sign.
- **OPEN:** which physical observable realizes g_L-g_R, whether it is nonzero in the intended system, and whether it couples to the Q6 logical factor rather than merely correlating with it.
- **Not claimed:** hardware qubit, photon-ion transfer, entanglement, coherent control, or experimental realization.

## Reproducibility

The audit script and unit tests encode the two-element exchange action and conditional selector. They are coded but have not been executed in the repository environment; no computational PASS is claimed.