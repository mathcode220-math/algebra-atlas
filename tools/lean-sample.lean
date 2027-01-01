-- Lean certificates for the two-operation atlas.
-- Each theorem: hypothesis law implies goal law, for any algebra.
-- Check with: lean lean-sample.lean   (no output means all proofs pass)

theorem comm_add_implies {α : Type} (add mul : α → α → α)
    (h : ∀ x y : α, add x y = add y x) :
    ∀ x y z : α, add (add x y) z = add z (add y x) := by
  intro x y z
  rw [h x y, h (add y x) z]

theorem comm_mul_implies {α : Type} (add mul : α → α → α)
    (h : ∀ x y : α, mul x y = mul y x) :
    ∀ x y z : α, mul (mul x y) z = mul z (mul y x) := by
  intro x y z
  rw [h x y, h (mul y x) z]
