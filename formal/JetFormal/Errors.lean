import Mathlib

/-!
# The error bars: leaving out one block at a time

The events are cut into `n` blocks (40 in the program). Every number is calculated again with block `i` left out, and the spread of these numbers,
times `(n - 1) / n`, is taken as the square of the error. For two numbers the same formula gives their covariance.

For means this is exactly the textbook formula. For the numbers of the project, which are not simple means, it is an approximation; that is
tested, not proved: `verify/calibration.py` compares one program with itself, where every part has to be zero within its error.
-/

open Finset

namespace JetFormal

variable {ι : Type*} [Fintype ι]

/-- Mean over all blocks. -/
noncomputable def mean (x : ι → ℝ) : ℝ := (∑ i, x i) / Fintype.card ι

/-- The same mean with block `i` left out. -/
noncomputable def without (x : ι → ℝ) (i : ι) : ℝ := (∑ j, x j - x i) / (Fintype.card ι - 1)

/-- What the program calculates: `(n - 1) / n` times the sum of products of the deviations. -/
noncomputable def jackknife (x y : ι → ℝ) : ℝ :=
  (Fintype.card ι - 1) / Fintype.card ι * ∑ i, (without x i - mean (without x)) * (without y i - mean (without y))

theorem without_sub (x : ι → ℝ) (hn : 1 < Fintype.card ι) (i : ι) : without x i - mean x = -(x i - mean x) / (Fintype.card ι - 1) := by
  have h1 : (Fintype.card ι : ℝ) - 1 ≠ 0 := by
    have : (1 : ℝ) < Fintype.card ι := by exact_mod_cast hn
    linarith
  have h0 : (Fintype.card ι : ℝ) ≠ 0 := by
    have : (1 : ℝ) < Fintype.card ι := by exact_mod_cast hn
    linarith
  unfold without mean
  field_simp
  ring

/-- Leaving out blocks does not move the mean. -/
theorem mean_without (x : ι → ℝ) (hn : 1 < Fintype.card ι) : mean (without x) = mean x := by
  have h1 : (Fintype.card ι : ℝ) - 1 ≠ 0 := by
    have : (1 : ℝ) < Fintype.card ι := by exact_mod_cast hn
    linarith
  have h0 : (Fintype.card ι : ℝ) ≠ 0 := by
    have : (1 : ℝ) < Fintype.card ι := by exact_mod_cast hn
    linarith
  unfold mean without
  rw [← sum_div, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
  field_simp

/-- **The error formula is right for means:** it equals the sum of products of the deviations divided by `n (n - 1)`, for errors (`y = x`) and
for covariances. -/
theorem jackknife_eq (x y : ι → ℝ) (hn : 1 < Fintype.card ι) :
    jackknife x y = (∑ i, (x i - mean x) * (y i - mean y)) / (Fintype.card ι * (Fintype.card ι - 1)) := by
  have h1 : (Fintype.card ι : ℝ) - 1 ≠ 0 := by
    have : (1 : ℝ) < Fintype.card ι := by exact_mod_cast hn
    linarith
  have h0 : (Fintype.card ι : ℝ) ≠ 0 := by
    have : (1 : ℝ) < Fintype.card ι := by exact_mod_cast hn
    linarith
  unfold jackknife
  simp_rw [mean_without x hn, mean_without y hn, without_sub x hn, without_sub y hn]
  have : ∀ i, -(x i - mean x) / ((Fintype.card ι : ℝ) - 1) * (-(y i - mean y) / ((Fintype.card ι : ℝ) - 1)) =
      (x i - mean x) * (y i - mean y) * (1 / ((Fintype.card ι : ℝ) - 1) ^ 2) := fun i => by field_simp
  simp_rw [this, ← sum_mul]
  field_simp

end JetFormal
