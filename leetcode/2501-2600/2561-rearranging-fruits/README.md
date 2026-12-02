# 2561. Rearranging Fruits

You have two fruit baskets containing `n` fruits each. You are given two
0-indexed integer arrays `basket1` and `basket2` representing the cost
of fruit in each basket. You want to make both baskets **equal**. To do
so, you can use the following operation as many times as you want:

- Choose two indices `i` and `j`, and swap the `i`th fruit of `basket1`
  with the `j`th fruit of `basket2`.
- The cost of the swap is `min(basket1[i], basket2[j])`.

Two baskets are considered equal if sorting them according to the fruit
cost makes them exactly the same baskets.

Return the minimum cost to make both the baskets equal or `-1` if
impossible.

```
basket1 = [4,2,2,2], basket2 = [1,4,1,2]  ->  1    swap a 2 for a 1
basket1 = [2,3,4,1], basket2 = [3,2,5,1]  ->  -1   one 4 and one 5
```

**Constraints:** `basket1.length == basket2.length`; `1 <=
basket1.length <= 10^5`; `1 <= basket1[i], basket2[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `fruits.kara` ★ | each cost's balance between the baskets in a `Map`; an odd count anywhere is `-1`. Otherwise half of each surplus must move, and sorted, the cheapest half of the moving fruits are the ones the swaps pay for, each at the lesser of its own cost and two swaps through the cheapest fruit of all. O(n log n) |
| `fruits_sorted.kara` | both baskets sorted and walked together run by run of equal cost, each run's difference giving the fruits that move. No map |
| `fruits_naive.kara` | each distinct cost counted in both baskets by a walk over each, and the moving fruits paid for by taking the cheapest left each time. O(n^2) |
| `fruits_rec.kara` | the balance in a `SortedMap`, so the moving fruits come out sorted, and a recursion pairs them from both ends, paying for the front of each pair |
| `fruits_iter.kara` | iterators: the balance a `fold` over both baskets `chain`ed, the evenness an `all`, the moving fruits a `flat_map`, and the bill a `take` and `map` |
| `fruits_solution.kara` | LeetCode's Rust template: a `HashMap` filled through `entry(..).or_insert(0)`, `for &x in &basket1`, `sort_unstable` and `std::cmp::min`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random cases of 1 to 6 fruits a basket costing 1 to 6,
and 20 of 1 to 1000 fruits costing one of 50 amounts to 10^9, three in
four paired (every cost drawn twice and the fruits dealt out) so the
baskets can be made equal, as a total and a checksum. `fruits.py`
mirrors the ★ arm and its output is byte-identical. The mirror was
checked against a cheapest-path search over the swaps, on every pair of
baskets of 1 to 3 fruits costing 1 to 4 (516 pairs) and 1500 random
paired baskets of 4 or 5 fruits costing 1 to 9, and the two agreed on
all of them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written. The
sorted arm wrote Rust's `let (mut i, mut j) = (0, 0)`, which `karac
fix` rewrites to `let mut (i, j) = (0, 0)`.

The template first paid `std::cmp::min(x, 2 * mn) as i64` in `i32`,
which overflows once a cost passes 10^9 / 2 (as it would in Rust), so
it pays in `i64` instead. It wrote `use std::collections::HashMap;`,
`struct Solution;`, `Vec<i32>`, `HashMap<i32, i32>`, `HashMap::new()`,
`for &x in &basket1`, `for (&k, &v) in cnt.iter()`, `Vec::new()`,
`sort_unstable`, `std::cmp::min` and a `Solution::` call. `check`
reports 17 errors and `karac fix` carries the arm in one call,
reporting 24 edits: `HashMap` becomes `Map`, `for &x in &basket1`
becomes `for x in ref basket1`, the `&` patterns go, and
`sort_unstable` becomes `sort`. The entry API, `*cnt.entry(x)
.or_insert(0) += 1`, stands as written. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a cheapest-path search over pairs of baskets (each kept
sorted, packed into one number), every swap of a fruit from one with a
fruit from the other a step costing the cheaper of the two, to the
first pair that is equal, or `-1` when none is reached. It checks 400
random cases of 1 to 4 fruits a basket costing 1 to 5, three in four
paired; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the baskets swapped: the same answer |
| P3 | every cost doubled: twice the answer (`-1` stays `-1`) |
| P4 | a fruit of cost 1 added to each basket: no more, and `-1` stays `-1` |
| P5 | a fruit of cost 100 added to each basket: the same answer |
| P6 | each arm agrees with at least three of the other five |

The first draft's P5 (each basket reversed: the same answer) killed
none of the thirty-one edits, since no arm reads the order of a basket,
so it was replaced.

The differential prints `400 cases, total 137: checksum 482314299,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python search. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the dearer half paid | P1 94, P6 94 |
| M4 | ★: each move one dearer | P1 94, P3 94, P6 94 |
| M7 | sorted: a difference of two refused, an odd one let through | P1 194, P2 21, P6 194 |
| M8 | sorted: twice the cheapest at once | P1 28, P6 28 |
| M9 | sorted: the run of b not counted | P1 296, P2 24, P4 97, P5 57, P6 296 |
| M11 | naive: the first basket counted twice | P1 208, P6 208 |
| M13 | naive: each cost counted at every fruit | P1 118, P4 34, P6 118 |
| M15 | naive: the sum of the counts not tested | P1 6, P2 19, P6 6 |
| M17 | rec: every other pair paid | P1 3, P6 3 |
| M18 | rec: the cheapest taken as 1 | P1 20, P3 76, P6 20 |
| M20 | rec: the second basket counted up | P1 170, P4 145, P5 160, P6 170 |
| M21 | iter: the even check dropped | P1 90, P6 90 |
| M22 | iter: the cheapest the largest | P1 9, P6 9 |
| M23 | iter: the even check on the cheapest only | P1 25, P4 25, P6 25 |
| M26 | solution: an odd count caught only when positive | P1 4, P2 11, P6 4 |
| M28 | solution: each move at most one past the cheapest | P1 4, P3 28, P6 4 |
| M31 | ★: a surplus of one let through | P1 82, P6 82 |

