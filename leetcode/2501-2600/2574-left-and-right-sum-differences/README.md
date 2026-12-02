# 2574. Left and Right Sum Differences

Given a 0-indexed integer array `nums` of size `n`, return the array
`answer` of size `n` where `answer[i] = |leftSum[i] - rightSum[i]|`:
`leftSum[i]` is the sum of the numbers left of index `i` (0 when there
are none) and `rightSum[i]` the sum of the numbers right of it (0 when
there are none).

```
nums = [10,4,8,3]  ->  [15,1,11,22]   left sums [0,10,14,22], right sums [15,11,3,0]
nums = [1]         ->  [0]
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= nums[i] <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `diff.kara` ★ | one pass with the sum to the left kept as it goes; the sum to the right is the whole sum less the left sum and the number itself. O(n) |
| `diff_prefix.kara` | prefix sums: the sums before each place from the front and after each place from the back, two arrays, then their differences. O(n) |
| `diff_naive.kara` | the statement as written: for each place, the numbers before it summed and the numbers after it summed afresh. O(n^2) |
| `diff_rec.kara` | recursion: walk forward carrying the sum to the left, and hand back the sum from each place to the end, so the sum to the right is known on the way back. O(n), n deep |
| `diff_iter.kara` | iterators: the sums to the left by a `scan`, the sums to the right by a `scan` over the numbers `rev`ersed, then the two `zip`ped. O(n) |
| `diff_solution.kara` | LeetCode's Rust template: `nums.iter().sum::<i32>()`, a running `left` over `for &x in nums.iter()`, and `(left - right).abs()` pushed into a `Vec::with_capacity(nums.len())`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more, then 2000 random arrays of 1 to 12 numbers to 100 and 20 of 1 to
1000 numbers to 10^5, each set as a total of the differences and a
checksum. `diff.py` mirrors the ★ arm and its output is byte-identical.
The mirror was checked against the statement read literally (each
place's numbers before and after summed by slicing) on 20000 random
arrays of 1 to 12 numbers to 100, and the two agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `struct Solution;`, `Vec<i32>` twice, a `sum`
turbofish, `Vec::with_capacity`, `for &x in` and a `Solution::` call.
`check` reports 7 errors and `karac fix` carries the arm in one call,
reporting 12 edits: the turbofish goes and the binding is annotated
`let total: i32`, `left` and `ans` are annotated `i32` and `Vec[i32]`
as well, the `&` pattern goes, `struct Solution {}` gets its braces,
and the paths are written with `.`. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each index, every index of the array looked at, those
before it added into its left sum and those after it into its right
sum. It checks 400 random arrays of 1 to 10 numbers from 1 to 20, all
drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array reversed: the answer reversed |
| P3 | every number doubled: every difference doubled |
| P4 | the first and last differences: the sum less the first number and the sum less the last |
| P5 | every difference has the parity of the sum less its number |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 89707: checksum 622536565,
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
| M3 | ★: the difference not made absolute | P1 353, P2 353, P4 353, P6 353 |
| M5 | ★: the total missing the first number | P1 400, P2 353, P4 400, P5 208, P6 400 |
| M6 | ★: the difference capped at 20 | P1 312, P3 342, P4 312, P5 289, P6 312 |
| M7 | prefix: the right sums stopping at index 1 | P1 353, P2 353, P4 353, P5 185, P6 353 |
| M8 | prefix: a left sum taking its own number | P1 352, P2 351, P4 338, P5 329, P6 352 |
| M10 | prefix: an odd difference rounded down to even | P1 337, P3 337, P4 269, P5 337, P6 337 |
| M14 | naive: the right loop one short | P1 353, P2 353, P4 353, P5 166, P6 353 |
| M15 | naive: the left loop from index 1 | P1 353, P2 353, P4 353, P5 179, P6 353 |
| M16 | naive: every difference one high | P1 400, P3 400, P4 400, P5 400, P6 400 |
| M17 | rec: the right sum past the end 1 | P1 400, P2 353, P3 400, P4 400, P5 400, P6 400 |
| M18 | rec: the right sum not taking the number | P1 353, P2 353, P4 353, P5 327, P6 353 |
| M20 | rec: the last index skipped | P1 353, P2 327, P4 353, P5 258, P6 353 |
| M22 | iter: the left sums inclusive | P1 400, P2 353, P4 400, P5 368, P6 400 |
| M23 | iter: the right sums left backward | P1 353, P2 351, P4 353, P5 288, P6 353 |
| M25 | iter: the two sums added | P1 327, P6 327 |
| M28 | solution: the left sum counting numbers | P1 352, P2 352, P3 353, P4 352, P6 352 |
| M29 | solution: the last number left out of the total | P1 400, P2 353, P4 400, P5 195, P6 400 |

P1 and P6 kill all seventeen, P4 sixteen, P5 fourteen, P2 thirteen and
P3 five.

All thirty-one first edits were killed, so none was replaced. None
crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Thirteen fail exactly as a
kept edit: the ★ arm's left sum taking the number and right sum keeping
it, the naive arm's left loop taking the number and right loop from it,
the iter arm's right sums inclusive and the template's right sum
keeping the number (M1, M2, M12, M13, M24, M27, as M22); the prefix
arm's right sum taking its own number (M9, as M8); its left sums from
index 2 (M11, as M15); the rec arm's left sum never grown and taking
each number twice (M19, M21, as M18); the iter arm's left sums started
at 1 (M26, as M17); the template's first difference zero (M30, as M7);
and its right minus left not made absolute (M31, as M3). The ★ arm's
left sum only the number before (M4) fails its own way, and is left out
because the ★ arm already has three.

## Verification

Every arm prints the same output as `diff.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.6 s, except the naive arm at 2.4 s,
and the differential 0.6 s; under `karac __mir-llvm-asan` (compile
included) every arm and the differential take 0.4 to 0.7 s.

## Benchmarks

The bench builds 100 arrays of 2000 numbers from 1 to 30000 once from
its own generator, then makes 300 passes. Each pass sets one number of
every array (picked by the generator) to a new one, then asks every
array, starting at an offset the checksum so far picks, and folds the
sum of each answer plus the pass into the checksum. The bench uses the
★ arm in all five languages; the C mirror allocates a fresh answer
array per call, as the others do. Every implementation prints `300
passes over 100 arrays of 2000 numbers: checksum 80450409`.

BENCHTAB
