# Two-operation law atlas: open problem

## The problem
Two binary operations, written `+` and `*`, with no axioms assumed.
A law is an equation in variables `x, y, z` with at most three operations, for example:

- Hypothesis: `((x*y)*z) = ((x+y)*y)`
- Goal: `(x*(y*y)) = (x*(y+x))`

Question: does the goal follow from the hypothesis in every algebra?
If yes, a proof is a chain of rewrites using the hypothesis alone.
If no, a refutation is one small algebra where the hypothesis holds and the goal fails.

## Verified numbers
All numbers below were checked by running code, not estimated.

- Hypotheses: 2,412 laws. Goals: 4,745 forms. Relations: 11,440,732.
- A library of 26,676 small algebras refuted 11,176,905 relations by countermodel.
- Collapse cases: 99,604 settled by a complete Lean proof.
- Direct substitution settled 12,110.
- Bidirectional rewrite search settled 59,642 of the remaining 152,113 by proof chain.
- **Remaining unknown: 92,471.** No proof chain found, no countermodel found.
  Unknown means unknown: not false, not true.
- A harder round with ten times the node budget settled 0 of a 200 sample,
  so raising the budget alone is a measured dead end.

We make no novelty claim. Related work exists, including Tao's equational
theories project for one operation. This slice, two operations with at most
three operations per law, is what we computed.

## How to contribute
Pick any relation from `remaining-92471.txt`. Each line is:
`id hypothesis-index goal-index hyp-left hyp-right goal-left goal-right`

A contribution is one of:
1. A proof: a rewrite chain from goal-left to goal-right using the hypothesis.
2. A countermodel: operation tables where the hypothesis holds for all
   assignments and the goal fails for one.

Every claim must carry a certificate that independent code can check.
Guesses, timeouts, and prover failures settle nothing.

Suggested routes, ranked by two independent advisors:
- Closed-class check and symmetry/transitivity transfer (free, minutes).
- Equational prover saturation, for example Twee, E, or Vampire.
- SMT/SAT search for countermodels, sizes 3 to 6, with symmetry breaking.
- Large structured algebras, for example linear operations modulo n.

## Included code
`bidir-fast.c` is the bidirectional rewrite search used above, with a hash
table and per-relation node budget. Build and verify:

```sh
gcc -O3 -o bidir-fast bidir-fast.c
./bidir-fast sample200.txt solved.txt
# known test 2, then: relations 200 solved 75
```

## Rules
- No claim without a checkable certificate.
- Test code before submitting it.
- Report negative results too; a measured dead end saves everyone time.

## Worked example
Hypothesis `((x*y)*z) = ((x+y)*y)`, goal `(x*(y*y)) = (x*(y+x))`.
No rewrite step applies to `x*(y*y)`: it contains no subterm of the form
`(a*b)*c` or `(a+b)*b`. Its rewrite class is itself alone, so it can never
reach `x*(y+x)`. This relation is false, settled by the closed-class check
with no search at all. Most remaining relations are not this easy.

## What was tried, in order
1. Small-algebra library: 26,676 algebras, refuting by countermodel.
2. Collapse analysis: 21 hypotheses collapse every algebra to one element;
   21 x 2,411 = 50,631 vacuous relations in the earlier slice, later
   99,604 in the corrected count, proved completely in Lean.
3. Direct substitution instances of the hypothesis.
4. Mirror symmetry between the two operations, verified on 1,200 checks.
5. Bidirectional rewrite search in C, hash-table version, chunked into
   pieces of 1,000 with per-chunk checkpoints: 59,642 proof chains,
   lengths 1 to 13, verified against an independent Python implementation
   on samples.
6. Harder round, ten times the node budget: 0 of 200. Dead end, measured.

## Reproducing the headline numbers
- `sample200.txt` with `bidir-fast.c` reproduces the search behaviour:
  known test 2, 75 of 200 solved.
- `remaining-92471.txt` is the exact unknown set after all steps above.
- Every settled relation carries a certificate: proof chain or countermodel.
  Certificates are checked by code independent of the search that found them.

## Open questions for contributors
- How many of the 92,471 are false with a finite countermodel, and at what size?
- How many are true with proof chains longer than the current search reaches?
- Are any false only in infinite algebras, needing a confluent rewrite system
  or another infinitary certificate?
- Which method settles the most per hour on a fixed 200 sample? Report the
  measurement, including zeros.
