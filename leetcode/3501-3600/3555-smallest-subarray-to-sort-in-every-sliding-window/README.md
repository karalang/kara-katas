# 3555. Smallest Subarray to Sort in Every Sliding Window

You are given an array `nums` and
an integer `k`. For every sliding
window of length `k`, find the
shortest subarray of that window
such that sorting that subarray
makes the whole window
nondecreasing. If the window is
already nondecreasing, the answer
for it is 0. Return the answers
for all windows, left to right.

```
nums = [1, 3, 2, 4, 5], k = 3 -> [2, 2, 0]
nums = [5, 4, 3, 2, 1], k = 4 -> [4, 4]
```

In the first example the windows
are `[1, 3, 2]`, `[3, 2, 4]` and
`[2, 4, 5]`: sorting `[3, 2]` sorts
each of the first two, and the
third is already sorted. In the
second, each length-4 window is
strictly decreasing, so the whole
window must be sorted.

**Constraints:** `1 <= n <= 1000`,
`1 <= k <= n`, `1 <= nums[i] <=
10^6`. Each arm is
`fn min_subarray_sort(nums: ref
Vec[i64], k: i64) -> Vec[i64]` (the
solution arm as
`Solution.min_subarray_sort`; the
brute arm as
`min_subarray_sort_brute`). Each
answer is 0 or between 2 and `k`
-- never 1, since sorting a single
element changes nothing. The arms
also handle the out-of-constraint
`k < 1` or `k > n` by returning the
empty array, as a generality.

## Approaches

Inside one window, call a position
unsettled when a larger element
stands before it or a smaller one
after it. An unsettled position
cannot stay outside the subarray
that gets sorted: its value is on
the wrong side of some element
that sorting elsewhere never moves
past it. Conversely, every
position outside the span from the
first to the last unsettled
position already holds the value
the sorted window puts there, so
sorting exactly that span sorts
the window. That span is therefore
the shortest working subarray, and
it is empty (answer 0) exactly for
already-nondecreasing windows.
Duplicates need no special casing:
the tests are strict (`>` before,
`<` after), so equal neighbours
never make a position unsettled --
but `[1, 3, 2, 2]` still answers
3, because the last 2 has the 3
before it and sorting `[3, 2]`
alone would leave `[1, 2, 3, 2]`.
The differential validates this
against direct pairwise comparison
(the oracle), exhaustive length-5
arrays over `{1, 2, 3}` at every
`k`, and 1000 random small arrays.

| file | mechanism |
|---|---|
| `min_subarray_sort.kara` ★ | per window, prefix-max and suffix-min arrays answer both unsettled tests in O(1) per position; the answer is the first-to-last unsettled span, or 0 when there is none; no window is sorted, O(n k) time, O(k) space |
| `min_subarray_sort_solution.kara` | the Solution template's arm: sort a copy of each window (`window.to_vec()` then `sort()`), compare it against the window, and answer the first-to-last mismatching span, or 0 when there is no mismatch; no boundary scans, O(n k log k) |
| `min_subarray_sort_brute.kara` | the statement literally: a window already nondecreasing answers 0, otherwise every subarray is tried in increasing length order (1, then 2, up to the whole window) at every start -- sort just that segment of a copy and test whether the whole window is now nondecreasing; the first length that works is the answer, O(n k^3 log k) |
| `differential.kara` | the three arms against an independent oracle (each position decided by direct pairwise comparison against every other position of its window, answer the unsettled span), fourteen more properties, and an exhaustive sweep of every length-5 array over `{1, 2, 3}` at every `k` |

Idiomatic probing notes. Almost
everything probed worked as
written: `nums.windows(k)` yields
each length-`k` window as an
indexable slice with `len()`, which
all three arms iterate (after
guarding `k` into `1..n`);
`window.to_vec()` materialises a
window, and a sub-slice
`trial[start..start + length]
.to_vec()` the brute arm's segment,
for sorting; `i64` `min`/`max`
methods build the prefix/suffix
arrays; and the harness's random
case returns a `(Vec[i64], i64)`
tuple, destructured at the call
site. One gap was found: a slice
has no `clone()` -- `nums[1..3]
.clone()` fails with "no method
'clone' on type 'Slice'", so
`to_vec()` is the way to copy a
window.

