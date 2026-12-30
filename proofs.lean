-- براهين Lean لعلاقات قوانين العمليتين
-- تحقق منها في محرر Lean الرسمي في المتصفح بكلفة صفر

theorem test (a b : Nat) : a + b = b + a := Nat.add_comm a b

-- قانون يستلزم نفسه: أبسط علاقة صحيحة
theorem law_implies_itself {α : Type} (op : α → α → α)
    (h : ∀ x y : α, op x y = op y x) :
    ∀ x y : α, op x y = op y x := h
