import Mathlib

/-!
# When the hand-over from generator to detector simulation counts momentum twice

A model of `Generator::HepMC2G4` and `Generator::particleAssignDaughters` in CMSSW (SimG4Core/Generators).
The main loop looks at every particle of the event once:
* a final particle (status 1) is given to the detector simulation;
* a decayed particle with a *known* status code (2) that decays *far* out (beyond `RDecLenCut`, 2.9 cm) is given together with its planned decay.
  All its daughters are marked as used. The plan goes on through daughters with a known status and stops at any other daughter:
  that daughter is given without a plan, and what it decayed into is not marked;
* any other decayed particle is skipped, and its daughters are looked at in turn;
* marked particles are skipped.

`given` is the momentum that reaches the detector simulation, `true` the momentum the generator made. Not in the model: fiducial cuts,
exotic particles, the very forward region. The loop meets parents before their daughters, as in the event records used here.
-/

namespace JetFormal.HandOver

mutual
/-- A particle with everything it decays into. `known`: status code 2. `far`: decays beyond the cut. -/
inductive Tree where
  | final (p : ℚ)
  | decayed (known far : Bool) (daughters : Forest)
inductive Forest where
  | nil
  | cons (t : Tree) (rest : Forest)
end

mutual
/-- Momentum the generator made. -/
def Tree.made : Tree → ℚ
  | .final p => p
  | .decayed _ _ d => d.made
def Forest.made : Forest → ℚ
  | .nil => 0
  | .cons t r => t.made + r.made
end

mutual
/-- Momentum given to the detector by the main loop, starting from a particle that is not marked. -/
def Tree.given : Tree → ℚ
  | .final p => p
  | .decayed known far d => if known && far then d.made + d.extra else d.given
def Forest.given : Forest → ℚ
  | .nil => 0
  | .cons t r => t.given + r.given
/-- Momentum given *in addition* below a particle that already belongs to a plan. -/
def Tree.extra : Tree → ℚ
  | .final _ => 0
  | .decayed known _ d => if known then d.extra else d.given
def Forest.extra : Forest → ℚ
  | .nil => 0
  | .cons t r => t.extra + r.extra
end

mutual
/-- No negative momenta. -/
def Tree.Pos : Tree → Prop
  | .final p => 0 ≤ p
  | .decayed _ _ d => d.Pos
def Forest.Pos : Forest → Prop
  | .nil => True
  | .cons t r => t.Pos ∧ r.Pos
end

mutual
/-- Every decayed particle has a known status (Pythia 8; or Herwig with `FixOfFinalStateRadiation`). -/
def Tree.AllKnown : Tree → Prop
  | .final _ => True
  | .decayed known _ d => known = true ∧ d.AllKnown
def Forest.AllKnown : Forest → Prop
  | .nil => True
  | .cons t r => t.AllKnown ∧ r.AllKnown
end

mutual
/-- No particle with a known status decays beyond the cut. -/
def Tree.AllNear : Tree → Prop
  | .final _ => True
  | .decayed known far d => (known && far) = false ∧ d.AllNear
def Forest.AllNear : Forest → Prop
  | .nil => True
  | .cons t r => t.AllNear ∧ r.AllNear
end

mutual
theorem Tree.made_nonneg : ∀ t : Tree, t.Pos → 0 ≤ t.made
  | .final _, h => h
  | .decayed _ _ d, h => Forest.made_nonneg d h
theorem Forest.made_nonneg : ∀ f : Forest, f.Pos → 0 ≤ f.made
  | .nil, _ => le_refl _
  | .cons t r, h => add_nonneg (Tree.made_nonneg t h.1) (Forest.made_nonneg r h.2)
end

mutual
/-- **Nothing is ever lost:** at least the momentum that was made is given to the detector. -/
theorem Tree.made_le_given : ∀ t : Tree, t.Pos → t.made ≤ t.given
  | .final _, _ => le_refl _
  | .decayed known far d, h => by
      simp only [Tree.made, Tree.given]
      split
      · exact le_add_of_nonneg_right (Forest.extra_nonneg d h)
      · exact Forest.made_le_given d h
