# Quaternion–Photon–Ion Model v0.1

**Status:** NUMERIC BASELINE ONLY — not an experimental reconstruction.
**Scope:** rigid-body quaternion kinematics, the associated SU(2) Jones
operator, a trace-preserving Pauli polarization channel, and conversion of
a quoted power loss from dB to transmission probability.

## 1. Motivation

An air-to-ground photon–ion link motivates a clean separation between
platform attitude, polarization transformations, propagation noise, and
the atom–photon interface. These are different physical layers and must
not be collapsed into one quaternion.

This first module implements only the mathematical layers that can be
specified without access to the experiment's time series and calibration
data. It does **not** model the ytterbium-ion interface.

## 2. Quaternion conventions

Quaternions are scalar-first:
[
q=(w,x,y,z)=w+xi+yj+zk,qquad
lVert qVert^2=w^2+x^2+y^2+z^2.
]
For a unit quaternion, the spatial rotation is
[
(0,\mathbf v)\mapsto q(0,\mathbf v)q^{-1}.
]
The implementation uses the Hamilton product and rejects the zero
quaternion when a rotation is requested.

## 3. Jones/SU(2) representation

For a unit quaternion define
[
U(q)=wI-i(x\sigma_x+y\sigma_y+z\sigma_z).
]
Then (U(q)\in SU(2)), and a polarization density matrix transforms as
[
\rho\mapsto U(q)\rho U(q)^\dagger.
]
This is a representation-level model for a lossless polarization
transformation. A global phase is physically unobservable at the
single-photon polarization level.

**Important distinction:** the aircraft attitude quaternion and the
polarization Jones quaternion are separate inputs. Their product is not
formed by default. A physical coupling map between platform attitude and
the polarization frame must be calibrated or derived from the optical
geometry before composing them.

## 4. Stochastic polarization channel

The baseline includes a Pauli channel
[
\mathcal E(\rho)=\sum_{a\in\{I,X,Y,Z\}}p_a\,\sigma_a\rho\sigma_a,
\qquad p_a\geq0,\quad\sum_a p_a=1.
]
This is completely positive and trace preserving. It is a convenient
noise baseline, not a claim that atmospheric turbulence is a Pauli
channel. Real free-space links can require spatial-mode, temporal,
spectral, polarization, and loss degrees of freedom jointly.

For a power loss (L_{\rm dB}), the corresponding transmission is
[
\eta=10^{-L_{\rm dB}/10}.
]
At 55 dB this formula gives (\eta=10^{-5.5}\), if and only if the
reported figure is interpreted as total optical power loss. This scalar
conversion does not specify the conditional polarization channel or
the detector/collection efficiencies separately.

## 5. What is and is not modeled

Implemented:
- unit-quaternion normalization, conjugation, multiplication, and
  three-dimensional rotation;
- the explicit SU(2) Jones matrix;
- density-matrix validation and unitary evolution;
- a generic Pauli CPTP channel;
- dB-to-power-transmission conversion;
- deterministic numerical residuals and unit tests.

Not implemented / not established:
- aircraft attitude or telescope pointing time series;
- atmospheric phase-screen, turbulence, scintillation, and adaptive-optics
  models;
- q-plate spin–orbit conversion or spatial-mode matching;
- experimental photon spectrum, bandwidth, count rates, or detector model;
- the photon–ytterbium-ion interaction, absorption, or state-transfer map;
- entanglement distribution or quantum-repeater operation;
- any physical identification of Q6's 64 vertices with photon or ion states.

## 6. Q6 compatibility gate

The existing Q6 state space (Q_6=(\mathbb Z_2)^6) has 64 vertices.
No map from those vertices to polarization density matrices or optical
configurations is defined in v0.1. In particular, the partition
(64=1+7+7+49) is not inferred from this link model.

A future Q6 comparison must define an encoding map, preserve its units
and invariances, and compare out-of-sample predictive performance against
continuous SU(2)/Stokes and conventional channel baselines. Q6 remains
OPEN for this application.

## 7. Reproducibility

Run:
```bash
python -m audits.quaternion_photon_ion_baseline
pytest -q tests/test_quaternion_photon_ion.py
```

All inputs in the deterministic baseline are illustrative. A passing test
means the algebraic/numerical implementation satisfies its stated
identities; it is not evidence that the experiment has been fitted or
reproduced.