All three arms print the same 3
lines: the two examples above plus
a lone 1 and a lone 1000000 (both
`[0]`), sorted `[1, 2, 3, 4]` whole
(`[0]`) and by pairs (`[0,0,0]`),
descending `[4, 3, 2, 1]` whole
(`[4]`) and by pairs (`[2,2,2]`),
`[2, 1]` (`[2]`), equal `[1, 1]`
(`[0]`), the duplicate traps
`[2, 2, 1]` (`[3]`), `[1, 3, 2, 2]`
(`[3]`) and `[2, 1, 1]` (`[3]`),
`[1, 2, 1, 2]` by triples
(`[2,2]`), the rotations
`[3, 1, 2]` and `[2, 3, 1]` (both
`[3]`), `[1, 3, 2]` by pairs
(`[0,2]`), `[5, 1, 4, 2, 3]` whole
(`[5]`) and by triples (`[3,2,3]`),
all-equal `[7, 7, 7]` by pairs
(`[0,0]`), `[1000000, 1, 1000000]`
(`[2]`), `[2, 1, 2, 1, 2]` by
triples (`[2,2,2]`), descending
pairs `[3, 3, 2, 2, 1, 1]` whole
(`[6]`) and by triples
(`[3,3,3,3]`), and `k = 1` on
`[5, 4, 3]` (`[0,0,0]`), in order:
`[2,2,0] [4,4] [0] [0] [0] [0,0,0]
[4] [2,2,2] [2] [0] [3] [3] [3]
[2,2] [3] [3] [0,2] [5] [3,2,3]
[0,0] [2] [2,2,2] [6] [3,3,3,3]
[0,0,0]`; a big case folding every
length-5 array over `{1, 2, 3}` at
every `k = 1..5`, plus every
rotation, the reversal and every
single swap of the sorted eight
`[1, 1, 2, 3, 3, 5, 8, 13]` at
`k = 3, 5, 8` (`big case: checksum
952548845`); and 1000 random cases
from the LCG (seed `3555`: length
1..9 drawn first, then `k` in
1..length, then values in 1..5, so
duplicates are heavy and the brute
arm stays feasible) (`1000 random
cases: checksum 143938629`). Every
checksum folds each answer element
as `check = (check * 131 + got +
1) % 1000000007`.
`min_subarray_sort.py` mirrors the
★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: a position is unsettled
when some element before it in its
window is larger or some element
after it is smaller, decided by
direct pairwise comparison against
every other position, and the
answer is the first-to-last
unsettled span (0 when empty). No
prefix-max or suffix-min arrays
(the star arm), no sorted copy
compared for mismatches (the
Solution arm), no trial subarrays
sorted and tested (the brute arm).
1000 random cases from the LCG
(seed `3555`, the same generation
as the harness), plus every
length-5 array over `{1, 2, 3}` at
every `k = 1..5` and the rotations,
reversal and single swaps of the
sorted eight at `k = 3, 5, 8`, each
checked against the oracle on all
three arms.

| | property |
|---|---|
| P1 | the three arms equal the pairwise oracle, element by element |
| P2 | there are `n - k + 1` answers, each 0 or between 2 and `k`, never 1 |
| P3 | an answer is 0 exactly when its window is nondecreasing |
| P4 | sorting exactly the claimed span sorts the window |
| P5 | positions outside the span are settled and both endpoints are unsettled, so no shorter subarray works |
| P6 | the two examples, on every arm |
| P7 | `k = 1` answers `n` zeros and `k = n` a single value |
| P8 | an order-preserving affine map (`3v + 7`) changes nothing |
| P9 | mismatches against the insertion-sorted window number at most the answer, and zero exactly when it is zero |
| P10 | the first and last mismatches against the insertion-sorted window are the oracle span ends |
| P11 | the insertion-sorted window is a nondecreasing permutation of the window |
| P12 | the generated case is in the constraint domain: length 1..9, `1 <= k <= length`, values in 1..5 |
| P13 | the arms agree with each other |
| P14 | locality: each answer is reproduced by running the star arm on that window alone |
| P15 | every length-5 array over `{1, 2, 3}` at every `k`, plus the rotations, reversal and single swaps of a sorted eight at `k = 3, 5, 8`, all arms against the oracle |

All 49,204 checks pass: `1000
cases: checksum 143938629, 49204
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer element as in the harness.

## Benchmarks

The bench runs the ★ arm on 30
arrays of `n = 1000` with `k =
500` generated in the loop from
the LCG (seed `3555`), values in
1..1000000. Generation is inside
the timed region for every
implementation. Every
implementation prints `30 cases:
checksum 417725030`; that sink was
verified on the Kara bench program
run under the MIR interpreter, the
compiled Kara binary, the Rust
mirror (plain and
overflow-checks), the C mirror and
the Python mirror, and `bench.sh`
checks the compiled Kara sink
against the Rust, C and Go mirrors
before timing. The Go mirror is
untested here, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 3.0-4.9, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 74 ms, Rust 33 ms (24 ms overflow-checks), C 34 ms, Python 4229 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
