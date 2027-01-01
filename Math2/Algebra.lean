import Corollaries.GroupRings

/-!
# Turn a one-sided inverse into a projection

The local algebraic operation uses no upstream claim. The conditional
application lifts a single source counterexample through the existing
base-change theorem, then composes with this operation for every target
field admitted by the original theorem.
-/

namespace Math2

/-- A strict one-sided inverse `a * b = 1`, `b * a ≠ 1` produces the
nontrivial idempotent `b * a` and a nonzero annihilated element `1 - b * a`.
The proof works in any ring and requires the actual witness. -/
theorem projection_of_split_inverse {R : Type*} [Ring R] {a b : R}
    (hab : a * b = 1) (hba : b * a ≠ 1) :
    IsIdempotentElem (b * a) ∧ b * a ≠ 0 ∧ b * a ≠ 1 ∧
      a * (1 - b * a) = 0 ∧ 1 - b * a ≠ 0 := by
  have hc : 1 - b * a ≠ 0 := by
    intro hz
    exact hba (sub_eq_zero.mp hz).symm
  have hac : a * (1 - b * a) = 0 := by
    rw [mul_sub, mul_one, ← mul_assoc, hab, one_mul, sub_self]
  obtain ⟨hi, h0, h1, _⟩ :=
    Corollaries.idempotent_of_directFiniteness_witness hab hac hc
  exact ⟨hi, h0, h1, hac, hc⟩

/-- Conditional composition: transport family 197's strict one-sided inverse
along a field embedding, then obtain a nontrivial projection in the target
group ring. This does not produce an effective choice of the original group,
field, or ring elements; and the target field must admit the specified map. -/
theorem projection_of_kaplansky_extension (h : OAIHyp.KaplanskyMainClaim) :
    ∃ (K : Type) (_ : Field K) (_ : Fintype K) (_ : CharP K 2),
      ∃ (G : Type) (_ : Group G) (_ : Group.FG G),
        ∀ (L : Type) [Field L] (_ : K →+* L),
          ∃ p : MonoidAlgebra L G,
            IsIdempotentElem p ∧ p ≠ 0 ∧ p ≠ 1 := by
  obtain ⟨K, iK, fK, cK, G, iG, gG, htr⟩ :=
    Corollaries.directFiniteness_transfer h
  refine ⟨K, iK, fK, cK, G, iG, gG, fun L _ φ => ?_⟩
  obtain ⟨a, b, hab, hba⟩ := htr L φ
  obtain ⟨hi, h0, h1, _, _⟩ := projection_of_split_inverse hab hba
  exact ⟨b * a, hi, h0, h1⟩

end Math2
