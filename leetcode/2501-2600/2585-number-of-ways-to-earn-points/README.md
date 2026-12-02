# 2585. Number of Ways to Earn Points

There is a test that has `n` types of questions. You are given an
integer `target` and a 0-indexed 2D integer array `types` where
`types[i] = [count_i, marks_i]` says there are `count_i` questions of
the `i`-th type, each worth `marks_i` points. Return the number of ways
you can earn exactly `target` points in the exam, modulo `10^9 + 7`.
Questions of the same type are indistinguishable: solving 1st and 2nd
questions of a type is the same as solving 1st and 3rd.

```
target = 6, types = [[6,1],[3,2],[2,3]]     ->  7
target = 5, types = [[50,1],[50,2],[50,5]]  ->  4
target = 18, types = [[6,1],[3,2],[2,3]]    ->  1
```

**Constraints:** `1 <= target <= 1000`; `n == types.length`,
`1 <= n <= 50`; `1 <= count_i, marks_i <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `ways.kara` ★ | a bounded knapsack over the marks: `ways[t]` counts the ways to score t with the types taken so far, and each type is folded in by walking t downward, adding the ways to score t less 1, 2, ... up to `count` of its questions. O(target * total count) |
| `ways_window.kara` | a sliding window: the new ways to score t are the old ways at t, t - marks, ..., t - count * marks, so along each chain of totals with one remainder modulo `marks` they are a window of count + 1 old values, slid a step at a time. O(target * n) |
| `ways_naive.kara` | the whole table: one row per prefix of the types and one column per total, each cell the sum over every number of the row's type that fits. O(n * target * count) time, O(n * target) space |
| `ways_rec.kara` | recursion with a memo: the ways to score what is left with the types from i on, summed over every number of type i that fits, each (i, left) kept in a `Map`. n deep |
| `ways_iter.kara` | iterators: the types `fold`ed over a row of ways per total, each new row `map`ped from the totals, every total's ways the old ways at t - j * marks for the j that `take_while` they fit, `fold`ed modulo 10^9 + 7 |
| `ways_solution.kara` | LeetCode's Rust template: `i32` target and `Vec<Vec<i32>>` types, a `vec![0i64; t + 1]` row per type over `usize` totals, an inclusive `0..=t` walk, and `const MOD` inside the method; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's three examples and three
more; the two largest cases the constraints allow, 50 types of 50
questions worth 1 to 50 marks and 50 types of 50 one-mark questions,
both for 1000 marks, whose counts pass 10^9 + 7 and are reduced; then
2000 random sets of 1 to 6 types with counts to 5, marks to 10 and
targets to 40, and 20 of 1 to 12 types with counts to 30, marks to 50
and targets to 1000, each set as a total of the answers and a checksum.
The random sets stop at 12 types, short of the constraint's 50, so that
the memoised recursion and the iterator arm finish quickly under the
MIR interpreter. `ways.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every choice of how many
questions of each type to take, on 3000 random sets of 1 to 4 types
with counts to 4, marks to 6 and targets to 30, and the two agreed on
all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `Vec<Vec<i32>>`, `vec![0i64; t + 1]`, `as usize`
casts, `&&`, `struct Solution;` and a `Solution::` call. `check`
reports 4 errors and `karac fix` carries the arm in one call, reporting
14 edits: the generic brackets and `::` path take Kāra's spelling; each
`vec![0i64; t + 1]` becomes `Vec.filled(t + 1, 0)`; the `as usize`
casts become `as i64`; `&&` becomes `and`; the struct gets its braces;
and the adapter's `as i64` widening goes. The `0..=t` range, the
`const MOD` inside the method, its `1_000_000_007` and the closing
`dp[t] as i32` stand as Kāra. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every choice of how many questions of each type to answer,
counted through like the digits of an odometer, and the choices whose
marks add up to the target counted. It checks 400 random sets of 1 to 4
types with counts to 4, marks to 6 and targets to 30, all drawn before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the types in reverse order: the same answer |
| P3 | a type worth more than the target put on: the same answer |
| P4 | every mark and the target doubled: the same answer |
| P5 | one more type of a single 1-mark question: the ways to the target plus the ways to one mark less |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 sets, total 626: checksum 494009913, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against a Python
reading of the statement. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks. No edit touches the modulus: the differential's counts stay far
below it, so such an edit could not be killed there, and the two
largest cases in the harness are where a wrong reduction shows.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the totals walked upward | P1 280, P5 387, P6 280 |
| M5 | ★: each question worth 1 mark | P1 172, P2 4, P4 19, P6 172 |
| M6 | ★: a total of 1 never reached | P1 23, P2 24, P4 23, P5 13, P6 23 |
| M7 | window: the window holding only the newest value | P1 206, P5 126, P6 206 |
| M9 | window: the value leaving the window one step early | P1 228, P2 168, P5 315, P6 228 |
| M11 | window: the window never shrinking | P1 254, P5 387, P6 254 |
| M12 | naive: one question fewer of each type | P1 143, P5 106, P6 143 |
| M15 | naive: the total 0 never carried | P1 111, P2 104, P6 111 |
| M16 | naive: the last type left out | P1 157, P2 104, P3 157, P5 173, P6 157 |
| M19 | rec: the memo stored under the next type | P1 35, P2 38, P3 68, P5 85, P6 35 |
| M20 | rec: every type used at least once | P1 124, P2 105, P5 90, P6 124 |
| M21 | rec: each question worth 1 mark | P1 173, P2 4, P4 19, P5 18, P6 173 |
| M22 | iter: two totals scored with nothing | P1 185, P4 185, P6 185 |
| M24 | iter: a question that lands exactly refused | P1 188, P6 188 |
| M25 | iter: the ways kept as a largest, not a sum | P1 119, P5 128, P6 119 |
| M30 | solution: the row never kept | P1 188, P5 13, P6 188 |
| M31 | solution: count and marks read swapped | P1 196, P3 336, P4 213, P6 196 |