P1 and P6 kill all seventeen, P2 and P4 four each, P3 three and P5
two. The costs run to 5, so the cheapest fruit doubled undercuts a
moving fruit only when that fruit costs 3 or more and the cheapest is
1 or 2; the edits that misread the cheapest fail on few cases.

Ten of the thirty-one first edits were replaced, nine surviving and
one that read an order no backend fixes. Equivalent: the sorted arm's
moving fruits left unsorted (the run walk yields them sorted), the
naive arm's one more swap, the rec arm's middle fruit paid and the
template's half rounded up (the moving fruits always number an even
count). Not equivalent but never seen in the 400 cases: the cheapest
read from the first basket alone, in the ★, sorted and naive arms and
the template (a cheaper fruit only in the second basket must move, so
it is paid at its own cost, and the bills differ only past cost 5),
and the iter arm's each cost moved once (a surplus of 4 needs four of
one cost in one basket). The template's moves left unsorted paid for
the first half of a `Map`'s iteration order, which is random per
process, so the two backends failed different checks. They became M4,
M7, M10, M13, M14, M17, M23, M26, M27 and M28. M10's first replacement,
the cheapest the larger of the two baskets' least, survived too, so
M10 is a second try.

Fourteen are not kept, and none survives. Thirteen fail exactly as
another edit: the dearer half paid, in the naive, rec and iter arms
and the naive arm's every move through the cheapest (M12, M14, M16,
M24, as M2); every moving fruit paid, the whole surplus moved, both
halves of the surplus and one move fewer (M3, M5, M19, M27, alike);
the odd check dropped in the sorted arm and the template (M6, M30, as
M21); no swap through the cheapest (M1, as M22); both baskets counting
up in the iter arm (M25, as M20); and the baskets passed the same
(M29, as M11). The other one (M10) fails in a way of its own and is
left out only because the sorted arm keeps three.

## Verification

Every arm prints the same output as `fruits.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply. The ★ arm
and the template walk a `Map`, but only to collect the moving fruits,
which they sort, so their output does not depend on the iteration
order.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.5 to 1.7 s (the naive arm the slowest) and
the differential 1.4 s; under `karac __mir-llvm-asan` the arms take 0.4
to 0.8 s and the differential 0.8 s.

## Benchmarks

The bench builds 50 pairs of baskets of 20000 fruits once from its own
generator, every cost (one of 2000 amounts to 10^9) drawn twice and the
fruits dealt out, then makes 3 passes. Each pass swaps 500 fruits
between the baskets of every pair, then asks every pair, starting at an
offset the checksum so far picks, and folds each answer plus the pass
into the checksum. The bench uses the ★ arm in all five languages:
Kāra's `Map`, Rust's `HashMap`, a Go `map`, a Python `dict`, and in C an
open-addressing table cleared for each pair. Every implementation
prints `3 passes over 50 pairs of 20000 fruits: checksum 336896551`.

BENCHTAB
