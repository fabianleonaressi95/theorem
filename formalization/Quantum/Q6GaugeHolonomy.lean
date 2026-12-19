import Mathlib

namespace Q6Gauge

abbrev Vertex := Fin 6 → Bool
abbrev Coordinate := Fin 6

/-- Flip one binary coordinate of a Q6 vertex. -/
def flipVertex (v : Vertex) (i : Coordinate) : Vertex :=
  fun k => if k = i then !v k else v k

theorem flipVertex_involutive (v : Vertex) (i : Coordinate) :
    flipVertex (flipVertex v i) i = v := by
  funext k
  by_cases h : k = i
  · subst k
    simp [flipVertex]
  · simp [flipVertex, h]

theorem flipVertex_comm (v : Vertex) (i j : Coordinate) :
    flipVertex (flipVertex v i) j =
      flipVertex (flipVertex v j) i := by
  funext k
  by_cases hki : k = i
  · subst k
    by_cases hij : i = j
    · subst j
      simp [flipVertex]
    · have hji : j ≠ i := Ne.symm hij
      simp [flipVertex, hij, hji]
  · by_cases hkj : k = j
    · subst k
      by_cases hij : i = j
      · subst j
        simp [flipVertex]
      · have hji : j ≠ i := Ne.symm hij
        simp [flipVertex, hij, hji]
    · simp [flipVertex, hki, hkj]

abbrev Connection (G : Type*) := Vertex → Coordinate → G
abbrev GaugeField (G : Type*) := Vertex → G

def gaugeTransform {G : Type*} [Group G]
    (g : GaugeField G) (U : Connection G) : Connection G :=
  fun v i => g v * U v i * (g (flipVertex v i))⁻¹

def plaquetteHolonomy {G : Type*} [Group G]
    (U : Connection G) (v : Vertex)
    (i j : Coordinate) : G :=
  U v i *
    U (flipVertex v i) j *
    (U (flipVertex v j) i)⁻¹ *
    (U v j)⁻¹

theorem plaquette_gauge_covariance
    (G : Type*) [Group G]
    (g : GaugeField G)
    (U : Connection G)
    (v : Vertex)
    (i j : Coordinate) :
    plaquetteHolonomy (gaugeTransform g U) v i j =
      g v * plaquetteHolonomy U v i j * (g v)⁻¹ := by
  unfold plaquetteHolonomy gaugeTransform
  rw [flipVertex_comm]
  group

def IsFlat {G : Type*} [Group G]
    (U : Connection G) : Prop :=
  ∀ (v : Vertex) (i j : Coordinate),
    i ≠ j → plaquetteHolonomy U v i j = 1

theorem flat_gauge_invariant
    (G : Type*) [Group G]
    (g : GaugeField G)
    (U : Connection G)
    (hflat : IsFlat U) :
    IsFlat (gaugeTransform g U) := by
  intro v i j hij
  rw [plaquette_gauge_covariance]
  rw [hflat v i j hij]
  simp

def IsConjugationInvariant
    (G : Type*)
    [Group G]
    (α : Type*)
    (F : G → α) : Prop :=
  ∀ a x : G, F (a * x * a⁻¹) = F x

theorem gauge_observable_invariant
    (G : Type*)
    [Group G]
    (α : Type*)
    (F : G → α)
    (hF : IsConjugationInvariant G α F)
    (g : GaugeField G)
    (U : Connection G)
    (v : Vertex)
    (i j : Coordinate) :
    F (plaquetteHolonomy (gaugeTransform g U) v i j) =
      F (plaquetteHolonomy U v i j) := by
  rw [plaquette_gauge_covariance]
  exact hF (g v) (plaquetteHolonomy U v i j)

-- ============================================================
-- I CHING: HEXAGRAMS AND TRIGRAMS
-- ============================================================

namespace IChing

abbrev Line := Bool
abbrev Trigram := Fin 3 → Line
abbrev Hexagram := Fin 6 → Line

