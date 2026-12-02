# 2554. Maximum Number of Integers to Choose From a Range I

You are given an integer array `banned` and two integers `n` and
`maxSum`. You are choosing some number of integers following the below
rules:

- The chosen integers have to be in the range `[1, n]`.
- Each integer can be chosen **at most once**.
- The chosen integers should not be in the array `banned`.
- The sum of the chosen integers should not exceed `maxSum`.

Return the **maximum** number of integers you can choose following the
mentioned rules.

```
banned = [1,6,5],           n = 5, maxSum = 6   ->  2    2 and 4
banned = [1,2,3,4,5,6,7],   n = 8, maxSum = 1   ->  0
banned = [11],              n = 7, maxSum = 50  ->  7    1 to 7, sum 28
```

**Constraints:** `1 <= banned.length <= 10^4`; `1 <= banned[i], n <=
10^4`; `1 <= maxSum <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `choose.kara` ★ | to fit the most integers, take the smallest: a chosen set can swap any member for a smaller unchosen allowed one and stay under `maxSum`. So walk 1 to `n`, skip the banned (a `Set`), and stop at the first that would pass `maxSum`. O(n + b) |
| `choose_sorted.kara` | the banned values sorted and deduplicated, and a pointer into them walked alongside 1 to `n`. O(n + b log b) |
| `choose_naive.kara` | the statement as written: each integer from 1 to `n` tested against the whole banned list with `contains`, taken while the sum allows. O(n b) |
| `choose_rec.kara` | recursion: from `i` with `left` to spend, a banned `i` passed over and an allowed one taken while it fits, over a `Vec[bool]` of the banned. As deep as `n` |
| `choose_iter.kara` | iterators: the allowed integers `filter`ed from `1..=n`, their running sums from `scan`, and those within `maxSum` counted with `take_while` |
| `choose_solution.kara` | LeetCode's Rust template: `i32`s, a `HashSet` of the banned, and the walk with the sum in `i64`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more; then 2000 random cases with `n` to 20 and 20 with `n` to 1000,
each with 1 to `n + 1` banned values up to `n + 5` (some repeated, some
past `n`) and a `maxSum` to `n^2`, or to 10^9 for every fourth, as a
total and a checksum. `choose.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every subset of the
allowed integers, on every `n` to 9 with every banned subset of 1 to
`n` and every `maxSum` to `n(n + 1)/2 + 1` (38908 cases), and the two
agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written. The
naive arm was first written to rescan from 1 for each choice, which
took `n` rounds of `n` tests against the list: too slow for the
harness under the interpreter, so it now makes one pass, as the
statement reads.

The template wrote `use std::collections::HashSet;`, `struct
Solution;`, `Vec<i32>`, `HashSet<i32>`, `banned.contains(&i)` and a
`Solution::max_count` call. `check` reports those 6 errors and `karac
fix` carries the arm in one call, reporting 14 edits: past the six,
`HashSet` becomes `Set`, the `banned` parameter becomes `own` (its
`into_iter()` consumes it), and the `as i64` widenings are dropped, the
`i32`s widening on their own into the `i64` sum, as is the adapter's.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of integers from 1 to `n` as a bitmask, kept when
it holds no banned value and sums to at most `maxSum`, and the largest
one's size. It checks 400 random cases with `n` from 1 to 10, banned
values up to `n + 3` (some repeated), and a `maxSum` to `n^2`, or to
10^9 for every fourth; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the banned list reversed: the same answer |
| P3 | `n + 1`, `n + 2` and `n + 3` banned as well: the same answer |
| P4 | `maxSum` one below the sum of the first `answer` allowed integers: one fewer |
| P5 | `maxSum` cut to that sum: the same answer |
| P6 | each arm agrees with at least three of the other five |

P4 and P5 pin the answer's edge from both sides: the first `answer`
allowed integers fit exactly at their sum, and one less drops one.
The first draft's P4 (`maxSum` raised by `n`: no fewer) killed none of
the thirty-one edits, since every edit left the count rising with
`maxSum`, so it was replaced.