P1 and P6 kill all seventeen, P5 twelve, P2 eight, P4 five and P3
three. P3 catches only edits that misread which types count, and P4
those that tie a total to a question rather than to its marks.

Twenty-nine of the first edits were killed and kept their place. Two
were replaced because they crashed: the window arm's window one
question short (`steps >= count`) read the old row below index 0, and
the iter arm's one mark short (`ways[target - 1]`) did the same when P5
asks for a target of 0. They gave way to M7, a window holding only the
newest value, and M26, count and marks read swapped. No kept or
replacing edit crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Thirteen fail exactly as a
kept edit: one question fewer of each type in the ★, iter and template
arms (M2, M23, M27, as M12); the ★ arm's count of questions ignored
(M3, as M11); two ways to score nothing in the ★ arm, the chain from 0
skipped in the window arm, a question landing exactly refused and the
row read from the type itself in the naive arm, no ways to score
nothing in the rec arm, and no way to score nothing and the target left
out of the walk in the template (M4, M8, M13, M14, M17, M28, M29, as
M24); the window arm's new row never kept (M10, as M30); and the iter
arm's count and marks read swapped (M26, as M31). One fails alone: the
rec arm counting running out of types as a way (M18), which fails P1
and P6 on all 400 sets.

## Verification

Every arm prints the same output as `ways.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 3.1 s, except the rec arm at 5.9 s and
the iter arm at 7.2 s, and the differential 2.3 s; under `karac
__mir-llvm-asan` (compile included) the arms take 0.5 to 1.4 s, except
the iter arm at 3.2 s, and the differential 1.2 s.

## Benchmarks

The bench builds 4 sets of 50 types with counts and marks from 1 to 50
once from its own generator, then makes 10 passes. Each pass sets one
type of every set (picked by the generator) to a new one, then asks
every set for a target from 500 to 1000, starting at an offset the
checksum so far picks, and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages, each with a
fresh row of 1001 counts per call. Every implementation prints `10
passes over 4 sets of 50 types, targets to 1000: checksum 364663060`.

BENCHTAB