/-- Exact identification between Q6 and six-line hexagrams. -/
def q6ToHexagram : Vertex ≃ Hexagram :=
  Equiv.refl _

def hexagramToQ6 : Hexagram ≃ Vertex :=
  Equiv.refl _

theorem q6_hexagram_roundtrip (v : Vertex) :
    hexagramToQ6 (q6ToHexagram v) = v := by
  rfl

theorem hexagram_q6_roundtrip (h : Hexagram) :
    q6ToHexagram (hexagramToQ6 h) = h := by
  rfl

/-- Lower three lines, read from bottom to top. -/
def lowerTrigram (h : Hexagram) : Trigram :=
  fun i => h (Fin.castAdd 3 i)

/-- Upper three lines, read from bottom to top. -/
def upperTrigram (h : Hexagram) : Trigram :=
  fun i => h (Fin.natAdd 3 i)

/-- Decomposition into lower and upper trigram. -/
def trigramDecomposition (h : Hexagram) :
    Trigram × Trigram :=
  (lowerTrigram h, upperTrigram h)

/-- Concatenation of two trigrams. -/
def joinTrigrams (lo hi : Trigram) : Hexagram :=
  Fin.append lo hi

/-- Reconstruct the six lines from the two trigrams. -/
theorem join_decomposition (h : Hexagram) :
    joinTrigrams (lowerTrigram h) (upperTrigram h) = h := by
  funext i
  fin_cases i <;> rfl

/-- Recover both trigrams after concatenation. -/
theorem decomposition_join (lo hi : Trigram) :
    trigramDecomposition (joinTrigrams lo hi) = (lo, hi) := by
  apply Prod.ext
  · funext i
    fin_cases i <;> rfl
  · funext i
    fin_cases i <;> rfl

/-- Exchange yin and yang on all six lines. -/
def complement (h : Hexagram) : Hexagram :=
  fun i => !h i

theorem complement_involutive (h : Hexagram) :
    complement (complement h) = h := by
  funext i
  simp [complement]

/-- Change one line of a hexagram. -/
def changeLine (h : Hexagram) (i : Fin 6) : Hexagram :=
  flipVertex h i

theorem changeLine_involutive (h : Hexagram) (i : Fin 6) :
    changeLine (changeLine h i) i = h := by
  exact flipVertex_involutive h i

theorem changeLine_commute (h : Hexagram) (i j : Fin 6) :
    changeLine (changeLine h i) j =
      changeLine (changeLine h j) i := by
  exact flipVertex_comm h i j

/-- Exactly 64 six-line hexagrams. -/
theorem hexagram_count :
    Fintype.card Hexagram = 64 := by
  simp [Hexagram]

/-- Exactly 8 possible trigrams. -/
theorem trigram_count :
    Fintype.card Trigram = 8 := by
  simp [Trigram]

/-- Exactly 64 ordered pairs of trigrams. -/
theorem trigram_pair_count :
    Fintype.card (Trigram × Trigram) = 64 := by
  simp [Trigram]


-- ============================================================
-- THE EIGHT TRADITIONAL NAMED TRIGRAMS
-- ============================================================

inductive TrigramName
  | Qian
  | Dui
  | Li
  | Zhen
  | Xun
  | Kan
  | Gen
  | Kun
  deriving DecidableEq, Fintype, Repr

open TrigramName

/--
Traditional trigram encoding.
Coordinates are bottom-to-top:
0 = bottom, 1 = middle, 2 = top.
Yang = true, Yin = false.
-/
def trigramBits : TrigramName → Trigram
  | Qian => fun _ => true
  | Dui  => fun i => i.val != 2
  | Li   => fun i => i.val != 1
  | Zhen => fun i => i.val == 0
  | Xun  => fun i => i.val != 0
  | Kan  => fun i => i.val == 1
  | Gen  => fun i => i.val == 2
  | Kun  => fun _ => false

/-- Exhaustive decoder for the three bottom-to-top lines. -/
def trigramNameOfBits : Bool → Bool → Bool → TrigramName
  | true, true, true => Qian
  | true, true, false => Dui
  | true, false, true => Li
  | true, false, false => Zhen
  | false, true, true => Xun
  | false, true, false => Kan
  | false, false, true => Gen
  | false, false, false => Kun

