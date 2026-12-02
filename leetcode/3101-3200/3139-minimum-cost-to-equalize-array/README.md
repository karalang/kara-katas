# 3139. Minimum Cost to Equalize Array

You are given an integer array `nums` and two integers `cost1` and
`cost2`. You are allowed to perform either of the following operations
any number of times: choose an index `i` and increase `nums[i]` by 1 for
a cost of `cost1`; or choose two different indices `i`, `j` and
increase `nums[i]` and `nums[j]` by 1 for a cost of `cost2`. Return the
minimum cost required to make all elements in the array equal, modulo
10^9 + 7.

```
nums = [4, 1],          cost1 = 5, cost2 = 2  ->  15
nums = [2, 3, 3, 3, 5], cost1 = 2, cost2 = 1  ->  6
nums = [3, 5, 3],       cost1 = 1, cost2 = 3  ->  4
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^6`,
`1 <= cost1, cost2 <= 10^6`.

## Approaches

Pick the final value `t`, at least the maximum. Then `n t - sum` single
steps are owed in all, the largest share (`t - min`) by the smallest
element. A pair step serves two different elements, so while that share
is more than all the others together only the others can pair with it,
and otherwise all but one step at most can pair. Pairs pay only when
`cost2 < 2 cost1` and `n > 2`; with `n = 2` a pair only lifts both.

| file | mechanism |
|---|---|
| `equalize.kara` ★ | every `t` from the maximum to twice it priced by a `cost_at` helper, the owed steps kept as `-sum + n t`; past twice the maximum the cost only grows. O(n + max) |
| `equalize_greedy.kara` | the same scan, each target priced the other way round: the pairs are `min(total / 2, total - widest)`, every step left over paid singly, and the owed total carried forward by `n` per target. O(n + max) |
| `equalize_candidates.kara` | while the widest share is more than the rest, the cost is linear in `t` (the pairs grow by `n - 1` and the singles by `2 - n` a step), and from the crossing on it only grows, so the maximum, one above it, and five targets around the crossing, solved for directly, are all that are priced. O(n) |
| `equalize_search.kara` | the crossing found by bisection over `[max, 2 max + 2]` instead, with the owed total and the price as closures, and the maximum, one above it and the targets beside the crossing priced. O(n + log max) |
| `equalize_solution.kara` | a Rust solution as LeetCode's Rust users write it: `i64` copies of the inputs, an early return when pairs never pay, and a loop over every target from the maximum to twice it; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; three
arrays of 100000 values up to 10^6, the constraints' largest, spread
over the top 10^6, 1000 and 10 values, with costs up to 10^6; then 3000
random arrays of 1 to 8 values of 1 to 20 with costs 1 to 10, folded
into a checksum. `equalize.py` mirrors the ★ arm, and its output is
byte-identical.

```
15 6 4
710473162 323388071 742302723
3000 random arrays: checksum 728002625
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the two operations themselves are searched with
Dijkstra's algorithm from the array (a `PriorityQueue` of cost and
array, a `Map` of best costs by encoded array), over arrays whose values
stay at most three times the maximum plus three, and the cheapest array
with all values equal is the answer. It draws 2000 random arrays of 1 to
3 values of 1 to 4 with costs 1 to 5, all before any arm answers.

| | property |
|---|---|
| P1 | the cost is the literal reading's |
| P2 | the array reversed: the same cost |
| P3 | every value raised by 5: the same cost |
| P4 | both costs doubled: twice the cost |
| P5 | no more than raising every value singly to the maximum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, cost sum 5923: checksum
230659858, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same Dijkstra
search with `heapq` and a wider cap of four times the maximum plus four
(so the cap is not what decides), gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential (three to the ★ arm, two each to the
greedy, candidates and solution arms, one to the search arm), each run
under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. The first M10, the solution arm pricing an odd step left over as a pair,
survived the 2000 arrays of at most 3 values. Whether it is equivalent
was not settled (a scan over every target may always find one of the
other parity that costs no more); it was swapped for the M10 listed
below.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the single steps priced as pairs | P1 238, P5 36, P6 238 |
| M2 | ★: only the maximum itself tried as the target | P1 77, P6 77 |
| M3 | ★: pairs used only when cheaper than one single step | P1 162, P6 162 |
| M4 | greedy: the widest share may pair with itself | P1 126, P6 126 |
| M5 | greedy: each higher target owes one step too few | P1 77, P6 77 |
| M6 | candidates: the maximum itself never priced | P1 12, P5 12, P6 12 |
| M7 | candidates: the window set past the crossing | P1 33, P6 33 |
| M8 | search: the targets priced past the crossing | P1 33, P6 33 |
| M9 | solution: the widest share measured from the maximum | P1 126, P6 126 |
| M10 | solution: the single steps priced as pairs | P1 238, P5 36, P6 238 |

## Benchmarks

The bench runs the ★ arm on six arrays of 100000 values, the
constraints' longest, spread over the top 10 to 10^6 of 1 to 10^6, with
`cost2` under twice `cost1` so that every target up to twice the maximum
is priced, all drawn before any is answered, each answered 3 rounds
over, in all five languages. Every implementation prints `6 arrays of
100000 values, 3 rounds: checksum 586073061`.

BENCHTAB

## Verification

All five arms print the same output as `equalize.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 13 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; `nums.len() as
i64` and the `x as i64` in the sum lost their casts (the lengths are
`i64` and an `i32` widens on its own); `|&x|` became `|x|`; `||` became
`or`; `i64::MAX` became `i64.MAX`; and in the glue `Solution::` became
`Solution.` and the `as i64` on the result was dropped. The local
`const MOD`, `1_000_000_007`, the `as i64` copies of the costs and of
the maximum and minimum, and the `as i32` casts were kept as written.
