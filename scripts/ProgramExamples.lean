import Math2

/-!
Consumer-side tests. These examples intentionally import the public Math2
entry point (not the comparator-backed or end-to-end libraries).
All speculative premises remain ordinary parameters.
-/

-- Programming with proof-producing functions: calculate a spectrum by
-- transporting it, followed by substituting the source spectrum.
example (h : OAIHyp.PiExponentMain) {a b c d : ℚ} (hd : a * d - b * c ≠ 0) :
    Math2.approximationSpectrum (((a : ℝ) * Real.pi + b) / ((c : ℝ) * Real.pi + d)) =
      Set.Iic 2 :=
  (Math2.approximationSpectrum_mobius irrational_pi hd).trans (Math2.pi_spectrum h)

-- The algebraic operator is usable on a local witness, not only OpenAI's claim.
example {R : Type*} [Ring R] {a b : R} (hab : a * b = 1) (hba : b * a ≠ 1) :
    a * (1 - b * a) = 0 ∧ 1 - b * a ≠ 0 :=
  (Math2.projection_of_split_inverse hab hba).2.2.2

-- The already checked zero-free operator is also exported through Math2.
example (h : OAIHyp.DirichletSevenEighths) {s : ℂ} (hs : (7 / 8 : ℝ) < s.re) :
    riemannZeta s ≠ 0 :=
  Corollaries.zeta_of_sevenEighths h hs

#check Math2.projection_of_kaplansky_extension
