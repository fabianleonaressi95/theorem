import Mathlib

namespace FanoSinger

abbrev Index := Fin 7
abbrev Vec7 := Index → ZMod 2

def differenceSet : Finset Nat := {0, 1, 3}

def Incident (k j : Index) : Prop :=
  (j.val + 7 - k.val) % 7 ∈ differenceSet

instance (k j : Index) : Decidable (Incident k j) := by
  unfold Incident differenceSet
  infer_instance

def incidenceMatrix (k j : Index) : ZMod 2 :=
  if Incident k j then 1 else 0

def rowWeight (k : Index) : Nat :=
  (if Incident k 0 then 1 else 0) +
  (if Incident k 1 then 1 else 0) +
  (if Incident k 2 then 1 else 0) +
  (if Incident k 3 then 1 else 0) +
  (if Incident k 4 then 1 else 0) +
  (if Incident k 5 then 1 else 0) +
  (if Incident k 6 then 1 else 0)

def columnWeight (j : Index) : Nat :=
  (if Incident 0 j then 1 else 0) +
  (if Incident 1 j then 1 else 0) +
  (if Incident 2 j then 1 else 0) +
  (if Incident 3 j then 1 else 0) +
  (if Incident 4 j then 1 else 0) +
  (if Incident 5 j then 1 else 0) +
  (if Incident 6 j then 1 else 0)

theorem every_line_has_three_points :
    ∀ k : Index, rowWeight k = 3 := by
  intro k
  fin_cases k <;> decide

theorem every_point_has_three_lines :
    ∀ j : Index, columnWeight j = 3 := by
  intro j
  fin_cases j <;> decide

def v1 : Vec7 :=
  fun j =>
    if j.val = 0 ∨ j.val = 2 ∨ j.val = 3 ∨ j.val = 4
    then 1 else 0

def v2 : Vec7 :=
  fun j =>
    if j.val = 0 ∨ j.val = 1 ∨ j.val = 2 ∨ j.val = 5
    then 1 else 0

def v3 : Vec7 :=
  fun j =>
    if j.val = 1 ∨ j.val = 2 ∨ j.val = 3 ∨ j.val = 6
    then 1 else 0

def rowSum (v : Vec7) (k : Index) : ZMod 2 :=
  incidenceMatrix k 0 * v 0 +
  incidenceMatrix k 1 * v 1 +
  incidenceMatrix k 2 * v 2 +
  incidenceMatrix k 3 * v 3 +
  incidenceMatrix k 4 * v 4 +
  incidenceMatrix k 5 * v 5 +
  incidenceMatrix k 6 * v 6

theorem v1_in_kernel :
    ∀ k : Index, rowSum v1 k = 0 := by
  intro k
  fin_cases k <;> decide

theorem v2_in_kernel :
    ∀ k : Index, rowSum v2 k = 0 := by
  intro k
  fin_cases k <;> decide

theorem v3_in_kernel :
    ∀ k : Index, rowSum v3 k = 0 := by
  intro k
  fin_cases k <;> decide

theorem v1_nonzero : v1 0 = 1 := by
  decide

theorem v2_nonzero : v2 0 = 1 := by
  decide

theorem v3_nonzero : v3 1 = 1 := by
  decide

def commonLines (a b : Index) : Finset Index :=
  Finset.univ.filter (fun k => Incident k a ∧ Incident k b)

theorem commonLines_card :
    ∀ a b : Index, a ≠ b →
      (commonLines a b).card = 1 := by
  classical
  intro a b hab
  fin_cases a <;> fin_cases b <;>
    norm_num at hab <;> decide

theorem unique_line_through_pair :
    ∀ a b : Index, a ≠ b →
      ∃! k : Index, Incident k a ∧ Incident k b := by
  classical
  intro a b hab
  have hcard : (commonLines a b).card = 1 :=
    commonLines_card a b hab
  obtain ⟨k, hk⟩ := Finset.card_eq_one.mp hcard
  refine ⟨k, ?_, ?_⟩
  · have hmem : k ∈ commonLines a b := by
      rw [hk]
      simp
    exact (Finset.mem_filter.mp hmem).2
  · intro y hy
    have hmem : y ∈ commonLines a b :=
      Finset.mem_filter.mpr ⟨Finset.mem_univ y, hy⟩
    rw [hk] at hmem
    exact Finset.mem_singleton.mp hmem

end FanoSinger
