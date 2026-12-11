import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- MFDE-28 F1, finite incidence step used in MFDE FINAL Parts I–II.
   Query IDs distinguish queries even when their site sets coincide. -/
namespace MFDEFinal

open scoped BigOperators

/-- In a fixed finite query configuration, each site of the root contributes at most
    `D - 1` other queries to its open neighborhood. -/
theorem intersectionDegreeBound {Q X : Type*} [DecidableEq Q] [DecidableEq X]
    (queries : Finset Q) (sites : Q → Finset X) (root : Q) (r D : ℕ)
    (hroot : root ∈ queries) (hsize : (sites root).card ≤ r)
    (hoccupancy : ∀ x ∈ sites root, (queries.filter (fun q => x ∈ sites q)).card ≤ D) :
    ((queries.erase root).filter (fun q => ((sites root) ∩ sites q).Nonempty)).card ≤
      r * (D - 1) := by
  let occupants (x : X) := queries.filter (fun q => x ∈ sites q)
  have hcover :
      (queries.erase root).filter (fun q => ((sites root) ∩ sites q).Nonempty) ⊆
        (sites root).biUnion (fun x => (occupants x).erase root) := by
    intro q hq
    obtain ⟨hq, x, hx⟩ := Finset.mem_filter.mp hq
    obtain ⟨hxr, hxq⟩ := Finset.mem_inter.mp hx
    obtain ⟨hne, hq⟩ := Finset.mem_erase.mp hq
    exact Finset.mem_biUnion.mpr ⟨x, hxr,
      Finset.mem_erase.mpr ⟨hne, Finset.mem_filter.mpr ⟨hq, hxq⟩⟩⟩
  have hlocal (x : X) (hx : x ∈ sites root) : ((occupants x).erase root).card ≤ D - 1 := by
    have hmem : root ∈ occupants x := Finset.mem_filter.mpr ⟨hroot, hx⟩
    rw [Finset.card_erase_of_mem hmem]
    exact Nat.sub_le_sub_right (hoccupancy x hx) 1
  calc
    _ ≤ ((sites root).biUnion (fun x => (occupants x).erase root)).card :=
      Finset.card_le_card hcover
    _ ≤ ∑ x ∈ sites root, ((occupants x).erase root).card := Finset.card_biUnion_le
    _ ≤ ∑ _x ∈ sites root, (D - 1) := Finset.sum_le_sum hlocal
    _ = (sites root).card * (D - 1) := by simp
    _ ≤ r * (D - 1) := Nat.mul_le_mul_right _ hsize

#print axioms intersectionDegreeBound

end MFDEFinal
