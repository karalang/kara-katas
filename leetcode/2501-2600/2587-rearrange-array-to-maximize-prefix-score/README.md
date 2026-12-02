# 2587. Rearrange Array to Maximize Prefix Score

You are given a 0-indexed integer array `nums`. You can rearrange its
elements into any order, the given order included. Let `prefix` be the
array of prefix sums of `nums` after the rearranging: `prefix[i]` is the
sum of the elements from 0 to `i`. The score of `nums` is the number of
positive integers in `prefix`. Return the largest score you can reach.

```
nums = [2,-1,0,1,-3,3,-3]  ->  6    (as [2,3,1,-1,-3,0,-3]: 2,5,6,5,2,2,-1)
nums = [-2,-3,0]           ->  0
```

**Constraints:** `1 <= nums.length <= 10^5`; `-10^6 <= nums[i] <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `prefix.kara` ★ | a copy sorted from largest with `sort_by(\|a, b\| b.cmp(a))`, added up, and counted until the sum stops being positive. Falling order makes every prefix sum as large as a prefix of that length can be. O(n log n) |
| `prefix_greedy.kara` | no full sort: every positive number and zero counted first, since none of them can lower the sum, and only the negatives sorted and `pop`ped nearest to 0 first, each kept while the sum it leaves is still positive. O(n + m log m) for m negatives |
| `prefix_naive.kara` | the largest number left found and taken out with `swap_remove` again and again, a selection sort done one step at a time, until the sum stops being positive. O(n^2) |
| `prefix_rec.kara` | recursion over the numbers sorted from largest: each call adds the next number to the sum it is handed and, while the sum stays positive, counts one and goes on. n deep |
| `prefix_iter.kara` | iterators: the numbers sorted and walked from the top with `rev`, the running sums made by `scan`, and those still positive counted with `take_while` and `count` |
| `prefix_solution.kara` | LeetCode's Rust template: a `mut nums: Vec<i32>` parameter sorted from largest with `sort_unstable_by`, the sum kept in an `i64` because 10^5 values of 10^6 overflow an `i32`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and four
more (a lone positive, a lone zero, a pair that cancels, zeros after a
positive), then 2200 values of 10^6 followed by 2200 of -10^6, whose
prefix sum passes 2^31 on the way up, then 2000 random arrays of 1 to
12 values from -10 to 10 and 20 of 1 to 300 values from -10^6 to 10^6,
each as a total of the answers and a checksum. `prefix.py` mirrors the
★ arm and its output is byte-identical. The mirror was checked against
a brute force that tries every order of the numbers, on 2000 random
arrays of 1 to 7 values from -6 to 6, and the two agreed on all of them.

## Check and fix

`check` flagged one of the five Kāra arms as first written. The iter
arm wrote its `scan` the Rust way, `*sum += x; Some(*sum)`, adding into
the state through the reference the closure is handed. `karac fix`
carried it in one call, rewriting the closure to Kāra's `scan`, which
takes the state by value and returns the next state with the item:
`let sum = sum + x; Some((sum, sum))`. The ★, greedy, naive and rec
arms were clean. A second call finds nothing on any of them.

The template wrote `mut nums: Vec<i32>`, `sort_unstable_by`, `for &x in
&nums`, `s += x as i64`, `struct Solution;` and a `Solution::` call.
`check` reports 6 errors and `karac fix` carries the arm in one call,
reporting 11 edits: the `mut` parameter becomes `nums: own Vec[i32]`
with a `let mut nums = nums;` rebinding at the top of the body;
`sort_unstable_by` becomes `sort_by`; the `&x` pattern over `&nums`
becomes `for x in ref nums`; the `as i64` on `x`, which widens with no
cast in Kāra, goes; the generic brackets and the `::` path take Kāra's
spelling; the struct gets its braces; and the adapter's `as i64` goes.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every order of the numbers made, one after another by the
next-permutation step from the sorted order, each order's positive
prefix sums counted, and the largest count kept. It checks 400 random
arrays of 1 to 6 numbers from -5 to 5, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answer |
| P3 | a 0 put on: one more when the answer was above 0, else 0 |
| P4 | every number doubled: the same answer |
| P5 | a number larger than all the others' sizes together put on: every prefix counts |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 946: checksum 313931413,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: the numbers left in their order | P1 174, P2 187, P3 65, P5 289, P6 174 |
| M5 | ★: each number added by its size | P1 196, P3 53, P6 196 |
| M6 | ★: a sum of 1 not counted | P1 86, P4 86, P5 83, P6 86 |
| M8 | greedy: the negatives not sorted | P1 32, P2 39, P6 32 |
| M9 | greedy: a negative bringing the sum to 0 kept | P1 52, P6 52 |
| M10 | greedy: a kept negative not taken off the sum | P1 54, P6 54 |
| M12 | naive: the smallest taken out each time | P1 259, P3 58, P5 342, P6 259 |
| M13 | naive: the second number never the largest | P1 109, P2 139, P5 38, P6 109 |
| M15 | naive: the first number left taken | P1 170, P2 172, P5 224, P6 170 |
| M19 | rec: the sum not carried | P1 156, P3 134, P5 279, P6 156 |
| M20 | rec: the last number never counted | P1 174, P3 35, P5 400, P6 174 |
| M21 | rec: the largest number skipped | P1 317, P5 400, P6 317 |
| M23 | iter: a sum of 0 counted | P1 82, P3 53, P6 82 |
| M25 | iter: each number taken one short | P1 175, P3 78, P4 126, P5 128, P6 175 |
| M26 | iter: the number handed on for the sum | P1 210, P3 317, P5 342, P6 210 |
| M29 | solution: each prefix counted twice | P1 317, P3 317, P5 400, P6 317 |
| M31 | solution: the answer starting at 1 | P1 400, P3 83, P5 400, P6 400 |

P1 and P6 kill all seventeen, P5 twelve, P3 ten, P2 four and P4 two.
P4 is the narrowest: doubling every number keeps the sign of every
prefix sum, so it sees only an edit that adds or takes a fixed amount,
a sum of 1 not counted (M6) or each number taken one short (M25).

Two first edits were replaced. The iter arm's each number taken for
the sum, `let sum = x;`, does not compile: `x` is the reference the
walk hands out, so the closure would return `Option[(ref i64, ref
i64)]` where the state is an `i64`, and `check` says so. Its first
replacement, each number counted twice, survived as an equivalent
mutant, since doubling keeps every sum's sign (the same reason P4 is
narrow); the second, each number taken one short (M25), is kept. The
template's sum starting at 1 failed exactly as a sum of 0 counted (M23)
and gave way to M29, each prefix counted twice. None of the edits that
ran crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Twelve fail exactly as a kept
edit, since the same slip in the order or the stopping test fails alike
in every arm: the numbers taken from smallest in the ★, rec, iter and
template arms (M1, M18, M22, M27, as M12); a sum of 0 counted or the
sum starting at 1 in the ★, naive, rec, iter and template arms (M2, M4,
M14, M17, M24, M28, as M23); the rec arm's last number never counted
and the naive arm's last number never taken (M16, as M20); and the
template's each number taken for the sum (M30, as M26). Two fail alone
and are left out only for the three-per-arm limit: the greedy arm's no
positives not caught (M7) and the most negative tried first (M11).

## Verification

Every arm prints the same output as `prefix.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 s, the naive arm 2.0 s, and the
differential 0.6 s; under `karac __mir-llvm-asan` (compile included)
the arms take 0.4 to 0.6 s and the differential 0.7 s.

## Benchmarks

The bench builds 4 arrays of 100000 values from -10^6 to 10^6 once from
its own generator, leaning 2000 below the middle so the count stops
before the end, then makes 30 passes. Each pass sets one value of every
array (picked by the generator) to a new one, then asks every array,
starting at an offset the checksum so far picks, and folds each score
plus the pass into the checksum. Every ask sorts a fresh copy, so the
bench measures the sort. The bench uses the ★ arm in all five
languages: Rust's `sort_by`, C's `qsort` with a falling comparator,
Go's `sort.Slice`, and Python's `sorted(reverse=True)`. Every
implementation prints `30 passes over 4 arrays of 100000 values:
checksum 485420932`, under both a `KARAC_AUTO_PAR=0` build and a
default one.

BENCHTAB
