# 3551. Minimum Swaps to Sort by Digit Sum

You are given an array `nums` of
distinct positive integers. Sort the
array by digit sum in ascending
order; if two numbers have the same
digit sum, the smaller number comes
first. In one swap you may exchange
any two positions. Return the
minimum number of swaps needed.

```
nums = [37, 100] -> 1
nums = [22, 14, 33, 7] -> 0
nums = [18, 43, 34, 16] -> 2
```

In the first example the digit sums
are 10 and 1, so 100 must come first
and one swap does it. In the second
the digit sums 4, 5, 6, 7 are already
ascending. In the third the digit
sums are 9, 7, 7, 7, so the target
is `[16, 34, 43, 18]` -- the three
digit-sum-7 values in ascending
order, then 18 -- and two swaps
(exchange 18 with 16, then 43 with
34) reach it.

**Constraints:** `1 <= n <= 10^5`,
`1 <= nums[i] <= 10^9`, all values
distinct. Each arm is
`fn min_swaps(nums: ref Vec[i64]) ->
i64` (the solution arm as
`Solution.min_swaps`; the brute arm
as `min_swaps_brute`), keeping
LeetCode's own method name
(`minSwaps`) for the question. The
answer is at most `n - 1`. The arms
also handle the degenerate empty
array (0 swaps) as a generality.

## Approaches

Sorting by (digit sum, value) gives
a unique target array, since the
values are distinct, and the problem
is the minimum number of swaps of
any two positions that turns `nums`
into that target. That is the
classic permutation cycle count: an
element already in place needs no
swap, a cycle of length `L` in the
destination permutation needs
`L - 1` swaps, and no swap can do
better, so the answer is `n` minus
the number of cycles. The
differential validates this against
breadth-first search over all
permutations (the brute arm) and an
independent insertion-sort oracle,
on 1000 random small arrays and an
exhaustive sweep of every
permutation of six values with four
digit-sum ties (P15).

| file | mechanism |
|---|---|
| `min_swaps.kara` ★ | sort `(digit sum, value)` pairs (tuple order is the target order), build a `Map` from each value to its destination index, walk the destination cycles with a visited array, answer `n - cycles`; O(n log n) time, O(n) space |
| `min_swaps_solution.kara` | the Solution template's arm: greedy swap-into-place -- a clone sorted by a `sort_by` comparator (digit sum, then value, each via `cmp` returning an `Ordering`) is the target, a `Map` from value to current index finds the element each position needs, and every position is fixed with one swap that never disturbs earlier positions; no cycle counting, O(n log n) |
| `min_swaps_brute.kara` | the statement literally: each element is replaced by its target rank (counted by pairwise `(digit sum, value)` comparison, so the target is the identity permutation), then breadth-first search over permutation states -- every swap of two positions is an edge, BFS layers are swap counts, states stored as Lehmer-code ranks indexing the distance table; no cycle or greedy reasoning, O(n! * n^2) |
| `differential.kara` | the three arms against an independent oracle (insertion-sort target with string digit sums, destinations by linear search, answer as the sum of `length - 1` over cycles longer than one), fourteen more properties, and an exhaustive sweep of all permutations of six tied values |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found: tuple sort
orders the `(digit sum, value)`
pairs lexicographically, which is
exactly the target order;
`Map.get(k) ?? default` reads the
destination and position maps; and
`sort_by` takes a closure returning
an `Ordering`, built from `cmp` on
the digit sums and then on the
values (for `i64` elements the
closure parameters are plain values,
not refs, so `digit_sum(a)` rather
than `digit_sum(*a)`).

All three arms print the same 3
lines: the three examples above plus
a lone 1 and a lone 1000000000 (0,
0), `[100, 37]` sorted by digit sum
(0), `[10, 2, 100]` (1), four and
five digit-sum-9 values ascending
(0) and descending (2, 2),
`[5, 4, 3, 2, 1]` (2), the rotation
`[2, 3, 4, 5, 1]`, one 5-cycle (4),
five digit-sum-10 values ascending
(0) and descending (2), `[100, 20,
3]` sorted by digit sum (0) and its
reverse (1), `[999999999, 1]` (1),
and 123456789 with 987654321, both
digit sum 45, ascending (0) and
descending (1), in order:
`1 0 2 0 0 0 1 0 2 2 2 4 0 2 0 1 1 0 1`;
a big case folding every permutation
of `[9, 18, 81, 90, 100]` plus every
rotation, the reversal and every
single swap of the sorted seven
`[100, 2, 11, 20, 3, 12, 30]`
(`big case: checksum 634130490`);
and 1000 random cases from the LCG
(seed `3551`: length 1..7 drawn
first, then a Fisher-Yates shuffle
of a fixed pool of twenty distinct
values whose digit sums tie in
groups -- four 1s, four 2s, five 3s,
four 9s, three 10s -- taking the
first length-many, so the brute
arm's BFS stays feasible)
(`1000 random cases: checksum
287441324`). Every checksum folds as
`check = (check * 131 + got + 1) %
1000000007`. `min_swaps.py` mirrors
the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: the target array is built by
insertion sort with digit sums read
off the decimal string, each
element's destination is found by
linear search, and the answer is the
sum of `length - 1` over the cycles
longer than one. No sorted pairs or
destination `Map` with `n - cycles`
(the star arm), no comparator sort
or greedy swap-into-place (the
Solution arm), no BFS over
permutations (the brute arm). 1000
random cases from the LCG (seed
`3551`, the same generation as the
harness), plus every permutation of
`[9, 18, 81, 90, 100, 37]` and the
rotations, reversal and single swaps
of the sorted seven, each checked
against the oracle on all three
arms.

| | property |
|---|---|
| P1 | the three arms equal the insertion-sort oracle |
| P2 | the answer lies between 0 and `n - 1` |
| P3 | the answer is 0 exactly when the array is already sorted by (digit sum, value) |
| P4 | the target is a permutation of the input, each value exactly once |
| P5 | multiplying every value by 10 (same digit sums, same order) changes nothing |
| P6 | the three examples, on every arm |
| P7 | swapping the first two positions changes the answer by at most one |
| P8 | with `m` misplaced elements the answer is between `ceil(m/2)` and `m - 1`, and 0 when `m` is 0 |
| P9 | the answer's parity is the destination permutation's inversion parity |
| P10 | removing an element already in place leaves the answer unchanged; with none, the answer is at least 1 |
| P11 | adjacent target elements are in strict (digit sum, value) order |
| P12 | the generated case is in the constraint domain: length 1..7, distinct values in `1..10^9` |
| P13 | the arms agree with each other |
| P14 | the answer is the misplaced count minus the number of cycles longer than one |
| P15 | every permutation of six tied values, plus the rotations, reversal and single swaps of a sorted seven, all arms against the oracle |

All 27,247 checks pass: `1000 cases:
checksum 287441324, 27,247 checks
over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 200
arrays of `n = 10000` distinct
values generated in the loop from
the LCG (seed `3551`). Element `i`
starts as `(i + 1) * 90000` plus a
jitter draw below 90000 -- disjoint
ranges, so the values are distinct
and below `10^9` -- and a
Fisher-Yates shuffle driven by the
same LCG permutes them; generation
is inside the timed region for every
implementation. Every implementation
prints `200 cases: checksum
406555203`; that sink was verified
on the Kara bench program run under
the MIR interpreter, the Rust mirror
(plain and overflow-checks), the C
mirror and the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go
mirrors before timing. The Go mirror
is untested here, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 2.2-3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 445 ms, Rust 383 ms (378 ms overflow-checks), C 554 ms, Python 5128 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
