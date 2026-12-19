/-
  scripts/audit.lean

  Prints the axiom set of every theorem this repository proves.  The point is that
  the trust boundary of the development is *machine-readable*: no claim in
  `docs/STATUS.md` has to be taken on faith.

  Expected output:
    * structural theorems  ->  no axioms at all (or only `propext`)
    * `native_decide` ones ->  includes `Lean.ofReduceBool` (compiler trust)
  A `sorryAx` anywhere would show up as `sorryAx` in this listing, which is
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
#print axioms Goldbach.goldbach_up_to_20000
#print axioms Goldbach.even_sum_of_two_primes
#print axioms Goldbach.three_primes_up_to_40003
