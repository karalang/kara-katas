# 2537. Count the Number of Good Subarrays

Given an integer array `nums` and an integer `k`, return the number of
**good** subarrays of `nums`.

A subarray `arr` is **good** if there are **at least** `k` pairs of
indices `(i, j)` such that `i < j` and `arr[i] == arr[j]`.

A **subarray** is a contiguous **non-empty** sequence of elements within
an array.

```
nums = [1,1,1,1,1], k = 10        ->  1
nums = [3,1,4,3,2,2,4], k = 2     ->  4
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i], k <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `good.kara` ★ | a sliding window over a `Map` of counts: each value let in at the right adds as many pairs as the window already holds of it, the left end moves on while the window holds at least `k` pairs, and every start before the left end makes a good subarray with this right end. O(n) |
| `good_left.kara` | the window from the left: for each start, the right end moves on until the window holds `k` pairs, every end from there to the last is good, and the start leaves with its pairs. O(n) |
| `good_naive.kara` | every start, the end moved on with the pairs counted as it goes, and the first end that reaches `k` counted with every end after it. O(n^2) |
| `good_rec.kara` | recursion: the ★ arm's window, each value let in one call, the left end's moves a recursion of their own; at most n deep, in tail position |
| `good_iter.kara` | iterators: the values renamed to dense ids (`sort`, `dedup`, `binary_search`) so the counts are a `Vec`; the window a `fold` over the ids, its left end moved by a `take_while` over the ids leaving it, which counts them out as it goes |
| `good_solution.kara` | LeetCode's Rust template: a `Vec<i32>` and an `i32` in, `i64` out; the ★ arm's window over a `HashMap` with `entry(..).or_insert(0)` and `get_mut`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and six
more, among them six equal values with `k` = 1 (15) and `k` = 10^9,
the constraint's top (0); then 2000 random arrays of 1 to 12 values from
the first 1 to 3 with `k` to 6, and 20 of 1 to 1500 values from the
first 1 to 40 with `k` to 3000, as a total and a checksum. `good.py`
mirrors the ★ arm and its output is byte-identical, and the mirror was
checked on 3000 random arrays of 1 to 10 values from the first 1 to 4
with `k` to 8 against a reading of the statement that counts every
pair of every subarray, and the two agreed on every case. The harness
stays at 1500 values so that the naive arm runs in under six seconds
under `karac __mir-run`; the bench takes arrays of 10^5.

## Check and fix

`check` reported nothing on the ★, left, naive and iter arms as first
written. The iter arm's two closures write the window's counts and its
left end, which they capture, and the `take_while` closure's `return
false` ends the window's moves; `check` took both as written.

The rec arm read a value's count as the ★ arm does, `let c =
counts.get(x).unwrap_or(0);`, and then wrote `counts[x] = c + 1` and
passed `pairs + c` on. Here `c` is used after the write, and `get` lends
the count (a `0` in a `ref` slot is a constant, core-semantics.md §5.3),
so `check` refused the write as a mutable borrow of `counts` while `c`
holds one (E0516). Its machine fix copies the count where it is read,
`let c = *counts.get(x).unwrap_or(0);`, and `karac fix` carries the arm
in one call; a second finds nothing. The ★ arm uses `c` only before its
write, and needs no copy.

The template wrote `use std::collections::HashMap;`, `struct Solution;`,
`Vec<i32>` twice, `HashMap<i32, i64>`, `HashMap::new()`, a `&nums[left]`
argument and a `Solution::count_good` call. `check` reports those 8
errors and `karac fix` carries it in one call, reporting 13 edits, among
them `Map` for `HashMap` with the `use` line deleted; the `entry(..)
.or_insert(0)` and `get_mut(..).unwrap()` writes through `*c` and `*d`
stand as written. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every subarray, and every pair of its indices compared. It
checks 300 random arrays of 1 to 10 values from the first 1 to 4 with
`k` to 8, 50 more with `k` the whole array's pairs or one more, and 50
arrays of one value with the same `k`; all are drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | `k` the whole array's pairs: at least the whole array is good; one more: none is |
| P3 | the array reversed: the same answer |
| P4 | a value the array does not hold appended: as many more as the array has good suffixes |
| P5 | a value the array does not hold put in front: as many more as it has good prefixes |
| P6 | each arm agrees with at least three of the other five |

The good prefixes and suffixes are counted in the harness by the
literal reading. The differential prints `400 cases, 1842 good
subarrays: checksum 438584802, 14400 checks over 6 arms: 0 failures`
under every lane in Verification; the total and checksum of the literal
answers were checked against a Python reading of the statement. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm and five to
each of the others, each run under both `karac __mir-llvm-run` and
`karac __mir-run`. Seventeen are kept, three to each Kāra arm and two to
the Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the window shrunk only while the pairs exceed `k` | P1 162, P2 339, P4 136, P5 141, P6 162 |
| M5 | ★: the window shrunk at most once a value | P1 70, P3 76, P4 10, P5 229, P6 70 |
| M6 | ★: only the last window's starts counted | P1 144, P3 71, P4 229, P5 144, P6 144 |
| M8 | left: the window grown while the pairs reach `k` | P1 93, P3 56, P4 136, P5 79, P6 93 |
| M10 | left: the leaving start takes one pair too many | P1 118, P3 64, P4 112, P6 118 |
| M11 | left: the good ends counted from the start | P1 229, P3 71, P5 229, P6 229 |
| M12 | naive: every later end counted but the last | P1 229, P2 312, P3 71, P5 229, P6 229 |
| M14 | naive: a value's pairs counted after it is let in | P1 332, P2 400, P4 350, P5 350, P6 332 |
| M15 | naive: the counts kept from one start to the next | P1 318, P2 354, P3 96, P4 337, P5 347, P6 318 |
| M18 | rec: one good start fewer each value | P1 229, P2 307, P3 71, P4 229, P6 229 |
| M20 | rec: the walk starts at the second value | P1 331, P2 354, P3 71, P4 171, P5 400, P6 331 |
| M21 | rec: the leaving value keeps its count | P1 44, P3 54, P4 38, P6 44 |
| M22 | iter: a new value's pairs not counted when it first repeats | P1 185, P2 339, P3 29, P4 179, P5 172, P6 185 |
| M25 | iter: the leaving value takes one pair too many | P1 123, P3 64, P4 119, P5 191, P6 123 |
| M26 | iter: the fold seeded with one good subarray | P1 400, P2 400, P6 400 |
| M29 | solution: one good start more each value | P1 400, P2 400, P4 400, P5 400, P6 400 |
| M30 | solution: the pairs the most of any one value | P1 181, P2 281, P3 23, P4 181, P5 176, P6 181 |

P1 and P6 kill all seventeen, P4 fourteen, P3 and P5 thirteen each, and
P2 ten.

The first version of the differential had three properties that killed
none of the edits: `k` one larger never more good subarrays, every value
renamed, and the first value appended never fewer. Each holds for an
arm that miscounts too, since the miscount moves with `k` and with the
values. They were replaced by the three that count exactly: the whole
array's pairs as `k` (P2), and a new value appended or put in front
(P4, P5), which adds exactly the good suffixes or prefixes.

Thirteen of the edits were replaced, over two rounds. Eleven crashed:
an edit that miscounts the pairs (the ★ arm's extra pair for a value
let in and its count never raised, the left arm's start leaving without
its pairs and its last value never let in, the rec arm's pairs counted
twice, and the template's count raised before it is read, its leaving
value counted down twice and its leaving value taking one pair fewer)
can leave the window holding `k` pairs when it is empty, and the left
end then runs past the right with an index out of bounds or a key not
found; one that skips the first value (★ and template) or uses the
position as the id (iter) does the same. One was refused by `check`:
an `if c == 1` after the ★ arm's write read the lent count `c` across
it (E0516). And one is equivalent: the iter arm with no `dedup` still
gives each value one id, since `binary_search` finds the same index for
the same value every time, and it passed every check. They became the
edits listed above as M2, M6, M9, M10, M20, M22, M26, M28 and M30.

Fourteen are not kept, and none survives. Twelve fail exactly as
another: the ★ arm's shrink only past `k` (M1) as the naive arm's
good end only past `k`, the rec and iter arms' shrink stopping at `k`,
and the template's shrink only past `k` and `k` one larger (M16, M17,
M23, M27, M28); the ★ arm's leaving value taking its pairs first (M3) as
the iter arm's one pair too many (M25); the ★ arm's one start fewer and
the naive arm's starts from the second (M4, M13) as the rec arm's one
start fewer (M18); the left arm's ends not counted inclusively, the rec
arm's walk ending a value early and the iter arm's starts counted
before the shrink (M7, M19, M24) as the naive arm's every end but the
last (M12); and the left arm's good ends counted only when the window
just grew (M9) as the template's window left where it is (M31). The
other one, the ★ arm's good starts doubled (M2), fails in a way of its
own, in an arm that already holds its kept edits.

## Verification

Every arm prints the same output as `good.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Under `karac __mir-run` the arms take 0.3 to 0.6 s, the naive arm 5.6
s, and the differential 0.8 s; under `karac __mir-llvm-asan` the arms
take 0.3 to 1.1 s and the differential 0.6 s; and under `karac run` the
differential takes 0.5 s.

## Benchmarks

The bench builds 40 arrays of 10^5 values from 1 to 2000 once from its
own generator, each with a `k` to 200000, then makes 10 passes. Each
pass asks every array, starting at an offset the checksum so far picks,
and folds each answer plus the pass into the checksum. The bench reads
each case as `let (nums, k) = ref cases[..]`. The bench uses the ★ arm
in all five languages: C with a hand-written open-addressing hash table
allocated per call, Rust's `HashMap` (SipHash, as Kāra's `Map`), Go's
built-in map and Python's `dict`. Every implementation prints `10 passes
over 40 arrays of 100000 values: checksum 491333088`.

BENCHTAB
