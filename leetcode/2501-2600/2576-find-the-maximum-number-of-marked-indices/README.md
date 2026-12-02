# 2576. Find the Maximum Number of Marked Indices

You are given a 0-indexed integer array `nums`. Initially all indices
are unmarked. Any number of times, pick two different unmarked indices
`i` and `j` with `2 * nums[i] <= nums[j]` and mark both. Return the
largest number of indices that can be marked.

```
nums = [3,5,2,4]  ->  2    2 * 2 <= 5
nums = [9,2,5,4]  ->  4    2 * 2 <= 4 and 2 * 4 <= 9
nums = [7,6,8]    ->  0
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `marked.kara` ★ | if k pairs can be marked, the k smallest numbers can be paired with the k largest, so sort, and walk the smaller half upward with a pointer into the larger half, each small number taking the first large one at least twice it. O(n log n) |
| `marked_binary.kara` | binary search on the number of pairs: k pairs are possible exactly when the k smallest numbers, in order, each fit under half of the k largest, in order, and a k that works means every smaller one does. O(n log n) |
| `marked_naive.kara` | every number of pairs tried from the most down, each k checked by setting the k smallest numbers against the k largest, in order; the first k that fits is the answer. O(n^2) |
| `marked_rec.kara` | recursion on the two pointers: the smaller half's next number and the larger half's next candidate; a fit marks both and moves both on, a miss moves only the candidate. n deep |
| `marked_iter.kara` | iterators: the larger half `fold`ed in increasing order over a count of the smaller half matched so far, each large number taking the smallest number still unmatched when it is at least twice it. O(n log n) |
| `marked_solution.kara` | LeetCode's Rust template: a `mut nums: Vec<i32>` parameter sorted in place with `sort_unstable`, and a `for j in` loop over the larger half advancing `i` when `nums[i] as i64 * 2 <= nums[j] as i64`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more, then 2000 random arrays of 1 to 12 numbers to 20 and 20 of 1 to
1000 numbers to 10^9, each set as a total of the answers and a
checksum. `marked.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against a search over every way
to pair the indices, on 5000 random arrays of 1 to 10 numbers to 4, 20
or 100, and the two agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `struct Solution;`, a `mut nums: Vec<i32>`
parameter, `&&`, `sort_unstable` and a `Solution::` call. `check`
reports 5 errors and `karac fix` carries the arm in one call, reporting
10 edits: the parameter becomes `nums: own Vec[i32]` with a `let mut
nums = nums;` rebinding, `sort_unstable` becomes `sort`, `&&` becomes
`and`, the `as i64` on the right of the comparison goes since an `i32`
widens on its own, the struct gets its braces, the path is written with
`.`, and the wrapper's `as i64` widening goes. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a search over which indices are marked so far, the first
unmarked index either left alone or marked with any other that it pairs
with, every set of marked indices answered once from a memo. It checks
400 random arrays of 1 to 10 numbers from 1 to 20, all drawn before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array reversed: the same answer |
| P3 | every number doubled: the same answer |
| P4 | the last number taken off: the answer, or 2 fewer |
| P5 | every number's double put on: every index marked |
| P6 | each arm agrees with at least three of the other five |

P5 first read "a 1 and twice the largest number put on: 2 more", which
the clean arms failed: the two new numbers can each pair with an old
one, so the answer can grow by 4. Every number's double put on gives
each number a partner, so every index is marked.

The differential prints `400 arrays, total 1504: checksum 392297898,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python search over every pairing. On a failure it prints the first ten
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
| M3 | ★: a matched candidate used again | P1 17, P4 1, P6 17 |
| M4 | ★: a fit allowed one short of twice | P1 36, P3 36, P6 36 |
| M6 | ★: the numbers not sorted | P1 286, P2 186, P4 10, P6 286 |
| M8 | binary: a fit raising low past mid | P1 193, P4 73, P5 156, P6 193 |
| M9 | binary: the k smallest set against the next k | P1 173, P4 57, P5 210, P6 173 |
| M11 | binary: the k smallest set against the largest reversed | P1 117, P5 342, P6 117 |
| M14 | naive: the answer counted in pairs | P1 320, P4 155, P5 400, P6 320 |
| M15 | naive: each small number set one place lower | P1 132, P5 159, P6 132 |
| M16 | naive: exactly twice taken as a misfit | P1 45, P5 175, P6 45 |
| M18 | rec: a miss moving the small number too | P1 29, P4 12, P6 29 |
| M19 | rec: the larger half from one past the middle | P1 75, P5 400, P6 75 |
| M20 | rec: the fit tested on each small number less 1 | P1 64, P3 28, P6 64 |
| M22 | iter: the half rounded up | P1 31, P6 31 |
| M24 | iter: a fit tested against twice the large one | P1 177, P6 177 |
| M25 | iter: the count started at 1 | P1 85, P6 85 |
| M27 | solution: the last of the smaller half never matched | P1 187, P5 400, P6 187 |
| M31 | solution: the numbers sorted backward | P1 320, P5 400, P6 320 |

P1 and P6 kill all seventeen, P5 nine, P4 five, P3 two and P2 one.
Most edits break a sorted arm's answer the same way on an array and on
its reverse, so P2 catches only the ★ arm's numbers left unsorted.

Four of the thirty-one first edits survived and were replaced. Two are
equivalent: the ★ arm's `continue` once the larger half runs out does
what `break` does, since every later number finds it run out too; and
the rec arm's smaller half needs no bound of its own, since its pointer
moves only with the candidate and reaches the middle only when the
candidates are spent. The iter arm's fold and the template's loop over
the whole array, rather than the larger half, gave the right count on
every array here. The ★ arm's fit allowed one short of twice, the rec
arm's fit tested on each small number less 1, the iter arm's exactly
twice taken as a misfit and the template's last small number never
matched took their places; the first two are the only kept edits P3
kills, since doubling every number moves a slack of 1 against the
factor of 2. None crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Twelve fail exactly as a kept
edit: the ★ arm's larger half one place late, the binary search one
pair short, the naive tries starting one pair short and the template's
larger half one place late (M1, M7, M12, M30, as M27); the ★ arm's fit
without the doubling, the naive misfit not recorded, the iter arm's
every large number counted and the template's fit without the doubling
(M2, M13, M26, M28, as M24); the answer counted in pairs in the ★ arm,
the rec arm's fit counted as 2 and the template's answer in pairs (M5,
M21, M29, as M14); and the iter arm's exactly twice taken as a misfit
(M23, as M16). The binary arm's only first pair tested and the rec
arm's fit moving only the candidate (M10, M17) fail alike.

## Verification

Every arm prints the same output as `marked.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` every arm takes 0.3 to 0.4 s and the differential 0.5 s;
under `karac __mir-llvm-asan` (compile included) 0.4 to 0.6 s. The
naive arm is quick here because the most pairs nearly always fit on
the first or second try.

## Benchmarks

The bench builds 100 arrays of 2000 numbers from 1 to 10^9 once from
its own generator, then makes 100 passes. Each pass sets one number of
every array (picked by the generator) to a new one, then asks every
array, starting at an offset the checksum so far picks, and folds each
answer plus the pass into the checksum. The bench uses the ★ arm in all
five languages; each sorts a fresh copy of the array per call, C with
`qsort` and Go with `sort.Slice`. Every implementation prints `100
passes over 100 arrays of 2000 numbers: checksum 231142525`.

BENCHTAB
