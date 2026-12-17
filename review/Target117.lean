import Mathlib

/- A reader's statement of the numerical problem. No imports from the project. -/
namespace Reader117

def value (n : ℕ) : ℕ :=
  if n ≤ 2 then 1 else if n ≤ 6 then n else if n ≤ 8 then 10
  else 1 + 2 ^ ((n - 1) / 2)

def cover (G : Type) [Group G] (m : ℕ) : Prop :=
  ∃ C : Finset (Subgroup G),
    ((∀ H ∈ C, ∀ x ∈ H, ∀ y ∈ H, x * y = y * x) ∧
     (∀ g : G, ∃ H ∈ C, g ∈ H)) ∧ C.card ≤ m

def bounds (n : ℕ) : Set ℕ :=
  {m | ∀ (G : Type) [Group G],
    (∀ s : Finset G, s.card = n + 1 →
      ∃ x ∈ s, ∃ y ∈ s, x ≠ y ∧ x * y = y * x) → cover G m}

/-- For all positive n, the proposed number is a universal bound and is least. -/
def Claim : Prop := ∀ n : ℕ, 1 ≤ n → IsLeast (bounds n) (value n)

/- Transfer from the formulation using larger sets and the infimum.
   Over the natural numbers the empty set has infimum zero.
   Positivity rules out that degenerate case. -/
def largerSets (n : ℕ) : Set ℕ :=
  {m | ∀ (G : Type) [Group G],
    (∀ s : Finset G, n < s.card →
      ∃ x ∈ s, ∃ y ∈ s, x ≠ y ∧ x * y = y * x) → cover G m}

theorem sameBounds (n : ℕ) : bounds n = largerSets n := by
  ext m
  constructor
  · intro f G inst h
    apply f G
    intro s hs
    exact h s (by omega)
  · intro f G inst h
    apply f G
    intro s hs
    obtain ⟨t, sub, ht⟩ := Finset.exists_subset_card_eq (show n + 1 ≤ s.card from hs)
    obtain ⟨x, hx, y, hy, ne, eq⟩ := h t ht
    exact ⟨x, sub hx, y, sub hy, ne, eq⟩

theorem certify (h : ∀ n : ℕ, 1 ≤ n → sInf (largerSets n) = value n) : Claim := by
  intro n hn
  have pos : 0 < value n := by
    unfold value
    split_ifs
    · exact Nat.zero_lt_one
    · exact hn
    · decide
    · rw [Nat.add_comm]
      exact Nat.succ_pos _
  have existsBound : (largerSets n).Nonempty := by
    by_contra hempty
    have e := h n hn
    rw [Set.not_nonempty_iff_eq_empty.mp hempty, Nat.sInf_empty] at e
    exact (Nat.ne_of_gt pos) e.symm
  rw [sameBounds, ← h n hn]
  exact ⟨Nat.sInf_mem existsBound, fun _ hx => Nat.sInf_le hx⟩

end Reader117
