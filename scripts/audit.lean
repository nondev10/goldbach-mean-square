/-
  scripts/audit.lean

  Prints the axiom set of every theorem this repository proves.  The point is that
  the trust boundary of the development is *machine-readable*: no claim in
  `docs/STATUS.md` has to be taken on faith.

  Every theorem of this development is closed by the kernel alone, so the expected
  output is Lean's three standard axioms at worst -- `propext`, `Classical.choice`,
  `Quot.sound` -- and nothing else.  There is no `native_decide` in the tree, hence no
  `Lean.ofReduceBool`, and a `sorryAx` anywhere would show up in this listing, which is
  exactly why this file exists.
-/

import Goldbach

#print axioms Goldbach.statement_iff_goldbach
#print axioms Goldbach.goldbach_iff_half
#print axioms Goldbach.le_half_of_add_eq
#print axioms Goldbach.goldbach_iff_odd_primes
#print axioms Goldbach.goldbach_iff_all_up_to
#print axioms Goldbach.goldbachEvenUpTo_iff_upTo
#print axioms Goldbach.strong_implies_weak
#print axioms Goldbach.threePrimesUpTo_of_goldbachUpTo
#print axioms Goldbach.isPrimeB_iff
#print axioms Goldbach.goldbachWitness_spec
#print axioms Goldbach.goldbachUpTo_of_check
#print axioms Goldbach.partner_involution
#print axioms Goldbach.self_mem_allPartners
#print axioms Goldbach.goldbach_iff_partners_nonempty
#print axioms Goldbach.goldbach_up_to_200
#print axioms Goldbach.even_sum_of_two_primes
#print axioms Goldbach.three_primes_up_to_403
#print axioms Goldbach.partners_nonempty_200
#print axioms Goldbach.goldbachEvenUpTo_400
#print axioms Goldbach.orbit_parity
#print axioms Goldbach.reflect_involutive
#print axioms Goldbach.fix_length
#print axioms Goldbach.allPartners_length_parity
