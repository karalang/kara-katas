# 3507. Minimum Pair Removal to Sort Array I

You are given an array `nums`. Repeatedly
perform the following operation until the
array is non-decreasing:

- Select the adjacent pair with the
  **minimum sum** in `nums`. If multiple
  such pairs exist, choose the **leftmost**
  one.
- Replace the pair with its sum.

Return the **number of operations** needed
to make the array non-decreasing.

```
nums = [5,2,3,1] -> 2
nums = [1,2,2]   -> 0
```

**Constraints:** `1 <= n == nums.length <=
50`; `-1000 <= nums[i] <= 1000`. Each arm is
`fn minimum_pair_removal(nums: ref Vec[i64])
-> i64` (the solution arm as
`Solution.minimum_pair_removal`; the brute
arm as `minimum_pair_removal_brute`),
keeping LeetCode's own method name
(`minimumPairRemoval`) for the question. The
arms also handle the out-of-constraint empty
array (answer 0). Every element ever formed
is a sum of a contiguous block of the input,
so values stay within `[-50000, 50000]` and
`i64` is never stressed.

## Approaches

The process is fully deterministic: at each
step the pair to merge is forced (smallest
adjacent sum, leftmost on ties), each merge
shrinks the array by one, and a single
element is non-decreasing, so the answer is
between 0 and `n - 1` and is 0 exactly when
the input is already non-decreasing. The
three arms differ in how they find each
forced pair and how they know when to stop.

| file | mechanism |
|---|---|
| `minimum_pair_removal.kara` ★ | simulate idiomatically: while `not a.is_sorted()`, merge the pair at `(0..a.len() - 1).min_by_key(\|i\| a[i] + a[i + 1])` (`min_by_key` keeps the first minimum, which is the leftmost tie rule), folding the right element into the left and `remove`-ing it; O(n^2) time, O(n) space |
| `minimum_pair_removal_solution.kara` | the Solution template's arm: a doubly linked list over the original positions, a smallest-first `PriorityQueue` of `(sum, left, right)` entries (a merged node keeps its left position, so ids increase along the list and tuple order breaks sum ties leftmost; stale entries are rejected by alive/neighbour/sum checks), and a running descent count so the loop stops at zero descents without rescanning; O(n log n) time, O(n) space |
| `minimum_pair_removal_brute.kara` | the statement literally, recursively: a hand loop tests non-decreasingness, a hand scan with strict `<` finds the leftmost minimum-sum pair, a brand-new array (prefix, merged sum, suffix) is built and the answer is one plus the recursion on it; no iterator adaptors, no in-place removal, no heap; O(n^2) time, O(n^2) space across the recursion |
| `differential.kara` | the three arms against a sort-based oracle (each round materializes `windows(2)` to test sortedness, sorts the `(pair sum, left index)` list and merges its head), thirteen more properties |

Idiomatic probing notes. The gaps are around
`windows`: it materializes a `Vec` of window
`Vec`s rather than yielding an iterator, so
the natural chained spellings are rejected.
`nums.windows(2).enumerate().min_by_key(...)`
gives ``error[E0236]: no method 'enumerate'
on type 'Vec': iterator adaptors/terminals
require an explicit `.into_iter()` — write
`nums.windows(2).into_iter().enumerate(...)` ``
and `nums.windows(2).all(|w| w[0] <= w[1])`
likewise gives ``error[E0236]: no method
'all' on type 'Vec': iterator
adaptors/terminals require an explicit
`.into_iter()` — write
`nums.windows(2).into_iter().all(...)` ``.
Adding `.iter()` fixes the method lookup but
binding the result of the chain in a `let`,
`let best = nums.windows(2).iter()
.enumerate().min_by_key(|p| p.1[0] + p.1[1]);`,
is rejected with ``error[E0200]: a reference
to a temporary outlives its statement
(core-semantics.md §5.5): the value this
`let` keeps borrows from a temporary that is
dropped at the `;`. Bind the temporary to a
variable first``. Binding the windows to a
variable first does work and its
`enumerate().min_by_key(...)` also keeps the
leftmost minimum, but it allocates a `Vec`
per window per round, so the star arm uses
the range `min_by_key` form above instead;
no silent workaround is hidden anywhere
else. Everything else probed worked as
written: `a.is_sorted()` (true for empty and
single-element arrays), `min_by_key` over a
range keeping the first minimum on ties,
`a.remove(i + 1)`, `a.windows(2)` with
`.iter().map(|w| w[0] + w[1])` and
`.iter().all(|w| w[0] <= w[1])`, `zip` with
`skip(1)` for pair sums, tuple ordering in
`PriorityQueue[(i64, i64, i64)]` seeded by
`PriorityQueue.new()` (smallest first) and
in `pairs.sort()` for the oracle,
`Vec.filled(n, true)` for the alive flags,
`(0..n).map(|i| i - 1).collect()` for the
linked-list arrays, `continue` for stale
heap entries, `Vec[Vec[i64]]` case literals
including an empty case, `(0..n).map(|i|
nums[n - 1 - i]).collect()` for reversal, and
elementwise `map(|x| *x * 3)` / `map(|x| 0 -
*x)` for the scaling and negation
properties.