theorem Forest.made_le_given : ∀ f : Forest, f.Pos → f.made ≤ f.given
  | .nil, _ => le_refl _
  | .cons t r, h => add_le_add (Tree.made_le_given t h.1) (Forest.made_le_given r h.2)
theorem Tree.extra_nonneg : ∀ t : Tree, t.Pos → 0 ≤ t.extra
  | .final _, _ => le_refl _
  | .decayed known _ d, h => by
      simp only [Tree.extra]
      split
      · exact Forest.extra_nonneg d h
      · exact (Forest.made_nonneg d h).trans (Forest.made_le_given d h)
theorem Forest.extra_nonneg : ∀ f : Forest, f.Pos → 0 ≤ f.extra
  | .nil, _ => le_refl _
  | .cons t r, h => add_nonneg (Tree.extra_nonneg t h.1) (Forest.extra_nonneg r h.2)
end

mutual
theorem Tree.extra_known : ∀ t : Tree, t.AllKnown → t.extra = 0
  | .final _, _ => rfl
  | .decayed known _ d, h => by simp only [Tree.extra, h.1, ite_true]; exact Forest.extra_known d h.2
theorem Forest.extra_known : ∀ f : Forest, f.AllKnown → f.extra = 0
  | .nil, _ => rfl
  | .cons t r, h => by simp only [Forest.extra, Tree.extra_known t h.1, Forest.extra_known r h.2, add_zero]
end

mutual
/-- **The repair is right.** If every status code is known, the detector gets exactly what was made, wherever the decays are. -/
theorem Tree.given_of_known : ∀ t : Tree, t.AllKnown → t.given = t.made
  | .final _, _ => rfl
  | .decayed known far d, h => by
      simp only [Tree.given, Tree.made]
      split
      · rw [Forest.extra_known d h.2, add_zero]
      · exact Forest.given_of_known d h.2
theorem Forest.given_of_known : ∀ f : Forest, f.AllKnown → f.given = f.made
  | .nil, _ => rfl
  | .cons t r, h => by simp only [Forest.given, Forest.made, Tree.given_of_known t h.1, Forest.given_of_known r h.2]
end

mutual
/-- **No fault near the beam line.** Without a far decay the detector gets exactly what was made, whatever the status codes are. -/
theorem Tree.given_of_near : ∀ t : Tree, t.AllNear → t.given = t.made
  | .final _, _ => rfl
  | .decayed known far d, h => by simp only [Tree.given, Tree.made, h.1]; exact Forest.given_of_near d h.2
theorem Forest.given_of_near : ∀ f : Forest, f.AllNear → f.given = f.made
  | .nil, _ => rfl
  | .cons t r, h => by simp only [Forest.given, Forest.made, Tree.given_of_near t h.1, Forest.given_of_near r h.2]
end

/-! ## The exact size of the fault, for every decay tree -/

mutual
/-- Momentum that arrives too much, starting from a particle that is not marked. -/
def Tree.copied : Tree → ℚ
  | .final _ => 0
  | .decayed known far d => if known && far then d.copiedInPlan else d.copied
def Forest.copied : Forest → ℚ
  | .nil => 0
  | .cons t r => t.copied + r.copied
/-- The same below a particle that belongs to a plan: a decayed particle of unknown status arrives once more, with all it holds. -/
def Tree.copiedInPlan : Tree → ℚ
  | .final _ => 0
  | .decayed known _ d => if known then d.copiedInPlan else d.made + d.copied
def Forest.copiedInPlan : Forest → ℚ
  | .nil => 0
  | .cons t r => t.copiedInPlan + r.copiedInPlan
end

