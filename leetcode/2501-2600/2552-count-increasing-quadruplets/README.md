# 2552. Count Increasing Quadruplets

Given a **0-indexed** integer array `nums` of size `n` containing all
numbers from `1` to `n`, return the number of increasing quadruplets.

A quadruplet `(i, j, k, l)` is increasing if:

- `0 <= i < j < k < l < n`, and
- `nums[i] < nums[k] < nums[j] < nums[l]`.

```
nums = [1,3,2,4,5]  ->  2    (0, 1, 2, 3): 1 < 2 < 3 < 4; (0, 1, 2, 4): 1 < 2 < 3 < 5
nums = [1,2,3,4]    ->  0    nums[j] < nums[k] for every j < k
```

**Constraints:** `4 <= nums.length <= 4000`; `1 <= nums[i] <=
nums.length`; all the integers of `nums` are **unique**: `nums` is a
permutation.

## Approaches

| file | mechanism |
|---|---|
| `quads.kara` ★ | `ways[j]` counts the pairs `(i, k)` with `i < j < k` and `nums[i] < nums[k] < nums[j]` among the indices seen so far. Each new index `k` closes every quadruplet whose `j` is below it in value (as `l`), and, as the `k` of a triple, adds to each `j` above it the count of smaller values before `j`. O(n^2) time, O(n) space |
| `quads_prefix.kara` | by the middle pair: for each `j < k` with `nums[j] > nums[k]`, the values below `nums[k]` before `j` times those above `nums[j]` after `k`, both read from a table of prefix counts built once. O(n^2) time and space |
| `quads_naive.kara` | the statement as written: every `i < j < k < l` tried. O(n^4) |
| `quads_rec.kara` | recursion: the four indices chosen left to right, each kept only while it can still fit the pattern `1 3 2 4` |
| `quads_iter.kara` | iterators: every middle pair from a `flat_map`, `filter`ed to `nums[j] > nums[k]`, each weighted by the values `filter`ed from the slices before and after it, and `sum`med. O(n^3) |
| `quads_solution.kara` | LeetCode's Rust template: `i32` values, a `dp` of triples in `i64`, and the ★ arm's scan; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more; then 2000 random permutations of 4 to 8 values and 20 of 4 to 60,
as a total and a checksum. The harness stops at 60 because the naive
arm is quartic. `quads.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every set of four
indices on every permutation of 4 to 8 values (46224 permutations), and
the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the five Kāra arms as first
written. The iter arm wrote Rust's `.map(move |k| (j, k))` inside its
`flat_map`; `check` reports that Kāra infers a closure's captures and
has no `move`, and `karac fix` deletes it.

The template wrote `struct Solution;`, `Vec<i32>` and a
`Solution::count_quadruplets` call. `check` reports those 3 errors and
`karac fix` carries the arm in one call, reporting 8 edits: past the
three, `vec![0i64; n]` becomes `Vec.filled(n, 0)` and the `0i64`
suffixes are dropped. The adapter's `as i32` stands as written. A second
call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of four indices as a bitmask with four bits set,
its values read in index order and kept when they rise as `1 3 2 4`. It
checks 400 random permutations of 4 to 10 values, all drawn before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | reversed with each value `v` made `n + 1 - v`: the same answer, since `1 3 2 4` maps to itself |
| P3 | the inverse permutation: the same answer, since `1 3 2 4` is its own inverse |
| P4 | `n + 1` written after it: more by the count of `1 3 2` triples |
| P5 | written twice, the second copy raised by `n`: twice the answer, and `n` times the counts of `1 3 2` and `2 1 3` triples |
| P6 | each arm agrees with at least three of the other five |

P5 counts the quadruplets that cross the two copies: those with `i`,
`j` and `k` in the first and `l` in the second (a `1 3 2` triple and
any of `n` values above it), and those with only `i` in the first (any
of `n` values below a `2 1 3` triple in the second). The triple counts
come from the harness's own loop over every three indices.

The differential prints `400 cases, total 1175: checksum 633968175,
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
| M1 | ★: the smaller count kept across k | P1 271, P2 267, P3 277, P4 374, P5 390, P6 271 |
| M3 | ★: a triple adds one | P1 96, P2 120, P4 238, P5 341, P6 96 |
| M4 | ★: the scan stops one short | P1 155, P3 109, P4 302, P5 360, P6 155 |
| M6 | prefix: the table one value lower | P1 294, P2 279, P3 187, P4 330, P5 397, P6 294 |
| M7 | prefix: the right count from all above | P1 261, P2 313, P3 269, P5 369, P6 261 |
| M8 | prefix: the pairs in either order | P1 301, P3 209, P4 365, P5 400, P6 301 |
| M11 | naive: l from j + 1 | P1 183, P2 231, P3 199, P5 324, P6 183 |
| M12 | naive: the pattern 1 2 3 4 | P1 210, P4 335, P5 381, P6 210 |
| M13 | naive: the last test dropped | P1 270, P2 313, P3 269, P5 372, P6 270 |
| M16 | rec: the third may equal the first | P1 169, P2 205, P3 189, P4 324, P5 324, P6 169 |
| M17 | rec: the fourth above the first | P1 237, P2 278, P3 199, P5 372, P6 237 |
| M19 | rec: three suffice | P1 299, P2 327, P4 330, P5 362, P6 299 |
| M21 | iter: the left less the first value | P1 120, P2 147, P3 116, P4 247, P5 359, P6 120 |
| M23 | iter: the pairs rising | P1 304, P3 209, P4 358, P5 400, P6 304 |
| M25 | iter: left plus right | P1 238, P2 228, P5 397, P6 238 |
| M27 | solution: dp from j - 1 | P1 234, P2 267, P3 212, P5 366, P6 234 |
| M29 | solution: the values cut to 3 bits | P1 135, P2 140, P3 133, P4 214, P5 372, P6 135 |