All three arms print the same 3 lines: the
two examples above plus `[1]`, `[]`, `[2,1]`,
`[1,1]`, `[3,2,1]`, `[1,3,2]`, `[-5,-1,-4]`,
`[1000,-1000,1000,-1000]` (all three pair
sums tie at 0, so the leftmost merges
first), `[4,3,2,1]`, `[-1000,1000]`,
`[1000,-1000]` and `[2,2,1,1]`, in order
(`2 0 0 0 1 0 1 2 1 2 2 0 1 1`); a big case,
50 values (the constraint maximum length) in
`-1000..=1000` from the LCG (seed 1234567),
which merges all the way down to one element
and answers `big case: checksum 49`; and
1000 random cases from the LCG (seed 3507:
length in `1..=8` drawn first, then values
in `-5..=5`, so ties for the minimum pair
sum are frequent) (`1000 random cases:
checksum 375864102`). The checksums fold in
each answer as `check = (check * 131 + got %
1000000007) % 1000000007`.
`minimum_pair_removal.py` mirrors the ★ arm
(`min` over the pair indices, first minimum
kept) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a sort-based oracle: every round it
materializes the adjacent windows to test
sortedness, builds the list of `(pair sum,
left index)`, sorts it — the tuple order
puts the smallest sum first and breaks ties
by the leftmost index — and merges that pair
in place. No `min_by_key`, no heap or linked
list, no recursion. 1000 random cases from
the LCG (seed 3507, the same generation as
the harness: length in `1..=8`, values in
`-5..=5`).

| | property |
|---|---|
| P1 | the three arms equal the sort-based oracle |
| P2 | bounds: between 0 and `n - 1` |
| P3 | zero operations exactly when already non-decreasing |
| P4 | the sorted copy needs no operations |
| P5 | a constant array needs no operations |
| P6 | one element, and no elements, need no operations |
| P7 | two elements: one operation exactly when out of order |
| P8 | scaling every value by 3 leaves the answer unchanged |
| P9 | scaling every value by 0 leaves the answer 0 |
| P10 | appending 1000 (far above any subset sum here) leaves the answer unchanged |
| P11 | one step: an unsorted array costs one plus the answer after the first merge |
| P12 | the reversed array equals the oracle on the reversed array |
| P13 | the negated array equals the oracle on the negated array |
| P14 | the arms agree |

All 19,000 checks pass: `1000 cases: checksum
375864102, 19000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 6000 random
cases of 50 values in `-1000..=1000` from
the LCG (seed 3507), folding every answer
into the checksum. Every implementation
prints `6000 random cases: checksum
232483616`; that sink was verified identical
across the Kara, Rust (including
overflow-checks), C and Python mirrors, and `bench.sh` checks
the compiled Kara sink against the mirrors
before timing. Generation is inside the
timed region for every implementation; per
case it draws 50 values and then simulates
the merges (typically nearly all 49 of them
at this length and value range), so the
simulation dominates. The Go mirror is written
but untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.8--3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 25 ms, Rust 19 ms (24 ms overflow-checks), C 38 ms, Python 2.28 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
