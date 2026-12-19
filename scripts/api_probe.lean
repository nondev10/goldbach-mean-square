/-
  scripts/api_probe.lean

  Run this FIRST when a toolchain becomes available: it prints the exact names and
  types of every core lemma the development relies on.  One compile gives the whole
  answer, instead of discovering renames one error at a time.

      LEAN_PATH=build/lib lean scripts/api_probe.lean
-/

-- list membership / filtering (used by isPrimeB's reflection proof and Partners.lean)
#check @List.all_eq_true
#check @List.mem_filter
#check @List.mem_range
#check @List.exists_mem_of_ne_nil
#check @List.not_mem_nil
#check @List.length_filter_le
#check @List.Nodup

-- divisibility and remainder (used to bridge `%` with `∣`)
#check @Nat.mod_eq_zero_of_dvd
#check @Nat.dvd_of_mod_eq_zero
#check @Nat.dvd_iff_mod_eq_zero
#check @Nat.mod_eq_of_lt
#check @Nat.sub_add_cancel
#check @Nat.mul_le_mul
#check @Nat.lt_of_mul_lt_mul_left
#check @Nat.le_of_dvd
#check @Nat.dvd_refl
#check @Nat.dvd_trans

-- decidability glue (used by the nested-`if` checkers)
#check @decide_eq_true_iff
#check @decide_eq_false_iff_not
#check @Bool.and_eq_true
#check @Bool.or_eq_true
#check @Option.isSome

-- arithmetic tactic sanity: `omega` must handle these
example (n p q : Nat) (h : p + q = 2 * n) (hp : n < p) : q ≤ n := by omega
example (n : Nat) (h : 2 ≤ n) : 2 * n - n = n := by omega
example (n m : Nat) (h1 : 2 ≤ m) (h2 : m < 2) : False := by omega

#print axioms decide_eq_true_iff
#print axioms List.all_eq_true
