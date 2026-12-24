import Mathlib

/-!
# Gauge covariance of cubical plaquette torsion

This file formalizes the algebraic covariance statement for a square with
four vertex fibres carrying a left action of a structure group.
The statement is independent of the particular cubical complex.
-/

namespace Q6DiscreteTorsion

variable {G V : Type*}
variable [Group G] [AddCommGroup V] [DistribMulAction G V]

/-- Plaquette torsion based at the lower-left vertex.
The elements u and v transport the base fibre to the two adjacent vertices;
their inverses pull the far-edge coframes back to the base fibre. -/
def plaquetteTorsion
    (a b c d : V) (u v : G) : V :=
  a + u⁻¹ • b - c - v⁻¹ • d

/-- Change of local frames at the four vertices. -/
def gaugedPlaquetteTorsion
    (a b c d : V) (u v : G)
    (g₀ g₁ g₂ g₃ : G) : V :=
  plaquetteTorsion
    (g₀ • a) (g₁ • b) (g₀ • c) (g₃ • d)
    (g₁ * u * g₀⁻¹) (g₃ * v * g₀⁻¹)

/-- The discrete Cartan/Burgers plaquette defect is gauge covariant. -/
theorem plaquetteTorsion_gauge_covariant
    (a b c d : V) (u v g₀ g₁ g₃ : G) :
    gaugedPlaquetteTorsion a b c d u v g₀ g₁ g₃
      = g₀ • plaquetteTorsion a b c d u v := by
  have hu : (g₁ * u * g₀⁻¹)⁻¹ = g₀ * u⁻¹ * g₁⁻¹ := by
    group
  have hv : (g₃ * v * g₀⁻¹)⁻¹ = g₀ * v⁻¹ * g₃⁻¹ := by
    group
  simp [gaugedPlaquetteTorsion, plaquetteTorsion, hu, hv,
    mul_smul, smul_add, smul_sub, mul_assoc]

/-- Vanishing of plaquette torsion is independent of the local frame. -/
theorem plaquetteTorsion_gauge_zero_iff
    (a b c d : V) (u v g₀ g₁ g₃ : G) :
    gaugedPlaquetteTorsion a b c d u v g₀ g₁ g₃ = 0
      ↔ plaquetteTorsion a b c d u v = 0 := by
  rw [plaquetteTorsion_gauge_covariant]
  constructor
  · intro h
    have h' := congrArg (fun z : V => g₀⁻¹ • z) h
    simpa [smul_smul] using h'
  · intro h
    simp [h]

end Q6DiscreteTorsion
