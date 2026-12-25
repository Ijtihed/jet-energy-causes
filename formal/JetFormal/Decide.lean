import Mathlib

/-!
# What a comparison of two samples can show, and what it cannot

`C` is everything that is written down about the content of a jet. A program is a probability law on `C`. A detector is a kernel: for every
content a law of the measured response. `ma`, `mb` are the mean responses of the two chains for a given content.

The method reweights the jets of program B until they have the content of program A, and calls what is left the *open part*. No straight line
is assumed here: the response may be any function of the content.

1. `open_part_eq`: the open part is exactly the mean, over the jets of A, of how differently the two chains answer to the same content.
2. `fault_or_hidden`: from the tables alone nobody can tell a fault from a property that the tables do not hold.
3. `same_events_decide`: simulating the *same* events with one setting changed can.
-/

open MeasureTheory ProbabilityTheory
open scoped ENNReal NNReal

namespace JetFormal

variable {C : Type*} [MeasurableSpace C]

/-- The law of A, written as the law `P` of B with weights `w`. -/
noncomputable abbrev reweighted (P : Measure C) (w : C → ℝ≥0) : Measure C := P.withDensity fun c => (w c : ℝ≥0∞)

/-- Mean response of A minus the mean response of the reweighted jets of B. -/
noncomputable def openPart (P : Measure C) (w : C → ℝ≥0) (ma mb : C → ℝ) : ℝ :=
  ∫ c, ma c ∂(reweighted P w) - ∫ c, (w c : ℝ) * mb c ∂P

/-- **What the open part is.** The mean over the jets of A of the difference of the two chains at equal content. -/
theorem open_part_eq (P : Measure C) (w : C → ℝ≥0) (hw : Measurable w) (ma mb : C → ℝ)
    (ha : Integrable ma (reweighted P w)) (hb : Integrable mb (reweighted P w)) :
    openPart P w ma mb = ∫ c, (ma c - mb c) ∂(reweighted P w) := by
  rw [integral_sub ha hb, openPart, integral_withDensity_eq_integral_smul hw mb]
  rfl

/-- Same detector, everything written down: nothing stays open, whatever the response looks like as a function of the content. -/
theorem open_part_zero (P : Measure C) (w : C → ℝ≥0) (hw : Measurable w) (ma mb : C → ℝ)
    (ha : Integrable ma (reweighted P w)) (hb : Integrable mb (reweighted P w)) (h : ma =ᵐ[reweighted P w] mb) :
    openPart P w ma mb = 0 := by
  rw [open_part_eq P w hw ma mb ha hb]
  exact integral_eq_zero_of_ae (h.mono fun c hc => by simp [hc])

/-- So an open part that is not zero says: somewhere the two chains answer differently to the same content. -/
theorem open_part_shows_a_difference (P : Measure C) (w : C → ℝ≥0) (hw : Measurable w) (ma mb : C → ℝ)
    (ha : Integrable ma (reweighted P w)) (hb : Integrable mb (reweighted P w)) (h : openPart P w ma mb ≠ 0) :
    ¬ ma =ᵐ[reweighted P w] mb :=
  fun hab => h (open_part_zero P w hw ma mb ha hb hab)

/-- Its size is at most the largest difference of the two chains. -/
theorem open_part_le (P : Measure C) (w : C → ℝ≥0) (hw : Measurable w) (ma mb : C → ℝ) [IsProbabilityMeasure (reweighted P w)]
    (ha : Integrable ma (reweighted P w)) (hb : Integrable mb (reweighted P w)) (ε : ℝ) (h : ∀ᵐ c ∂(reweighted P w), |ma c - mb c| ≤ ε) :
    |openPart P w ma mb| ≤ ε := by
  rw [open_part_eq P w hw ma mb ha hb]
  simpa using norm_integral_le_of_norm_le_const (μ := reweighted P w) (f := fun c => ma c - mb c) (C := ε) (by simpa using h)

/-! ## A fault or a hidden property? -/

/-- One detector that also looks at a hidden mark: it answers like `Ka` if the mark is there and like `Kb` if not. -/
noncomputable def withMark (Ka Kb : Kernel C ℝ) : Kernel (C × Bool) ℝ where
  toFun x := if x.2 = true then Ka x.1 else Kb x.1
  measurable' := Measurable.ite (measurable_snd (measurableSet_singleton true)) (Ka.measurable.comp measurable_fst)
    (Kb.measurable.comp measurable_fst)

