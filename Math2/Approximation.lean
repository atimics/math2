import Corollaries.PiDirichlet

/-!
# Transport an approximation invariant

The old π and Möbius corollaries become composable in terms of one set:
the spectrum of all Liouville exponents of a given real number.
The transport theorem is independent of the claimed π result. The two π
applications take the upstream statement explicitly, rather than hiding it
in an axiom.
-/

namespace Math2

/-- The set of exponents for which `x` is LiouvilleWith. This is a
mathematical set, not a numerical or decidable representation of it. -/
def approximationSpectrum (x : ℝ) : Set ℝ :=
  {p : ℝ | LiouvilleWith p x}

/-- Every invertible rational Möbius transformation of an irrational
real preserves its entire approximation spectrum. -/
theorem approximationSpectrum_mobius {x : ℝ} (hx : Irrational x)
    {a b c d : ℚ} (hdet : a * d - b * c ≠ 0) :
    approximationSpectrum (((a : ℝ) * x + b) / ((c : ℝ) * x + d)) =
      approximationSpectrum x := by
  ext p
  exact Corollaries.liouvilleWith_mobius_iff hx hdet

/-- Conditional on the family-017 premise, the approximation spectrum of
π is the interval of real exponents at most two. -/
theorem pi_spectrum (h : OAIHyp.PiExponentMain) :
    approximationSpectrum Real.pi = Set.Iic 2 := by
  simpa [approximationSpectrum] using
    Corollaries.rat_affine_pi_liouvilleWith_eq_Iic h (1 : ℚ) (0 : ℚ) (by norm_num)

/-- Compose the general transport rule with the conditional π spectrum.
No additional upstream premise is introduced. -/
theorem mobius_pi_spectrum (h : OAIHyp.PiExponentMain)
    {a b c d : ℚ} (hdet : a * d - b * c ≠ 0) :
    approximationSpectrum (((a : ℝ) * Real.pi + b) / ((c : ℝ) * Real.pi + d)) =
      Set.Iic 2 :=
  (approximationSpectrum_mobius irrational_pi hdet).trans (pi_spectrum h)

end Math2