def decodeTrigram (t : Trigram) : TrigramName :=
  trigramNameOfBits (t 0) (t 1) (t 2)

theorem decode_trigramBits (a : TrigramName) :
    decodeTrigram (trigramBits a) = a := by
  cases a <;> rfl

theorem trigramBits_injective :
    Function.Injective trigramBits := by
  intro a b hab
  have hdecode := congrArg decodeTrigram hab
  rw [decode_trigramBits, decode_trigramBits] at hdecode
  exact hdecode

-- ============================================================
-- KING WEN TABLE
-- ============================================================

/-- Lower trigram first, upper trigram second. -/
abbrev KingWenEntry := TrigramName × TrigramName

/--
King Wen masks in bottom-to-top bit order.
Bit 0 is the bottom line; bit 5 is the top line.
The list index is the King Wen ordinal minus one.
-/
def kingWenMasks : List Nat :=
  [63, 0, 17, 34, 23, 58, 2, 16,
   55, 59, 7, 56, 61, 47, 4, 8,
   25, 38, 3, 48, 41, 37, 32, 1,
   57, 39, 33, 30, 18, 45, 28, 14,
   60, 15, 40, 5, 53, 43, 20, 10,
   35, 49, 31, 62, 24, 6, 26, 22,
   29, 46, 9, 36, 52, 11, 13, 44,
   54, 27, 50, 19, 51, 12, 21, 42]

theorem kingWenMasks_length :
    kingWenMasks.length = 64 := by
  rfl

/-- Decode a six-bit mask into lower and upper named trigrams. -/
def decodeKingWenMask (m : Nat) : KingWenEntry :=
  (trigramNameOfBits (Nat.testBit m 0) (Nat.testBit m 1) (Nat.testBit m 2),
   trigramNameOfBits (Nat.testBit m 3) (Nat.testBit m 4) (Nat.testBit m 5))

/-- Zero-based King Wen ordinal to its pair of trigrams. -/
def kingWenTable (n : Fin 64) : KingWenEntry :=
  decodeKingWenMask (kingWenMasks.getD n.val 0)

/-- Decode a pair of named trigrams into its six lines. -/
def decodeKingWenEntry (e : KingWenEntry) : Hexagram :=
  joinTrigrams (trigramBits e.1) (trigramBits e.2)

/-- King Wen ordinal to six-line binary hexagram. -/
def kingWenDecode (n : Fin 64) : Hexagram :=
  decodeKingWenEntry (kingWenTable n)

/-- King Wen ordinal to Q6 vertex. -/
def kingWenToQ6 (n : Fin 64) : Vertex :=
  kingWenDecode n

/-- Q6 integer code, with bottom line as least significant bit. -/
def q6BinaryCode (v : Vertex) : Nat :=
  (if v 0 then 1 else 0) +
  (if v 1 then 2 else 0) +
  (if v 2 then 4 else 0) +
  (if v 3 then 8 else 0) +
  (if v 4 then 16 else 0) +
  (if v 5 then 32 else 0)

/-- King Wen ordinal mapped to its Q6 binary integer. -/
def kingWenToBinaryCode (n : Fin 64) : Nat :=
  q6BinaryCode (kingWenToQ6 n)

/-- The first King Wen entry is Heaven over Heaven. -/
theorem kingWen_1 :
    kingWenTable 0 = (Qian, Qian) := by
  rfl

/-- The second King Wen entry is Earth over Earth. -/
theorem kingWen_2 :
    kingWenTable 1 = (Kun, Kun) := by
  rfl

/-- The third King Wen entry is Thunder below Water. -/
theorem kingWen_3 :
    kingWenTable 2 = (Zhen, Kan) := by
  rfl

theorem kingWen_domain_cardinality :
    Fintype.card (Fin 64) = 64 := by
  rfl

end IChing

end Q6Gauge