theorem withMark_true (Ka Kb : Kernel C ℝ) (c : C) : withMark Ka Kb (c, true) = Ka c := rfl

theorem withMark_false (Ka Kb : Kernel C ℝ) (c : C) : withMark Ka Kb (c, false) = Kb c := rfl

instance (Ka Kb : Kernel C ℝ) [IsMarkovKernel Ka] [IsMarkovKernel Kb] : IsMarkovKernel (withMark Ka Kb) :=
  ⟨fun ⟨c, b⟩ => by cases b; exacts [inferInstanceAs (IsProbabilityMeasure (Kb c)), inferInstanceAs (IsProbabilityMeasure (Ka c))]⟩

/-- All jets of a program get the same mark. What the tables show of them, content and response, is what the marked detector gives. -/
theorem table_of_marked (P : Measure C) [IsProbabilityMeasure P] (K : Kernel (C × Bool) ℝ) [IsMarkovKernel K] (L : Kernel C ℝ) [IsMarkovKernel L]
    (b : Bool) (h : ∀ c, K (c, b) = L c) :
    ((P.map fun c => (c, b)) ⊗ₘ K).map (fun x : (C × Bool) × ℝ => (x.1.1, x.2)) = P ⊗ₘ L := by
  have hf : Measurable fun c : C => (c, b) := measurable_id.prodMk measurable_const
  have hg : Measurable fun x : (C × Bool) × ℝ => (x.1.1, x.2) := (measurable_fst.comp measurable_fst).prodMk measurable_snd
  have : IsProbabilityMeasure (P.map fun c => (c, b)) := ⟨by rw [Measure.map_apply hf MeasurableSet.univ]; simp⟩
  ext s hs
  rw [Measure.map_apply hg hs, Measure.compProd_apply (hg hs), Measure.compProd_apply hs, lintegral_map (Kernel.measurable_kernel_prodMk_left (hg hs)) hf]
  refine lintegral_congr fun c => ?_
  rw [h c]
  rfl

/-- **From the tables alone a fault and a hidden property look the same.** Take any two programs and any two detectors, for example one with a
fault. Then there is a *single* detector and a hidden mark of the jets that give exactly the same tables for both programs. So no calculation with
these tables, by a person, a program or an AI, can show that a fault is a fault. -/
theorem fault_or_hidden (A B : Measure C) [IsProbabilityMeasure A] [IsProbabilityMeasure B] (Ka Kb : Kernel C ℝ) [IsMarkovKernel Ka] [IsMarkovKernel Kb] :
    ∃ (K : Kernel (C × Bool) ℝ) (A' B' : Measure (C × Bool)), IsMarkovKernel K ∧ A'.map Prod.fst = A ∧ B'.map Prod.fst = B ∧
      (A' ⊗ₘ K).map (fun x : (C × Bool) × ℝ => (x.1.1, x.2)) = A ⊗ₘ Ka ∧ (B' ⊗ₘ K).map (fun x : (C × Bool) × ℝ => (x.1.1, x.2)) = B ⊗ₘ Kb := by
  have back : ∀ (P : Measure C) (b : Bool), (P.map fun c => (c, b)).map Prod.fst = P := fun P b =>
    have hf : Measurable fun c : C => (c, b) := measurable_id.prodMk measurable_const
    (Measure.map_map measurable_fst hf).trans Measure.map_id
  exact ⟨withMark Ka Kb, A.map fun c => (c, true), B.map fun c => (c, false), inferInstance, back A true, back B false,
    table_of_marked A _ Ka true (withMark_true Ka Kb), table_of_marked B _ Kb false (withMark_false Ka Kb)⟩

/-! ## What decides: the same events again -/

/-- The same events, with all their properties, written down or hidden, go through the chain twice: with a setting off (`off`) and on (`on`).
If the setting does nothing, the two means are equal. No property of the events can make a difference here. -/
theorem same_events_decide {E : Type*} [MeasurableSpace E] (events : Measure E) (off on : E → ℝ)
    (h : ∫ e, off e ∂events ≠ ∫ e, on e ∂events) : ¬ off =ᵐ[events] on :=
  fun same => h (integral_congr_ae same)

end JetFormal
