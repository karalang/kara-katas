# 3523. Make Array Non-decreasing

You are given an integer array `nums`.
In one operation, you may select any
subarray and replace it with a single
element equal to its maximum value.

Return the **maximum** possible size of
the array after making it
**non-decreasing**.

```
nums = [4, 2, 5, 3, 5]   -> 3
nums = [1, 2, 3]         -> 3
```

**Constraints:** `1 <= nums.length <=
2 * 10^5`; `1 <= nums[i] <= 2 * 10^5`.
Each arm is `fn make_non_decreasing(nums:
ref Vec[i64]) -> i64` (the solution arm
as `Solution.make_non_decreasing`; the
brute arm as `make_non_decreasing_brute`),
keeping LeetCode's own method name
(`makeArrayNonDecreasing`) for the
question. The arms also handle the
out-of-constraint empty array (answer
`0`).

## Approaches

Replacing subarrays by their maxima
partitions the array into segments whose
maxima must be non-decreasing, and the
question is the largest number of
segments in such a partition. The key
observation: the maximum element of each
segment is at least everything before it,
because earlier elements are at most
their own segment's maximum, which is at
most this segment's. So every segment
owns a distinct *prefix-record* position
-- an element at least the maximum of
all elements before it -- and the answer
is at most the number of records. That
bound is tight: cut just after each
record, letting the tail after the last
record join its segment (its maximum is
the record's value, since nothing after
the last record exceeds it), and the
segment maxima are the record values,
which are non-decreasing. So the answer
is exactly the record count. Note the
`>=`: an element equal to the running
maximum is a record and starts a segment
of its own, which is why `[3, 3, 3]`
answers `3`, not `1`. The three arms
reach that count three different ways;
only the star arm counts records
directly.

| file | mechanism |
|---|---|
| `make_non_decreasing.kara` ★ | one iterator fold over `(running maximum, count)`: an element at least the running maximum raises it and increments the count, anything else leaves both; O(n) time, O(1) space |
| `make_non_decreasing_solution.kara` | the Solution template's arm: explicit segment merging -- read left to right keeping segment maxima on a stack, each element starting as its own segment, merging the last two segments (replaced by the larger maximum) while they decrease; the final stack is non-decreasing and its length is the answer; O(n) time, O(n) space |
| `make_non_decreasing_brute.kara` | the statement literally: enumerate every partition by cut mask over the `n - 1` gaps, compute each segment's maximum, keep the partitions whose segment maxima are non-decreasing, answer the largest segment count; no record counting, no merging; O(n * 2^n) time |
| `differential.kara` | the three arms against an independent oracle (memoized recursion over index and previous segment maximum -- no records, no stack, no cut masks), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written: the
star arm's `iter().fold((0, 0), |(best,
count), x| ...)` with the tuple state
destructured in the closure, the
alternative `scan` form (carrying the
running maximum as state, emitting a
record flag per element, then
`filter(...).count()`, which also
answers `3` on the first example -- the
fold is kept because it needs no
intermediate flags), `stack.pop().unwrap()`
and `a.max(b)` in the merging arm, the
brute arm's `(mask >> (i - 1)) & 1` cut
test, and the oracle's recursion over a
`mut ref Vec[(i64, i64, i64)]` memo read
as `e.0` / `e.1` / `e.2`, plus `sort()`,
`iter().rev().collect()`, `take(n - 1)`,
`map`/`collect` transforms and
`iter().max().unwrap()` in the
properties. No gap was hit and no silent
workaround is hidden anywhere. The fold
seeds the running maximum at `0`, which
the constraints (`nums[i] >= 1`) make a
safe sentinel: the first element is
always a record, and the empty array
answers `0`.

All three arms print the same 3 lines:
the two examples above plus `[1]`,
`[5, 4, 3, 2, 1]`, `[3, 3, 3]`,
`[2, 1, 2]`, `[2, 3, 1, 3]`,
`[10, 1, 2, 3]`, `[1, 3, 2, 3, 2, 4]`,
`[5, 1, 4, 2, 3]`, `[1, 2, 2, 1, 2]`,
`[200000, 1, 200000]`, `[]` (out of
constraint, answer `0`) and
`[7, 7, 6, 7, 6, 7]`, in order:
`3 3 1 1 3 2 3 1 4 1 4 2 0 4`; a big
case, 20 values in `1..=20` from the LCG
(seed `1234567`) (`big case: checksum
5`, the answer itself folded from `0`)
-- long enough to be interesting, short
enough that the brute arm's `2^19`
partitions stay feasible on the
identical generation; and 1000 random
cases from the LCG (seed `3523`: length
in `1..=12` drawn first, then values in
`1..=5`, the small values forcing plenty
of ties) (`1000 random cases: checksum
524460031`). The checksum folds in each
answer as `check = (check * 131 + got) %
1000000007`. `make_non_decreasing.py`
mirrors the ★ arm (the running-maximum
fold) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
memoized recursion over `(index,
previous segment maximum)` -- from an
index, try every end for the next
segment, extending its maximum as the
end grows, taking a segment only when
its maximum is at least the previous
segment's and the rest of the array is
itself partitionable above it (a suffix
that cannot be partitioned answers a
large negative sentinel, so dead ends
never count). No record counting (the
star arm), no stack merging (the
solution arm), no cut masks (the brute
arm). 1000 random cases from the LCG
(seed `3523`, the same generation as the
harness: length in `1..=12`, values in
`1..=5`).

| | property |
|---|---|
| P1 | the three arms equal the memoized-recursion oracle |
| P2 | the answer is between 1 and n |
| P3 | the answer is n exactly when the array is already non-decreasing |
| P4 | the answer is 1 exactly when the first element is the unique global maximum |
| P5 | sorting ascending answers n; sorting descending answers the frequency of the maximum |
| P6 | shifting every value up by 10, or scaling by 3, changes nothing |
| P7 | appending a global maximum adds exactly one; appending 0 adds none |
| P8 | doubling the array adds the frequency of the maximum |
| P9 | dropping the last element drops the answer by at most one |
| P10 | a constant array answers n; a strictly decreasing one answers 1 |
| P11 | prepending 0 adds exactly one |
| P12 | squaring every value changes nothing |
| P13 | the empty array answers 0 on every arm |
| P14 | the arms agree |

All 23,000 checks pass: `1000 cases:
checksum 524460031, 23000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 100 arrays
of length `200000` (the constraint
maximum) with values in `1..=200000`
from the LCG (seed `3523`), folding each
array's answer into the checksum. The
star arm is O(n) with a tiny constant,
so the workload needs tens of millions
of elements -- 20 million here -- before
the fold is measurable at all. Every
implementation prints `100 arrays:
checksum 808493908`; that sink was
verified identical across the Kara, Rust
(including the overflow-checks twin), C
and Python mirrors, and `bench.sh`
checks the compiled Kara sink against
the mirrors before timing. Generation is
inside the timed region for every
implementation; it draws the same 20
million values the fold then scans, so
generation and fold are the same order
of work. The Go mirror is written but
untested -- no Go toolchain run for it.

BENCHTAB

Measured by hand under the build lock (load about 1.9, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 42 ms, Rust 63 ms (47 ms overflow-checks), C 62 ms, Python 8.31 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
