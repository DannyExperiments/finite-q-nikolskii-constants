import Std

/- A finite equal-weight version of the common-translation selection step.
   Integer error bounds may represent exact rational bounds after rescaling.
   The manuscript uses a continuous translation average. -/

theorem exists_le_of_sum_le (threshold : Nat) (samples : List Nat)
    (nonempty : samples ≠ [])
    (averageBound : samples.sum ≤ samples.length * threshold) :
    ∃ error ∈ samples, error ≤ threshold := by
  by_cases good : ∃ error ∈ samples, error ≤ threshold
  · exact good
  · exfalso
    have noGood : ∀ error ∈ samples, threshold < error := by
      intro error membership
      exact Nat.lt_of_not_ge (fun small => good ⟨error, membership, small⟩)
    have sum_gt : ∀ xs : List Nat, (∀ x ∈ xs, threshold < x) →
        xs.length * (threshold + 1) ≤ xs.sum := by
      intro xs
      induction xs with
      | nil => simp
      | cons x tail ih =>
        intro allBad
        have headBad := allBad x (by simp)
        have tailBad := ih (fun y hy => allBad y (by simp [hy]))
        simp only [List.length_cons, List.sum_cons, Nat.add_mul, Nat.one_mul]
        omega
    have lower := sum_gt samples noGood
    have positive : 0 < samples.length := List.length_pos_iff.mpr nonempty
    rw [Nat.mul_add, Nat.mul_one] at lower
    omega

theorem common_sample (bound : Nat) (errors : List (Nat × Nat))
    (nonempty : errors ≠ [])
    (averageBound : (errors.map (fun sample => sample.1 + sample.2)).sum ≤
      errors.length * bound) :
    ∃ sample ∈ errors, sample.1 ≤ bound ∧ sample.2 ≤ bound := by
  let totals := errors.map (fun sample => sample.1 + sample.2)
  have nonemptyTotals : totals ≠ [] := by simpa [totals] using nonempty
  have totalBound : totals.sum ≤ totals.length * bound := by simpa [totals] using averageBound
  obtain ⟨total, membership, small⟩ := exists_le_of_sum_le bound totals nonemptyTotals totalBound
  obtain ⟨sample, included, equality⟩ := List.mem_map.mp membership
  refine ⟨sample, included, ?_⟩
  omega

#print axioms exists_le_of_sum_le
#print axioms common_sample
