import Mathlib

/-!
# What the split of a response difference can and cannot identify

`S` is a finite set of particle species. `x s` is the share of the jet momentum carried by species `s`; the shares add up to one.
The response is linear in the shares, with slope `β s` and level `α`. Two simulations have mean shares `a` and `b`.
The part of species `s` in the difference is `β s * (a s - b s)` (`part`); this is what `jetscope` prints for kaons, nucleons and so on.

Because the shares add up to one, only slope *differences* have a meaning. The theorems say what follows for the table of causes.
-/

open Finset

namespace JetFormal

variable {S : Type*} [Fintype S]

/-- Momentum shares: not negative, sum one. -/
def IsMix (x : S → ℝ) : Prop := (∀ s, 0 ≤ x s) ∧ ∑ s, x s = 1

/-- Linear response of a jet with shares `x`. -/
def response (α : ℝ) (β x : S → ℝ) : ℝ := α + ∑ s, β s * x s

/-- Part of species `s` in the response difference of two samples with mean shares `a` and `b`. -/
def part (β a b : S → ℝ) (s : S) : ℝ := β s * (a s - b s)

/-- The parts add up to the difference of the responses. -/
theorem response_sub (α : ℝ) (β a b : S → ℝ) :
    response α β a - response α β b = ∑ s, part β a b s := by
  simp only [response, part, mul_sub, sum_sub_distrib]; ring

/-- Moving every slope by the same constant and the level by the opposite one changes no prediction. -/
theorem response_shift (α c : ℝ) (β x : S → ℝ) (hx : IsMix x) :
    response (α - c) (fun s => β s + c) x = response α β x := by
  simp only [response, add_mul, sum_add_distrib, ← mul_sum, hx.2]; ring