P1, P5 and P6 kill all seventeen, P2 and P3 thirteen each and P4
eleven.

Eight of the thirty-one first edits were replaced, each equivalent and
surviving, because a permutation's values never tie and the pattern
rules out the case the edit admits: the prefix arm's left count
including `nums[k]` (it sits after `j`) and its before-count to `k - 1`
(`nums[k]` is below `nums[j]`, so never counted above it); the naive
arm's `l` equal to `k`; the rec arm's choice repeating its index and its
second any value (the third must sit between the first and second, so
the second is above the first anyway); the iter arm's left slice
through `j` and right slice from `k` (each adds a value that fails its
own test); and the template's `k` from 1 (index 0 has no `j` before
it). They became M6, M9, M11, M18, M20, M21, M24 and M28.

Fourteen are not kept, and none survives. Six fail exactly as another
edit: the naive arm's `k` from `j + 2` (M14) as the ★ arm's scan
stopping one short (M4), the rec arm's fourth from the start (M18) as
the prefix arm's right count from all above (M7), and in pairs the ★
arm's close before the count with the template's less counting each `k`
twice (M2, M26), and the naive arm's `l` above `k` with the iter arm's
right above `nums[k]` (M15, M22). The other eight (M5, M9, M10, M20,
M24, M28, M30, M31) fail in ways of their own and are left out only
because each arm keeps three and the template two.

## Verification

Every arm prints the same output as `quads.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.9 s, the naive arm 2.8 s, and the
differential 3.2 s; under `karac __mir-llvm-asan` the arms take 0.5 to
0.6 s.

## Benchmarks

The bench builds 3 random permutations of 4000 values (the constraint's
top) once from its own generator, then makes 3 passes. Each pass asks
every permutation, starting at an offset the checksum so far picks, and
folds each answer plus the pass into the checksum. The bench uses the ★
arm in all five languages. Every implementation prints `3 passes over 3
permutations of 4000 values: checksum 639824627`.

BENCHTAB
