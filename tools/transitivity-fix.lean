-- إصلاح حجة التعدي: النقل عبر التناظر يحفظ العلاقة خطوة خطوة
theorem transfer_trans {α : Type} {R : α → α → Prop} {f : α → α}
    (hR : ∀ a b, R a b → R (f a) (f b)) {a b c : α}
    (hab : R a b) (hbc : R b c) : R (f a) (f b) ∧ R (f b) (f c) :=
  ⟨hR a b hab, hR b c hbc⟩
