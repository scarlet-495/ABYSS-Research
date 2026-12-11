import Mathlib.Data.Nat.Choose.Basic

/- MFDE FINAL B6, COMPLETE_PROOFS.md §4b. Finite arithmetic certificate. -/
namespace MFDEFinal.B6

/-- Response counts for A positive, A negative, B positive and B negative. -/
structure Counts where
  aPos : ℕ
  aNeg : ℕ
  bPos : ℕ
  bNeg : ℕ

/-- Each response probability uses denominator 4. At a leaf of depth Q,
    these are the two path-probability numerators over 4^Q. -/
def terminalWeight (counts : Counts) : ℕ :=
  min (3 ^ counts.aPos * 2 ^ (counts.bPos + counts.bNeg))
      (3 ^ counts.bPos * 2 ^ (counts.aPos + counts.aNeg))

/-- Minimum of the two possible action costs with the given horizon remaining.
    Every terminal weight in one evaluation has the same denominator. -/
def adaptiveWeight : ℕ → Counts → ℕ
  | 0, counts => terminalWeight counts
  | remaining + 1, counts =>
    let onA := adaptiveWeight remaining { counts with aPos := counts.aPos + 1 } +
      adaptiveWeight remaining { counts with aNeg := counts.aNeg + 1 }
    let onB := adaptiveWeight remaining { counts with bPos := counts.bPos + 1 } +
      adaptiveWeight remaining { counts with bNeg := counts.bNeg + 1 }
    min onA onB

/-- Fixed plans with k uses of A and (Q - k) uses of B are grouped by
    positive-response counts. The binomial factors count each group. -/
def fixedPlanWeight (Q k : ℕ) : ℕ :=
  ((List.range (k + 1)).map fun i =>
    ((List.range (Q - k + 1)).map fun j =>
      k.choose i * (Q - k).choose j * terminalWeight ⟨i, k - i, j, Q - k - j⟩).sum).sum

/-- Minimize over k = 0, ..., Q, starting with the all-B plan. -/
def fixedWeight (Q : ℕ) : ℕ :=
  (List.range (Q + 1)).foldl (fun best k => min best (fixedPlanWeight Q k))
    (fixedPlanWeight Q 0)

/-- The pair of numerators uses denominator 2 * 4^Q to include the uniform prior. -/
def riskNumerators (Q : ℕ) : ℕ × ℕ :=
  (adaptiveWeight Q ⟨0, 0, 0, 0⟩, fixedWeight Q)

theorem riskNumerators_5_6_7 :
    riskNumerators 5 = (547, 552) ∧
    riskNumerators 6 = (2028, 2052) ∧
    riskNumerators 7 = (7579, 7703) := by
  decide

theorem quarterThreshold_5_6_7 :
    2 * 4^5 < 4 * (riskNumerators 5).1 ∧
    4 * (riskNumerators 6).1 ≤ 2 * 4^6 ∧
    2 * 4^6 < 4 * (riskNumerators 6).2 ∧
    4 * (riskNumerators 7).2 ≤ 2 * 4^7 := by
  decide

#print axioms riskNumerators_5_6_7
#print axioms quarterThreshold_5_6_7

end MFDEFinal.B6
