/-
  Goldbach/Counting.lean

  The counting form of the parity theorem: the number of primes `p ≤ 2n` whose reflection
  `2n − p` is again prime is odd exactly when `n` is prime.

  The paper proves this by Burnside's lemma for the involution `σ(p) = 2n − p`: the
  orbits have size one (the diagonal `p = n`) or two, so the total count is congruent
  modulo two to the number of fixed points, and the diagonal is inhabited exactly when
  `n` is prime.  This file formalises that argument in the zero-dependency fragment of
  Lean 4: `orbit_parity` is the general statement (an involution acting on a `Nodup` list
  closed under it has the parity of its fixed points), proved by removing a whole orbit
  at a time; everything else instantiates it with `reflect n`.

  Nothing here assumes anything about Goldbach: it is a theorem about the reflection, and
  it is the machine-checked content of Theorem 3.3 / Corollary 3.5 of the paper.
-/

import Goldbach.Partners

namespace Goldbach

variable {α : Type} [BEq α] [LawfulBEq α]

theorem mem_erase_of_mem_of_ne {a b : α} :
    ∀ {l : List α}, l.Nodup → a ∈ l → a ≠ b → a ∈ l.erase b
  | [], _, h, _ => by simp at h
  | c :: t, hnd, ha, hne => by
    have hcons := List.nodup_cons.mp hnd
    rw [List.erase]
    by_cases hcb : (c == b) = true
    · have hcb' : c = b := beq_iff_eq.mp hcb
      simp only [hcb, if_true]
      rcases List.mem_cons.mp ha with h | h
      · exact absurd (h.trans hcb') hne
      · exact h
    · simp only [hcb, if_false, Bool.false_eq_true]
      rcases List.mem_cons.mp ha with h | h
      · subst h; exact List.mem_cons_self ..
      · exact List.mem_cons_of_mem _ (mem_erase_of_mem_of_ne hcons.2 h hne)

theorem ne_of_mem_erase {a b : α} :
    ∀ {l : List α}, l.Nodup → a ∈ l.erase b → a ≠ b
  | [], _, h => by simp at h
  | c :: t, hnd, h => by
    have hcons := List.nodup_cons.mp hnd
    rw [List.erase] at h
    by_cases hcb : (c == b) = true
    · have hcb' : c = b := beq_iff_eq.mp hcb
      simp only [hcb, if_true] at h
      have : a ≠ c := fun ha => hcons.1 (ha ▸ h)
      exact fun hab => this (hab.trans hcb'.symm)
    · simp only [hcb, if_false, Bool.false_eq_true] at h
      rcases List.mem_cons.mp h with h' | h'
      · subst h'; exact fun h => hcb (beq_iff_eq.mpr h)
      · exact ne_of_mem_erase hcons.2 h'

theorem filter_erase_of_false {P : α → Bool} {x : α} :
    ∀ {l : List α}, P x = false → x ∈ l → (l.erase x).filter P = l.filter P
  | [], _, h => by simp at h
  | a :: t, hP, hx => by
    rw [List.erase]
    by_cases hax : (a == x) = true
    · have hax' : a = x := beq_iff_eq.mp hax
      subst hax'
      simp only [hax, if_true, List.filter_cons, hP, Bool.false_eq_true, if_false]
    · simp only [hax, if_false, Bool.false_eq_true]
      have hx' : x ∈ t := by
        rcases List.mem_cons.mp hx with h | h
        · exact absurd h.symm (fun e => hax (beq_iff_eq.mpr e))
        · exact h
      rw [List.filter_cons, List.filter_cons, filter_erase_of_false hP hx']

/-- The reflection `p ↦ 2n − p`, extended by the identity outside `[0, 2n]` so that it is
a global involution on `Nat`. -/
def reflect (n p : Nat) : Nat := if p ≤ 2 * n then 2 * n - p else p

theorem reflect_involutive (n p : Nat) : reflect n (reflect n p) = p := by
  unfold reflect
  by_cases h : p ≤ 2 * n
  · rw [if_pos h]
    have h1 : 2 * n - p ≤ 2 * n := Nat.sub_le _ _
    rw [if_pos h1]
    omega
  · rw [if_neg h, if_neg h]

theorem mem_allPartners_reflect {n p : Nat} (hp : p ∈ allPartners n) :
    reflect n p ∈ allPartners n := by
  have hmem := (mem_allPartners (n := n) (p := p)).mp hp
  obtain ⟨hle, hpr, hpr'⟩ := hmem
  unfold reflect
  rw [if_pos hle]
  refine (mem_allPartners (n := n) (p := 2 * n - p)).mpr ⟨Nat.sub_le _ _, hpr', ?_⟩
  have hsub : 2 * n - (2 * n - p) = p := by omega
  rw [hsub]; exact hpr

theorem reflect_fixed_iff {n p : Nat} (hp : p ∈ allPartners n) :
    (reflect n p == p) = true ↔ p = n := by
  have hle := ((mem_allPartners (n := n) (p := p)).mp hp).1
  rw [beq_iff_eq]
  unfold reflect
  rw [if_pos hle]
  constructor
  · intro h; omega
  · intro h; subst h; omega

/-- Parity of a finite set under an involution equals the parity of its fixed points. -/
theorem orbit_parity (σ : α → α) (hinv : ∀ x, σ (σ x) = x) :
    ∀ (l : List α), l.Nodup → (∀ x ∈ l, σ x ∈ l) →
      l.length % 2 = (l.filter (fun y => σ y == y)).length % 2
  | [], _, _ => by simp
  | a :: t, hnd, hcl => by
    have hcons := List.nodup_cons.mp hnd
    by_cases hfix : (σ a == a) = true
    · have hafix : σ a = a := beq_iff_eq.mp hfix
      have hcl_t : ∀ x ∈ t, σ x ∈ t := fun x hx => by
        rcases List.mem_cons.mp (hcl x (List.mem_cons_of_mem _ hx)) with h | h
        · exfalso
          have hx_eq : x = a := (hinv x).symm.trans (by rw [h, hafix])
          exact hcons.1 (hx_eq ▸ hx)
        · exact h
      have ih := orbit_parity σ hinv t hcons.2 hcl_t
      rw [List.filter_cons, hfix, List.length_cons]
      simp only [if_true, List.length_cons]
      simp [Nat.add_mod, ih]
    · have ha_false : (σ a == a) = false := by
        cases h : (σ a == a) with
        | false => rfl
        | true => exact absurd h hfix
      have hne : σ a ≠ a := fun h => hfix (beq_iff_eq.mpr h)
      have hb_t : σ a ∈ t := by
        rcases List.mem_cons.mp (hcl a (List.mem_cons_self ..)) with h | h
        · exact absurd h hne
        · exact h
      have hnd' : (t.erase (σ a)).Nodup := List.Nodup.erase (σ a) hcons.2
      have hcl' : ∀ x ∈ t.erase (σ a), σ x ∈ t.erase (σ a) := by
        intro x hx
        have hx_t : x ∈ t := List.mem_of_mem_erase hx
        have hx_ne : x ≠ σ a := ne_of_mem_erase hcons.2 hx
        have hmem : σ x ∈ a :: t := hcl x (List.mem_cons_of_mem _ hx_t)
        have hne_a : σ x ≠ a := by
          intro h
          have : x = σ a := (hinv x).symm.trans (by rw [h])
          exact hx_ne this
        have hmem_t : σ x ∈ t := by
          rcases List.mem_cons.mp hmem with h | h
          · exact absurd h hne_a
          · exact h
        have hne_b : σ x ≠ σ a := by
          intro h
          have : x = a := (hinv x).symm.trans (by rw [h, hinv])
          exact hcons.1 (this ▸ hx_t)
        exact mem_erase_of_mem_of_ne hcons.2 hmem_t hne_b
      have ih := orbit_parity σ hinv (t.erase (σ a)) hnd' hcl'
      have hbP : (fun y => σ y == y) (σ a) = false := by
        show (σ (σ a) == σ a) = false
        rw [hinv]
        cases h : (a == σ a) with
        | false => rfl
        | true => exact absurd (beq_iff_eq.mp h).symm hne
      have hlen : t.length = (t.erase (σ a)).length + 1 := by
        have hpos : 0 < t.length := List.length_pos_of_mem hb_t
        have := List.length_erase_of_mem hb_t
        omega
      have hfil : ((a :: t).filter (fun y => σ y == y)).length
          = ((t.erase (σ a)).filter (fun y => σ y == y)).length := by
        simp only [List.filter_cons, ha_false, Bool.false_eq_true, if_false]
        exact congrArg List.length (filter_erase_of_false (P := fun y => σ y == y) hbP hb_t).symm
      rw [hfil, List.length_cons, hlen]
      have hstep : (t.erase (σ a)).length + 1 + 1 = (t.erase (σ a)).length + 2 := by omega
      rw [hstep, Nat.add_mod]
      simp [ih]
termination_by l _ _ => l.length
decreasing_by
  simp_wf
  have := List.length_erase_of_mem hb_t
  simp only [List.length_cons]
  omega

/-- A `Nodup` list all of whose elements are `n` has length at most one. -/
theorem nodup_length_le_one {n : Nat} {l : List Nat} (hnd : l.Nodup)
    (hall : ∀ x ∈ l, x = n) : l.length ≤ 1 := by
  cases l with
  | nil => simp
  | cons a t =>
    have ha : a = n := hall a (List.mem_cons_self ..)
    cases t with
    | nil => simp
    | cons b u =>
      have hb : b = n := hall b (by simp)
      have hnd' := List.nodup_cons.mp hnd
      exact absurd (by rw [ha, hb]; exact List.mem_cons_self ..) hnd'.1

theorem allPartners_nodup (n : Nat) : (allPartners n).Nodup :=
  List.Nodup.sublist List.filter_sublist List.nodup_range

theorem mem_allPartners_self_iff {n : Nat} (hn : 2 ≤ n) :
    n ∈ allPartners n ↔ IsPrime n := by
  rw [mem_allPartners]
  constructor
  · intro h; exact h.2.1
  · intro hp
    refine ⟨by omega, hp, ?_⟩
    have : 2 * n - n = n := by omega
    rw [this]; exact hp

/-- The fixed points of the reflection inside the partner set: exactly `{n}` when `n` is
prime, and empty otherwise. -/
theorem fix_length {n : Nat} (hn : 2 ≤ n) :
    ((allPartners n).filter (fun y => reflect n y == y)).length
      = if isPrimeB n = true then 1 else 0 := by
  have hnd := allPartners_nodup n
  have hall : ∀ x ∈ (allPartners n).filter (fun y => reflect n y == y), x = n := by
    intro x hx
    have hx' := List.mem_filter.mp hx
    exact (reflect_fixed_iff hx'.1).mp hx'.2
  by_cases hp : isPrimeB n = true
  · rw [if_pos hp]
    have hmem : n ∈ (allPartners n).filter (fun y => reflect n y == y) := by
      refine List.mem_filter.mpr ⟨?_, ?_⟩
      · exact (mem_allPartners_self_iff hn).mpr ((isPrimeB_iff n).mp hp)
      · have : reflect n n = n := by
          unfold reflect
          rw [if_pos (by omega)]
          omega
        rw [this]
        exact beq_iff_eq.mpr rfl
    have hpos : 0 < _ := List.length_pos_iff_exists_mem.mpr ⟨n, hmem⟩
    have hle := nodup_length_le_one (List.Nodup.sublist List.filter_sublist hnd) hall
    omega
  · rw [if_neg hp]
    have hempty : (allPartners n).filter (fun y => reflect n y == y) = [] := by
      rw [List.filter_eq_nil_iff]
      intro a ha htrue
      have hae : a = n := (reflect_fixed_iff ha).mp htrue
      have hn_mem : n ∈ allPartners n := hae ▸ ha
      have hpr : IsPrime n := (mem_allPartners_self_iff hn).mp hn_mem
      exact hp ((isPrimeB_iff n).mpr hpr)
    rw [hempty]
    simp

/-- **Parity of the partner count.**  The number `R(n)` of primes `p ≤ 2n` with `2n − p`
also prime is odd exactly when `n` is prime. -/
theorem allPartners_length_parity {n : Nat} (hn : 2 ≤ n) :
    (allPartners n).length % 2 = 1 ↔ IsPrime n := by
  have hpar := orbit_parity (reflect n) (reflect_involutive n) (allPartners n)
    (allPartners_nodup n) (fun p hp => mem_allPartners_reflect hp)
  rw [fix_length hn] at hpar
  by_cases hp : isPrimeB n = true
  · rw [if_pos hp] at hpar
    rw [hpar]
    constructor
    · intro _; exact (isPrimeB_iff n).mp hp
    · intro _; decide
  · rw [if_neg hp] at hpar
    rw [hpar]
    constructor
    · intro hc; exact absurd hc (by decide)
    · intro hpr; exact absurd ((isPrimeB_iff n).mpr hpr) hp

end Goldbach