/-- **The whole freedom.** Two linear models agree on every mix exactly if they differ by such a shift. -/
theorem same_predictions_iff [DecidableEq S] (α α' : ℝ) (β β' : S → ℝ) :
    (∀ x, IsMix x → response α β x = response α' β' x) ↔
      ∃ c, (∀ s, β' s = β s + c) ∧ (Nonempty S → α' = α - c) := by
  constructor
  · intro h
    refine ⟨α - α', fun s => ?_, fun _ => by ring⟩
    have hs : IsMix (Pi.single s (1 : ℝ) : S → ℝ) := by
      refine ⟨fun t => ?_, by simp⟩
      by_cases ht : t = s
      · subst ht; simp
      · simp [Pi.single_eq_of_ne ht]
    have := h _ hs
    simp only [response, Pi.single_apply, mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ, ite_true] at this
    linarith
  · rintro ⟨c, hβ, hα⟩ x hx
    have hne : Nonempty S := by
      by_contra hS
      rw [not_nonempty_iff] at hS
      have := hx.2
      simp at this
    have hβ' : β' = fun s => β s + c := funext hβ
    rw [hα hne, hβ', response_shift α c β x hx]

/-- **The total of the content parts does not depend on the shift.** -/
theorem total_invariant (c : ℝ) (β a b : S → ℝ) (ha : IsMix a) (hb : IsMix b) :
    ∑ s, part (fun s => β s + c) a b s = ∑ s, part β a b s := by
  simp only [part, add_mul, sum_add_distrib, ← mul_sum, sum_sub_distrib, ha.2, hb.2]; ring

/-- **A single part is not identified.** If the share of species `s` differs between the samples, then for every number `v`
there is a model with the same predictions for all jets in which the part of `s` equals `v`. -/
theorem part_arbitrary (α : ℝ) (β a b : S → ℝ) (s : S) (h : a s ≠ b s) (v : ℝ) :
    ∃ α' β', (∀ x, IsMix x → response α' β' x = response α β x) ∧ part β' a b s = v := by
  have h' : a s - b s ≠ 0 := sub_ne_zero.mpr h
  refine ⟨α - (v / (a s - b s) - β s), fun t => β t + (v / (a s - b s) - β s), fun x hx => response_shift α _ β x hx, ?_⟩
  simp only [part]; field_simp; ring

omit [Fintype S] in
/-- **Which groups of species have a part with a meaning of its own:** exactly those whose summed share is the same in both samples. -/
theorem group_identified_iff (β a b : S → ℝ) (G : Finset S) :
    (∀ c, ∑ s ∈ G, part (fun s => β s + c) a b s = ∑ s ∈ G, part β a b s) ↔ ∑ s ∈ G, a s = ∑ s ∈ G, b s := by
  have key : ∀ c, ∑ s ∈ G, part (fun s => β s + c) a b s = ∑ s ∈ G, part β a b s + c * (∑ s ∈ G, a s - ∑ s ∈ G, b s) := by
    intro c
    simp only [part, add_mul, sum_add_distrib, ← mul_sum, sum_sub_distrib]
  constructor
  · intro h
    have := h 1
    rw [key 1] at this
    linarith
  · intro h c
    rw [key c, h]; ring

/-- **What is identified: replacements.** Giving momentum `d` from species `t` to species `s` changes the response by `d (β s - β t)`,
and a shift leaves this number alone. "Kaons replaced by charged pions" is such a statement; "the kaon part" without a partner is not. -/
theorem replacement [DecidableEq S] (α c d : ℝ) (β x : S → ℝ) (s t : S) :
    response α β (x + Pi.single s d - Pi.single t d) - response α β x = d * (β s - β t) ∧
      (β s + c) - (β t + c) = β s - β t := by
  refine ⟨?_, by ring⟩
  simp only [response, Pi.sub_apply, Pi.add_apply, mul_sub, mul_add, sum_sub_distrib, sum_add_distrib, Pi.single_apply, mul_ite,
    mul_zero, sum_ite_eq', mem_univ, ite_true]
  ring

/-- Leaving species `t` out of the fit (as the program does with charged pions) is the shift that sets its slope to zero.
The parts of the other species then add up to the total. -/
theorem baseline_total [DecidableEq S] (β a b : S → ℝ) (ha : IsMix a) (hb : IsMix b) (t : S) :
    ∑ s ∈ univ.erase t, part (fun s => β s - β t) a b s = ∑ s, part β a b s := by
  have h := total_invariant (-(β t)) β a b ha hb
  rw [← h, ← sum_erase_add univ _ (mem_univ t)]
  simp [part, sub_eq_add_neg]

/-! ## Cancellation, in a form that does not depend on the baseline -/

/-- Sum of the sizes of all parts, with every slope moved by `c`. -/
def movement (β a b : S → ℝ) (c : ℝ) : ℝ := ∑ s, |part (fun s => β s + c) a b s|

/-- In every description the sizes of the parts add up to at least the size of the total. -/
theorem total_le_movement (β a b : S → ℝ) (ha : IsMix a) (hb : IsMix b) (c : ℝ) :
    |∑ s, part β a b s| ≤ movement β a b c := by
  rw [← total_invariant c β a b ha hb]; exact abs_sum_le_sum_abs _ _

/-- Weighted distances: moving `c` to one of the points `-β t` never makes the sum larger, if the weights on the positive side win. -/
private lemma step_down (w β : S → ℝ) (hw : ∀ s, 0 ≤ w s) (c : ℝ) (h0 : ∀ s, β s + c ≠ 0)
    (hP : ∑ s with β s + c < 0, w s ≤ ∑ s with 0 < β s + c, w s) [Nonempty S] :
    ∃ t, ∑ s, w s * |β s - β t| ≤ ∑ s, w s * |β s + c| := by
  classical
  by_cases hpos : (univ.filter fun s => 0 < β s + c).Nonempty
  · obtain ⟨t, ht, hmin⟩ := exists_min_image _ (fun s => β s + c) hpos
    rw [mem_filter] at ht
    refine ⟨t, ?_⟩
    set d := β t + c with hd
    have hdpos : 0 < d := ht.2
    have term : ∀ s, w s * |β s - β t| = w s * |β s + c| + (if 0 < β s + c then -(d * w s) else d * w s) := by
      intro s
      by_cases hs : 0 < β s + c
      · have hle : d ≤ β s + c := hmin s (mem_filter.mpr ⟨mem_univ s, hs⟩)
        have e : β s - β t = β s + c - d := by rw [hd]; ring
        rw [ite_eq_left hs, e, abs_of_nonneg (by linarith), abs_of_pos hs]; ring
      · have hneg : β s + c < 0 := lt_of_le_of_ne (not_lt.mp hs) (h0 s)
        have e : β s - β t = β s + c - d := by rw [hd]; ring
        rw [ite_eq_right hs, e, abs_of_neg (by linarith), abs_of_neg hneg]; ring
    have hneg_filter : (univ.filter fun s => ¬ 0 < β s + c) = univ.filter fun s => β s + c < 0 := by
      ext s; simp only [mem_filter, mem_univ, true_and, not_lt]
      exact ⟨fun h => lt_of_le_of_ne h (h0 s), le_of_lt⟩
    simp_rw [term]
    rw [sum_add_distrib, sum_ite, hneg_filter, sum_neg_distrib, ← mul_sum, ← mul_sum]
    nlinarith [mul_le_mul_of_nonneg_left hP hdpos.le]
  · rw [not_nonempty_iff_eq_empty] at hpos
    rw [hpos, sum_empty] at hP
    have hz : ∀ s, w s = 0 := by
      intro s
      have hs : β s + c < 0 := by
        have : s ∉ univ.filter fun s => 0 < β s + c := by rw [hpos]; simp
        simp only [mem_filter, mem_univ, true_and, not_lt] at this
        exact lt_of_le_of_ne this (h0 s)
      have hall : ∑ s with β s + c < 0, w s = 0 := le_antisymm hP (sum_nonneg fun s _ => hw s)
      exact (sum_eq_zero_iff_of_nonneg (fun s _ => hw s)).mp hall s (mem_filter.mpr ⟨mem_univ s, hs⟩)
    exact ⟨Classical.arbitrary S, by simp [hz]⟩

/-- **The smallest movement is reached when one of the species is the baseline.** So the unavoidable cancellation is found by
trying each species once; no other choice of the zero point can make the parts smaller. `jetscope.identify` does this. -/
theorem movement_min_at_baseline [Nonempty S] (β a b : S → ℝ) :
    ∃ t, ∀ c, movement β a b (-(β t)) ≤ movement β a b c := by
  classical
  have form : ∀ c, movement β a b c = ∑ s, |a s - b s| * |β s + c| := by
    intro c; simp only [movement, part, abs_mul]; exact sum_congr rfl fun s _ => mul_comm _ _
  obtain ⟨t, -, ht⟩ := exists_min_image univ (fun t => movement β a b (-(β t))) univ_nonempty
  refine ⟨t, fun c => ?_⟩
  suffices h : ∃ u, movement β a b (-(β u)) ≤ movement β a b c by
    obtain ⟨u, hu⟩ := h; exact (ht u (mem_univ u)).trans hu
  by_cases h0 : ∃ s, β s + c = 0
  · obtain ⟨s, hs⟩ := h0
    exact ⟨s, by rw [show -(β s) = c by linarith]⟩
  · push Not at h0
    rcases le_total (∑ s with β s + c < 0, |a s - b s|) (∑ s with 0 < β s + c, |a s - b s|) with h | h
    · obtain ⟨u, hu⟩ := step_down (fun s => |a s - b s|) β (fun s => abs_nonneg _) c h0 h
      exact ⟨u, by rw [form, form]; simpa [sub_eq_add_neg] using hu⟩
    · have h0' : ∀ s, (fun s => -β s) s + -c ≠ 0 := fun s hs => h0 s (by simp only at hs; linarith)
      have h' : ∑ s with (fun s => -β s) s + -c < 0, |a s - b s| ≤ ∑ s with 0 < (fun s => -β s) s + -c, |a s - b s| := by
        have e1 : (univ.filter fun s => (fun s => -β s) s + -c < 0) = univ.filter fun s => 0 < β s + c := by
          ext s; simp only [mem_filter, mem_univ, true_and]; constructor <;> intro h <;> linarith
        have e2 : (univ.filter fun s => 0 < (fun s => -β s) s + -c) = univ.filter fun s => β s + c < 0 := by
          ext s; simp only [mem_filter, mem_univ, true_and]; constructor <;> intro h <;> linarith
        rw [e1, e2]; exact h
      obtain ⟨u, hu⟩ := step_down (fun s => |a s - b s|) (fun s => -β s) (fun s => abs_nonneg _) (-c) h0' h'
      refine ⟨u, ?_⟩
      rw [form, form]
      have l : ∀ s, |(-β s) - (-β u)| = |β s + -β u| := fun s => by rw [← abs_neg]; congr 1; ring
      have r : ∀ s, |(-β s) + -c| = |β s + c| := fun s => by rw [← abs_neg]; congr 1; ring
      calc ∑ s, |a s - b s| * |β s + -β u| = ∑ s, |a s - b s| * |(-β s) - (-β u)| := sum_congr rfl fun s _ => by rw [l]
        _ ≤ ∑ s, |a s - b s| * |(-β s) + -c| := hu
        _ = ∑ s, |a s - b s| * |β s + c| := sum_congr rfl fun s _ => by rw [r]

/-! ## The unexplained rest -/

/-- **A bound for the rest.** If both samples go through the same detector, whose mean response differs from the linear form by at most `ε`
in either sample, then the rest is at most `2 ε`. A larger rest means: the chain is not the same, or the description of the content misses something. -/
theorem rest_le (α ε ra rb : ℝ) (β a b : S → ℝ) (ha : |ra - response α β a| ≤ ε) (hb : |rb - response α β b| ≤ ε) :
    |(ra - rb) - ∑ s, part β a b s| ≤ 2 * ε := by
  rw [← response_sub α β a b]
  have : ra - rb - (response α β a - response α β b) = (ra - response α β a) - (rb - response α β b) := by ring
  rw [this]
  calc |(ra - response α β a) - (rb - response α β b)| ≤ |ra - response α β a| + |rb - response α β b| := abs_sub _ _
    _ ≤ 2 * ε := by linarith

end JetFormal
