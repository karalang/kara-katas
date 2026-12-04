# 3132. Find the Integer Added to Array II

You are given two integer arrays `nums1` and `nums2`. From `nums1` two
elements have been removed, and all other elements have been increased
(or decreased in the case of negative) by an integer, represented by
the variable `x`. As a result, `nums1` becomes equal to `nums2`. Two
arrays are considered equal when they contain the same integers with
the same frequencies. Return the minimum possible integer `x` that
achieves this equivalence.

```
nums1 = [4, 20, 16, 12, 8],  nums2 = [14, 18, 10]  ->  -2
nums1 = [3, 5, 5, 3],        nums2 = [7, 7]        ->  2
```

**Constraints:** `3 <= nums1.length <= 200`, `nums2.length ==
nums1.length - 2`, `0 <= nums1[i], nums2[i] <= 1000`; an `x` always
exists.

## Approaches

| file | mechanism |
|---|---|
| `added.kara` ★ | with both sorted, at most two of `nums1` are taken out, so the smallest of `nums2` comes from one of `nums1`'s three smallest; the candidates `b[0] - a[i]` shrink as `i` grows, so `i` is tried from 2 down, and the first under which a two-pointer walk matches every value of `nums2` while skipping at most two of `nums1` is the least. O(n log n) |
| `added_tally.kara` | by candidates and tallies: `x` is one of the `n` differences between the smallest of `nums2` and a value of `nums1`; a candidate fits when every value of `nums2`, less `x`, can be taken from a `Map` tally of `nums1`, matched with a guarded `match` on `get`. The least that fits, kept in an `Option`. O(n^2) |
| `added_counts.kara` | counting: both tallied once into `[0; 1001]` arrays, and every `x` from -1000 to 1000 tried least first; it fits when every value present in `nums2` has at least as many of `nums1` at `w - x`, checked with `all`. O(n + range times the values present) |
| `added_heap.kara` | the ★ arm's three candidates with `PriorityQueue`s: the k-th smallest read by popping, and each candidate checked by popping both queues in step, `nums1` skipped at most twice, in a `while let` over a `loop` with a guarded `match`. O(n log n) |
| `added_solution.kara` | a Rust solution as LeetCode's Rust users write it: both sorted in place with `sort_unstable`, `for i in (0..3).rev()` over the candidates, and a two-pointer `while` walk with `usize` indices; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; one pair of
200 values, the constraints' longest; then 3000 random pairs of 3 to 40
values, half of 0 to 1000 and half of 0 to 9 so values repeat often,
two taken out at random and the rest shifted by an `x` that keeps them
in range and shuffled, the answers summed and folded into a checksum.
`added.py` mirrors the ★ arm, and its output is byte-identical.

```
-2 2
-3
3000 random pairs: sum of x -11191, checksum 704489094
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of `nums1` is taken out in turn, the rest
sorted and set beside `nums2` sorted, and the least `x` that makes them
equal is the answer. It draws 2000 random pairs of 3 to 8 values of 0
to 9 or 0 to 20, all before any arm answers.

| | property |
|---|---|
| P1 | `x` is the literal reading's |
| P2 | every value of `nums2` raised by 7: `x + 7` |
| P3 | both arrays reversed: the same `x` |
| P4 | 500 appended to `nums1` and `500 + x` to `nums2`: the same `x` |
| P5 | `x` lies between the smallest of `nums2` less `nums1`'s third smallest and the smallest of `nums2` less `nums1`'s smallest |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, sum of x -1587: checksum
319613757, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same pairs, every
`combinations` of `n - 2` kept values tried with every `x` from -40 to
40, gives the same sum and checksum. On a failure it prints the first
ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Two first mutants survived and are equivalent,
and were swapped for the M2 and M8 listed below. The first M2 let the ★ walk
finish with one value of nums2 unmatched; but the walk reads all of
nums1, so an unmatched value of nums2 means a third skip, which already
returned false. The first M8 counted running out of nums1 as a fit in
the heap arm; running out with nums2 left over also takes a third skip
first.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the candidates tried from the smallest of nums1 up | P1 402, P4 402, P6 402 |
| M2 | ★: a value of nums1 matches any value of nums2 it does not pass | P1 1382, P6 1382 |
| M3 | tally: the largest fitting x kept | P1 402, P4 402, P6 402 |
| M4 | tally: a value of nums1 used again and again | P1 28, P4 28, P5 18, P6 28 |
| M5 | counts: the shifts tried from the largest down | P1 402, P4 402, P6 402 |
| M6 | counts: a value only needs to be present, not as often | P1 28, P4 28, P5 18, P6 28 |
| M7 | heap: any larger value of nums1 matches | P1 186, P4 186, P6 186 |
| M8 | heap: a value of nums1 one off still matches | P1 579, P4 80, P6 579 |
| M9 | solution: the candidates read from the smallest up | P1 402, P4 402, P6 402 |
| M10 | solution: the third smallest never tried | P1 425, P2 111, P4 299, P5 42, P6 425 |

## Benchmarks

The bench runs the ★ arm on 3 pairs of a million values of 0 to 1000,
far past the constraints, two taken out and the rest shifted and
reversed, all drawn before any is answered, each answered 2 rounds
over, in all five languages. Every implementation prints `3 pairs of
1000000 values, 2 rounds: checksum 139894260`.

BENCHTAB

## Verification

All five arms print the same output as `added.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` prints the same output for them, the differential and the
bench, and so does a `karac build` binary for the four arms of my own
and the bench (for the solution arm and the differential, see below).
`karac check` reports nothing on any of them, and `karac fix` has
nothing left to change. Checked at kara `3ea6d677fa`.

**Fixed: a `karac build` miscompile.** At kara `3ea6d677fa` the `karac
build` binaries of `added_solution.kara` and of `differential.kara`,
which holds a copy of that arm, died with a segmentation fault before
printing anything, at the default `-O2` and at `-O3`; at `-O0` and `-O1`
they printed the right output. The shape that set it off is the one
`karac fix` wrote for Rust's `mut nums1: Vec<i32>` parameter, an `own`
parameter rebound by `let mut nums1 = nums1;` before a two-pointer walk.
It was filed as kara `B-2026-12-02-262` and fixed at `a076bce6ce`: the
cause was LLVM 22.1's IndVarSimplify on that loop, not the rebinding. At
kara `9445f6eb0` (LLVM 23) both binaries print the same output as
`__mir-run`, and the solution arm's `-O2` and `-O3` binaries are
byte-identical to `added.py`. The kata is unchanged.

## Writing it

Every arm and the differential checked clean as written. The heap arm,
as first written, pushed negated values on the guess that
`PriorityQueue.new()` pops the largest first; it pops the smallest
first, so that arm gave a different third line from the other arms
under `karac run`, and the negations were taken out by hand.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 22 fixes; a second run found nothing left. `struct
Solution {}` was added; the `mut nums1: Vec<i32>` parameters became
`nums1: own Vec[i32]` with a `let mut nums1 = nums1;` rebinding at the
top of the body; `sort_unstable()` became `sort()`; `0usize` became
`0`; `&&` became `and`; and in the glue every `Vec<i32>` became
`Vec[i32]`, the `|&v|` patterns became `|v|`, `Solution::` became
`Solution.` and the `as i64` on the result was dropped. The `as i32`
casts and the fallback `0` were kept as written.