mutual
/-- **What arrives is what was made, plus the copies:** every decayed particle of unknown status whose mothers, back to a far decay, all have
a known status arrives a second time. Nothing else is counted twice, and nothing is lost. -/
theorem Tree.given_eq : ∀ t : Tree, t.given = t.made + t.copied
  | .final p => by simp [Tree.given, Tree.made, Tree.copied]
  | .decayed known far d => by
      simp only [Tree.given, Tree.made, Tree.copied]
      split
      · rw [Forest.extra_eq d]
      · exact Forest.given_eq d
theorem Forest.given_eq : ∀ f : Forest, f.given = f.made + f.copied
  | .nil => by simp [Forest.given, Forest.made, Forest.copied]
  | .cons t r => by simp only [Forest.given, Forest.made, Forest.copied, Tree.given_eq t, Forest.given_eq r]; ring
theorem Tree.extra_eq : ∀ t : Tree, t.extra = t.copiedInPlan
  | .final _ => rfl
  | .decayed known _ d => by
      simp only [Tree.extra, Tree.copiedInPlan]
      split
      · exact Forest.extra_eq d
      · exact Forest.given_eq d
theorem Forest.extra_eq : ∀ f : Forest, f.extra = f.copiedInPlan
  | .nil => rfl
  | .cons t r => by simp only [Forest.extra, Forest.copiedInPlan, Tree.extra_eq t, Forest.extra_eq r]
end

/-- The special case of the project. A far decay with a known status, one daughter of unknown status (decayed near its origin or not, into anything
free of further faults) and other daughters without faults: the momentum of that daughter arrives exactly twice. -/
theorem given_far_unknown (far' : Bool) (d r : Forest) (hd : d.given = d.made) (hr : r.extra = 0) :
    (Tree.decayed true true (.cons (.decayed false far' d) r)).given
      = (Tree.decayed true true (.cons (.decayed false far' d) r)).made + (Tree.decayed false far' d).made := by
  simp [Tree.given, Tree.made, Tree.extra, Forest.made, Forest.extra, hd, hr]

/-! ## The hand-made events of case 2. `Cases.lean` compares the definitions with the outcomes of real CMSSW. -/

/-- B0 → K0 π π, K0 → K0_S or K0_L. `far`: the B0 decays beyond 2.9 cm. `known`: the K0 has status 2 (else 11). -/
def direct (far known : Bool) (k p q : ℚ) : Tree :=
  .decayed true far (.cons (.decayed known false (.cons (.final k) .nil)) (.cons (.final p) (.cons (.final q) .nil)))

/-- B0 → D0 π π, D0 → K0 π π. -/
def throughD (farB farD known : Bool) (k p q p' q' : ℚ) : Tree :=
  .decayed true farB (.cons (.decayed true farD (.cons (.decayed known false (.cons (.final k) .nil)) (.cons (.final p') (.cons (.final q') .nil))))
    (.cons (.final p) (.cons (.final q) .nil)))

theorem direct_far_11 (k p q : ℚ) : (direct true false k p q).given = (direct true false k p q).made + k := by
  simp [direct, Tree.given, Tree.made, Tree.extra, Forest.made, Forest.given, Forest.extra]
theorem direct_far_2 (k p q : ℚ) : (direct true true k p q).given = (direct true true k p q).made := by
  simp [direct, Tree.given, Tree.made, Tree.extra, Forest.made, Forest.extra]
theorem direct_near (known : Bool) (k p q : ℚ) : (direct false known k p q).given = (direct false known k p q).made := by
  cases known <;> simp [direct, Tree.given, Tree.made, Forest.made, Forest.given]
theorem throughD_far_11 (farD : Bool) (k p q p' q' : ℚ) :
    (throughD true farD false k p q p' q').given = (throughD true farD false k p q p' q').made + k := by
  simp [throughD, Tree.given, Tree.made, Tree.extra, Forest.made, Forest.given, Forest.extra]

end JetFormal.HandOver
