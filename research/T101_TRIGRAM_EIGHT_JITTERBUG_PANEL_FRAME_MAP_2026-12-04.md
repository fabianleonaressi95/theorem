# T101 trigram labels to all eight Jitterbug panel frames

**Issue:** #398  
**Status:** exact label/incidence bijection; numerical panel frames inherited from the Gray-path audit; continuous measured-phase-to-mechanical-parameter law remains open.

## 1. Complete the six-state map without inventing a 6-to-8 bijection

The eight Jitterbug triangular panels are indexed by sign triples
\[
\epsilon=(\epsilon_2,\epsilon_1,\epsilon_0)\in\{+1,-1\}^3.
\]
T101 indexes trigrams by t=0,...,7, with bit 0 the bottom line and bit 2 the top line. Define
\[
\boxed{\epsilon(t)=((-1)^{b_2},(-1)^{b_1},(-1)^{b_0})},
\qquad t=4b_2+2b_1+b_0.
\]
Equivalently, bit 0 maps to +1 and bit 1 maps to -1. This is a bijection from all eight trigram labels to all eight panel labels. It preserves adjacency:
\[
d_H(t,t')=1
\iff
\epsilon(t),\epsilon(t')\text{ differ in exactly one sign}.
\]
It also preserves antipodality:
\[
\epsilon(t\mathbin{\mathrm{xor}}7)=-\epsilon(t).
\]

## 2. Restriction to T142 is exactly the existing Vesica C6

The six T142 phase states in cyclic order are
\[
1,\ -\omega^2,\ \omega,\ -1,\ \omega^2,\ -\omega.
\]
Assign them the six nonconstant trigram labels
\[
(1,3,2,6,4,5).
\]
Every consecutive pair, including the closing edge, differs in one bit. The antipodal pairings are
\[
1\leftrightarrow6,\quad3\leftrightarrow4,\quad2\leftrightarrow5,
\]
which are precisely XOR 7. These six labels are all of {1,...,6}; the two omitted labels are 0=000 and 7=111. Under epsilon(t), they become the two omitted antipodal panels (+,+,+) and (-,-,-).

Thus the exact six-state T142-to-C6 map already in PR #699 is the restriction of this eight-trigram-to-eight-panel bijection. The missing two panels are supplied by the two constant trigrams, not by an invented six-to-eight bijection.

## 3. Attach the existing eight SO(3) panel frames

The script imports the canonical panel incidence and frame field from audits/jitterbug_panel_frames.py. For each trigram t it records:
- the sign-triple panel label epsilon(t);
- the three Jitterbug vertex IDs of that panel;
- the initial panel centroid;
- the initial right-handed SO(3) frame;
- the corresponding position in the full numerically continued Gray-path frame field.

The frames themselves remain numerical reconstructions of the standard Jitterbug path, not new exact geometry. The label map is exact; the Gray path parameter is pseudo-arclength, not physical time.

## 4. Important boundary: this is not yet a continuous phase law

T101's measured data are the angles theta_t^+ and theta_t^- on two circles. The map above uses the discrete trigram label t to select a panel. It does **not** derive a function
\[
(\theta_t^+,\theta_t^-)\longmapsto s_{\rm Gray}
\]
or a physical time/actuator input. Such a law needs a calibrated relation between circle registration, panel orientation and the mechanical configuration parameter. Without those data, the measured phases can be attached as labels/observables but cannot determine the Jitterbug motion.

This also does not compose T143's existing Q6 embedding with PR #422's panel quotient: that composition has the previously audited two-label collapse. The present map is a new, explicit trigram-label construction and must be kept distinct from T143 until an intertwiner is proved.

## 5. Reproduction

```bash
python scripts/audit_t101_trigram_to_jitterbug_panel_frames.py --ds 0.02
python -m unittest discover -s tests -p "test_t101_trigram_to_jitterbug_panel_frames.py" -v
```

The dedicated Jitterbug panel-frame workflow runs this audit together with the existing frame and tangent-bundle checks.
