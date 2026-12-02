# 2547. Minimum Cost to Split an Array

You are given an integer array `nums` and an integer `k`.

Split the array into some number of non-empty subarrays. The **cost** of
a split is the sum of the **importance value** of each subarray in the
split.

Let `trimmed(subarray)` be the version of the subarray where all numbers
which appear only once are removed. The **importance value** of a
subarray is `k + trimmed(subarray).length`.

Return the minimum possible cost of a split of `nums`.

```
nums = [1,2,1,2,1,3,3], k = 2  ->  8    [1,2], [1,2,1,3,3]: (2 + 0) + (2 + 4)
nums = [1,2,1,2,1],     k = 2  ->  6    [1,2], [1,2,1]: (2 + 0) + (2 + 2)
nums = [1,2,1,2,1],     k = 5  ->  10   [1,2,1,2,1]: 5 + 5
```

**Constraints:** `1 <= nums.length <= 1000`; `0 <= nums[i] < nums.length`;
`1 <= k <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `cost.kara` ★ | `best[i]` is the least cost of the first `i` values; the last subarray ends at `i - 1` and is grown leftwards one value at a time, its trimmed length kept as it grows: a value's second copy brings itself and its first, each later copy only itself. O(n^2) time, O(n) space |
| `cost_once.kara` | forwards, by singles: from each start the subarray is grown rightwards with a count of the values it holds exactly once, its trimmed length its length less that count, and each end's best cost lowered from the start's. O(n^2) |
| `cost_naive.kara` | the statement as written: every subarray trimmed afresh, by a `Map` of its counts and a `filter` keeping the values seen more than once, and each prefix's best cost the `min` over where its last subarray starts. O(n^3) |
| `cost_rec.kara` | recursion with a memo: the cheapest split from `start` on is the least, over where the first subarray ends, of `k`, its trimmed length and the cheapest split after it. As deep as the array is long |
| `cost_iter.kara` | iterators: the best costs built by a `fold` over the ends, each end's by an inner `fold` over the starts from right to left that carries the counts, the trimmed length and the least cost so far |
| `cost_solution.kara` | LeetCode's Rust template: `i32`s in and out, a forward `dp` in `i64` lowered from each start as the subarray grows; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's three examples and five
more (one value, two equal values at a small and a larger `k`, distinct
values and one value repeated at `k = 10^9`); then 2000 random arrays of
1 to 8 values and 20 of 1 to 200, each value below the array's length,
every fifth with a `k` to 10^9 and the rest with a `k` from 1 to 6, as a
total and a checksum. `cost.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every way to cut the
array, each subarray trimmed by its counts, on every array of 1 to 6
values below its length with each `k` of 1, 2, 3, 5 and 100 (250345
cases), and the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the five Kāra arms as first written.
The iter arm wrote Rust's `|mut best, end|` and `|(mut seen, trimmed,
least), start|`; `check` reports that Kāra has no `mut` in a pattern, and
`karac fix` drops each `mut` and rebinds the parameter in the closure's
body (`let mut best = best;`), 4 edits.

The template wrote `struct Solution;`, `Vec<i32>`, `i64::MAX` and a
`Solution::min_cost` call. `check` reports those 4 errors and `karac
fix` carries the arm in one call, reporting 9 edits: past the four, each
`vec![x; n]` becomes `Vec.filled(n, x)`, the `0i64` suffix is dropped and
so is the adapter's `as i64`, since the `i32` widens on its own. The
`as usize` index casts stand as written. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way to cut the array (a bit per gap), each subarray
trimmed of the values it holds only once by counting each value across
it. It checks 300 random arrays of 1 to 7 values below their length with
a `k` from 1 to 6, 50 of one value repeated, and 50 with a `k` to
10^9; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array reversed: the same answer |
| P3 | `k` one more: more by at least 1 and at most the array's length |
| P4 | each value `v` relabelled `n - 1 - v`: the same answer |
| P5 | the array written twice: at least the answer and at most twice it |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 19909540138: checksum
391395203, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were
checked against a Python reading of the statement. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: a third copy not counted | P1 87, P6 87 |
| M3 | ★: k left out | P1 400, P3 400, P6 400 |
| M5 | ★: the counts kept across ends | P1 273, P2 147, P5 39, P6 273 |
| M6 | once: singles never lost | P1 184, P6 184 |
| M7 | once: the trimmed length one short | P1 400, P6 400 |
| M8 | once: the trimmed length the singles | P1 361, P5 312, P6 361 |
| M12 | naive: the values seen thrice kept | P1 243, P6 243 |
| M14 | naive: the last subarray from the first value | P1 49, P5 124, P6 49 |
| M15 | naive: the distinct values kept | P1 340, P6 340 |
| M16 | rec: the memo written one more | P1 33, P2 15, P5 55, P6 33 |
| M17 | rec: the end adds k | P1 400, P3 73, P6 400 |
| M19 | rec: the next start skips a value | P1 204, P2 127, P6 204 |
| M22 | iter: a later copy brings none | P1 89, P6 89 |
| M23 | iter: the least from the latest start | P1 319, P6 319 |
| M25 | iter: the counts shared by value parity | P1 229, P2 169, P4 202, P6 229 |
| M27 | solution: k doubled | P1 400, P3 68, P6 400 |
| M30 | solution: the answer cut to 16 bits | P1 50, P6 50 |

P1 and P6 kill all seventeen, P2 and P5 four each, P3 three and P4 one.
The properties are weak here: an arm that trims wrongly usually trims
the reversed, relabelled and doubled arrays wrongly in the same way, so
P2, P4 and P5 hold for it. They catch an edit that breaks a symmetry:
the counts kept across ends or shared by value parity, a value skipped,
the memo off by one. P3 sees only an edit to how `k` is charged.

Four of the thirty-one first edits were replaced. Two crashed with an
integer overflow under both backends, the ★ arm's first start skipped
and the once arm's last end skipped, each leaving `i64.MAX` in a sum;
and two were equivalent and survived, a once-arm cap on the start's cost
that no reachable cost exceeds and the rec arm's memo never read, which
changes only the time. They became the ★ arm's value never counted twice
(M4), the once arm's third copy counted single again and singles
counted from 1 (M9, M10), and the rec arm's memo written one more
(M16).

Fourteen are not kept, and none survives. Eight fail exactly as another
edit: M26 (the template's `dp` starting at `k`) as M17, M29 (the
template's inner loop from 0) as M14, M10 and M21 (each one more on
every case) as M7, and M9 as M22, all kept; and M1 and M18 (a second
copy bringing only itself, in the ★ and rec arms), M11 and M13 (the
naive arm's every value kept, each count one more) and M4 and M24 in
pairs. The other three (M20, M28, M31) fail in ways of their own and are
left out only because each arm keeps three and the template two.

## Verification

Every arm prints the same output as `cost.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.5 to 0.7 s, the naive arm 24.7 s (O(n^3) with
a `Map` per subarray) and the differential 1.4 s; under `karac
__mir-llvm-asan` the arms take 0.5 to 0.6 s, the naive arm 3.8 s.

## Benchmarks

The bench builds 20 arrays of 1000 values below 200 once from its own
generator, then makes 10 passes. Each pass asks every array, starting at
an offset the checksum so far picks, with `k` set by the pass (1, 4, 7,
...), and folds each answer plus the pass into the checksum. The bench
uses the ★ arm in all five languages. Every implementation prints `10
passes over 20 arrays of 1000 values: checksum 23214227`.

BENCHTAB