The differential prints `400 cases, total 1246: checksum 140340111,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the sum may reach one past | P1 21, P4 378, P6 21 |
| M3 | ★: the walk to n - 1 | P1 200, P6 200 |
| M5 | ★: the walk from 2 | P1 237, P5 201, P6 237 |
| M6 | sorted: the banned list reversed after sorting | P1 255, P3 59, P4 180, P5 234, P6 255 |
| M9 | sorted: the sum doubled | P1 97, P4 81, P5 271, P6 97 |
| M10 | sorted: the banned one above i | P1 228, P3 107, P4 117, P5 256, P6 228 |
| M11 | naive: the banned taken, the allowed skipped | P1 325, P4 145, P5 230, P6 325 |
| M12 | naive: a misfit ends with it counted | P1 78, P4 378, P5 34, P6 78 |
| M13 | naive: the sum tests i alone | P1 61, P4 295, P5 8, P6 61 |
| M17 | rec: a banned i taken | P1 227, P4 123, P5 204, P6 227 |
| M18 | rec: each banned value marked one below | P1 138, P4 32, P5 280, P6 138 |
| M19 | rec: the budget not spent | P1 40, P4 246, P5 13, P6 40 |
| M22 | iter: the sums past maxSum counted | P1 69, P4 328, P5 24, P6 69 |
| M23 | iter: the filter dropped | P1 285, P4 209, P5 261, P6 285 |
| M25 | iter: the count of every allowed integer | P1 78, P4 378, P6 78 |
| M26 | solution: the set from the first half | P1 224, P2 137, P3 175, P4 124, P5 205, P6 224 |
| M30 | solution: the count doubled past 3 | P1 151, P4 65, P5 12, P6 151 |

P1 and P6 kill all seventeen, P4 fifteen, P5 fourteen, P3 three and P2
one: only the template's set built from the first half of the list
reads the list's order.

Two of the thirty-one first edits were replaced, each equivalent and
surviving: the ★ arm's misfit skipped rather than ending the walk
(every later integer is larger, so it misfits too) and the template's
`maxSum` cut to 16 bits (a `maxSum` past 2^16 is past every sum the
cases reach either way). They became M1 and M29.

Fourteen are not kept, and none survives. Ten fail exactly as another
edit: the ★ arm's banned value taken past `n`, the sorted arm's pointer
past an equal value and the iter arm's filter dropped (M4, M7, M23)
alike; the ★ arm's walk to `n - 1` and the template's `n` read as `n -
1` (M3, M28); the sorted arm's count without its sum check and the
naive arm's misfit counted (M8, M12); the naive arm's sum testing `i`
alone and the iter arm's running sum not kept (M13, M21); the naive
arm's sum from 1, the rec arm's `i` equal to `left` refused and the
template's sum equal to `maxSum` refused (M15, M16, M27); and the iter
arm's walk from 0 and the template's (M24, M31). The other four (M1,
M14, M20, M29) fail in ways of their own and are left out only because
each arm keeps three and the template two.

## Verification

Every arm prints the same output as `choose.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.6 s and the differential 0.9 s; under
`karac __mir-llvm-asan` the arms take 0.4 to 0.6 s.

## Benchmarks

The bench builds 200 cases of 5000 banned values to 10^4 once from its
own generator, each asked with `n = 10^4`, then makes 5 passes. Each
pass asks every case, starting at an offset the checksum so far picks,
with a `maxSum` the pass sets (10^6, then 10^7 more each pass), and
folds each answer plus the pass into the checksum. The bench uses the ★
arm in all five languages: Kāra's `Set`, a small open-addressing table
in C, Rust's `HashSet`, a Go `map` and a Python `set`. Every
implementation prints `5 passes over 200 cases with n = 10000:
checksum 67614164`.

BENCHTAB
