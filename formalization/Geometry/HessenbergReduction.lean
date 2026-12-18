import Mathlib
import Formalization.Geometry.PappusSynthetic

/-!
# Hessenberg reduction: Pappus to Desargues

This module isolates the geometric construction still needed for a
synthetic proof of Hessenberg's theorem.

A reduction must turn every perspective Desargues configuration into
a Pappus configuration, and must prove that the resulting Pappus
collinearity yields the required Desargues collinearity.

No such reduction is postulated as an axiom, and no proof of
Hessenberg is claimed here.
-/

universe u v

namespace HessenbergReduction

open ProjectiveIncidence

/--
The missing geometric bridge.

For each Desargues configuration, construct a Pappus configuration.
The preservation field states that collinearity of the three Pappus
intersection points implies collinearity of the three Desargues
intersection points.

This structure is a proof obligation, not an assumed instance.
-/
structure PappusReduction
    (G : ProjectiveIncidence.{u, v})
    (hJoin : G.JoinExists)
    (hMeet : G.MeetExists) where

  toPappus :
    DesarguesConfiguration.Data G hJoin hMeet →
      PappusConfiguration.Data G hJoin

  collinear_of_pappus :
    ∀ cfg : DesarguesConfiguration.Data G hJoin hMeet,
      PappusConfiguration.Collinear (toPappus cfg) hMeet →
        DesarguesConfiguration.Collinear cfg

/--
Conditional Hessenberg step.

Once the geometric reduction is constructed, Pappus collinearity
immediately supplies Desargues collinearity for every configuration.
-/
theorem desargues_of_pappus
    (G : ProjectiveIncidence.{u, v})
    (hJoin : G.JoinExists)
    (hMeet : G.MeetExists)
    (hPappus : G.PappusTheorem)
    (R : PappusReduction G hJoin hMeet) :
    ∀ cfg : DesarguesConfiguration.Data G hJoin hMeet,
      DesarguesConfiguration.Collinear cfg := by
  intro cfg
  apply R.collinear_of_pappus cfg
  exact hPappus hJoin hMeet (R.toPappus cfg)

/--
The remaining theorem-level obligation for Hessenberg in this
formalization: construct PappusReduction from the projective-plane
and Pappus hypotheses. This proposition is deliberately not proved
in this module.
-/
def HessenbergReductionObligation
    (G : ProjectiveIncidence.{u, v}) : Prop :=
  ∀ (hJoin : G.JoinExists) (hMeet : G.MeetExists),
    G.ProjectivePlane →
    G.PappusTheorem →
    Nonempty (PappusReduction G hJoin hMeet)

end HessenbergReduction
