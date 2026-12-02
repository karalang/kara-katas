# 2569. Handling Sum Queries After Update

You are given two 0-indexed arrays `nums1` and `nums2` and a 2D array
`queries`. There are three types of query:

1. `[1, l, r]`: flip the values in `nums1` from index `l` to index `r`,
   0 to 1 and 1 to 0.
2. `[2, p, 0]`: for every index `i`, set `nums2[i] = nums2[i] +
   nums1[i] * p`.
3. `[3, 0, 0]`: find the sum of the elements in `nums2`.

Return an array of the answers to the type 3 queries.

```
nums1 = [1,0,1], nums2 = [0,0,0], queries = [[1,1,1],[2,1,0],[3,0,0]]  ->  [3]
nums1 = [1],     nums2 = [5],     queries = [[2,0,0],[3,0,0]]          ->  [5]
```

**Constraints:** `1 <= nums1.length = nums2.length <= 10^5`; `1 <=
queries.length <= 10^5`; `0 <= l <= r < nums1.length`; `0 <= p <=
10^6`; `nums1[i]` is 0 or 1; `0 <= nums2[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `handle.kara` ★ | a type 2 query adds `p` times the number of ones in `nums1` to the sum of `nums2`, so only that count matters: a lazy segment tree keeps the ones in each range, a flip turning `ones` into `len - ones` and leaving a pending flip for the children. O((n + q) log n) |
| `handle_bits.kara` | a bitset: `nums1` packed 63 bits to a word, a flip XORing each word it covers with the mask of its part of the range, and the ones counted with `count_ones` after each flip. O(n / 63) per flip |
| `handle_naive.kara` | the statement as written: `nums1` flipped bit by bit, `nums2` updated element by element, and its sum taken on each report. O(n q) |
| `handle_rec.kara` | recursion on a tree of nodes: a `shared enum` of a leaf holding one bit and a branch holding its two halves, each with its count of ones and a pending flip; a flip rebuilds the path it touches |
| `handle_iter.kara` | iterators: a flip a `for_each` over `iter_mut` of the range, the ones a `filter` and `count`, and the reports a `filter_map` over the queries folding the sum as it goes. O(n) per flip |
| `handle_solution.kara` | LeetCode's Rust template: a `Seg` struct of `Vec<i32>` counts and `Vec<bool>` lazy flips with `&mut self` methods on `usize` indices; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more; then 2000 random cases of 1 to 10 bits and 1 to 10 queries with
numbers to 100, and 20 of 1 to 500 bits and 1 to 500 queries with
numbers to 10^6, as the count of reports, their total and a checksum.
`handle.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against the statement done literally, `nums2`
updated element by element, on 20000 random cases, and the two agreed
on all of them.

## Check and fix

`check` reported nothing on two of the Kāra arms as first written, the
★ and naive arms. The bits arm cast a value already `i64` to `i64`,
which `check` warns of (W0309) and `karac fix` drops. The iter arm wrote
Rust's `for_each(|b| *b = 1 - *b)`; an assignment is a statement, not a
closure's body, and the fix makes the body a block, `|b| { *b = 1 -
*b; }`, in 2 edits. The rec arm wrote Rust's recursive `enum` with its
halves in `Box`es; Kāra has no `Box`, and `check` reports 6 errors
whose fix, 7 edits, takes the `Box`es out and makes the enum `shared
enum`, reference-counted.

The template wrote `Vec<i32>`, `&Vec<i32>`, `&mut self`, `!`, `&&`,
`struct Solution;`, `Seg::new`, `&` arguments and `|&x|` patterns.
`check` reports 20 errors and `karac fix` carries the arm in one call,
reporting 50 edits. Each of these arms takes one call; a second finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each flip done bit by bit, each type 2 query added into
`nums2` element by element, and each report the sum of `nums2` taken
afresh. It checks 400 random cases of 1 to 8 bits and 1 to 10 queries
with numbers to 20; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | `nums2` and every type 2 `p` doubled: every report doubled |
| P3 | every flip done three times: the same answer |
| P4 | every number of `nums2` raised by 3: every report raised by 3 n |
| P5 | `nums1` complemented and a flip of all of it put first: the same answer |
| P6 | each arm agrees with at least three of the other five |

P3 was first written as every flip done twice, which is wrong: two
flips cancel, so the doubled flip leaves `nums1` as it was before that
query. It was made three times before any mutant ran.

The differential prints `400 cases, 754 reports: checksum 886516490,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal reports were checked against a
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
| M1 | ★: a range's length one short | P1 104, P5 195, P6 104 |
| M3 | ★: a pending flip never cleared by a second | P1 1, P5 14, P6 1 |
| M6 | ★: nums2 not summed | P1 325, P4 326, P6 325 |
| M8 | bits: the zeros counted | P1 112, P5 143, P6 112 |
| M9 | bits: the first bit of a span left alone | P1 99, P5 220, P6 99 |
| M11 | bits: p added to the ones | P1 220, P2 199, P6 220 |
| M12 | naive: the right end left out | P1 100, P5 220, P6 100 |
| M14 | naive: every number raised | P1 205, P6 205 |
| M15 | naive: each number capped at 100 | P2 17 |
| M17 | rec: a leaf never flipped | P1 83, P5 99, P6 83 |
| M18 | rec: the pending flip not marked | P1 15, P5 70, P6 15 |
| M19 | rec: the pending flip passed down backwards | P1 64, P6 64 |
| M23 | iter: the zeros counted | P1 184, P6 184 |
| M24 | iter: each report one high | P1 326, P2 326, P6 326 |
| M25 | iter: a flip clearing | P1 96, P5 162, P6 96 |
| M29 | solution: the pending flip kept after passing down | P1 2, P3 6, P5 32, P6 2 |
| M30 | solution: nums2 capped at 10 | P1 276, P2 308, P4 306, P6 276 |

P1 and P6 kill sixteen, P5 nine, P2 four, P4 two and P3 one. M15 is
killed by P2 alone: the differential's numbers stay below 100, so the
cap bites only once they are doubled.

None of the thirty-one first edits survived, crashed or failed
differently under the two backends, so none was replaced.

Fourteen are not kept, and none survives. Two fail exactly as a kept
edit: the ★ arm's pending flip never passed down (M2, as M18) and the
iter arm's right end left out (M22, as M12). Four fail alike in pairs:
the left half's ones taken for the whole in the ★ arm and the template
(M4, M31), and a flip setting bits rather than toggling them in the bits
and naive arms (M7, M13). The other eight (M5, M10, M16, M20, M21, M26,
M27, M28) fail in ways of their own and are left out only because each
arm keeps three and the template two.

## Verification

Every arm prints the same output as `handle.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 0.9 s and the differential 1.2 s; under
`karac __mir-llvm-asan` the arms take 0.5 to 0.6 s and the differential
0.9 s.

## Benchmarks

The bench builds 200 arrays of 3000 bits and 3000 numbers to 10^6 once
from its own generator, then makes 10 passes. Each pass raises one
number of every array (picked by the generator) by the pass, then asks
every array, starting at an offset the checksum so far picks, 600
queries the generator draws, and folds each report plus the pass into
the checksum. The bench uses the ★ arm in all five languages. Every
implementation prints `10 passes over 200 arrays of 3000 bits: checksum
247773566`.

BENCHTAB
