# 3469. Find Minimum Cost to Remove Array Elements

Given an integer array `nums`, remove all elements by
performing one of the following operations at each
step until `nums` is empty: choose any two elements
from the first three elements of `nums` and remove
them, at a cost of the maximum of the two removed; or,
if fewer than three elements remain, remove all the
remaining elements in a single operation, at a cost of
the maximum of the remaining elements. Return the
minimum cost required to remove all the elements.

```
nums = [6,2,8,4]     ->  12
nums = [2,1,3,3]     ->  5
```

**Constraints:** `1 <= nums.length <= 1000`;
`1 <= nums[i] <= 10^6`. Each arm is
`fn min_cost(nums: Vec[i64]) -> i64` (the solution arm
as `Solution.min_cost`; the brute arm as
`min_cost_brute`), keeping LeetCode's own method name
(`minCost`) for the question.

## Approaches

The state compresses: after each operation the
remaining array is one leftover element `nums[first]`
followed by the untouched suffix `nums[i..]`, with
`first < i` and `i` odd. Removing two of `nums[first]`,
`nums[i]` and `nums[i + 1]` advances `i` by 2 and
leaves `first` as `i + 1`, `i` or the old `first`
respectively; when `i >= n` only the leftover remains,
and when `i == n - 1` it is removed together with the
last element.

| file | mechanism |
|---|---|
| `find_minimum_cost_to_remove_array_elements.kara` ★ | bottom-up DP over the `(first, i)` state with two rolling rows indexed by `first`: seed the terminal layer (for odd `n`, `i + 2 = n`, the leftover alone; for even `n`, `i + 2 = n - 1`, the leftover paired with `nums[n - 1]`), then build each layer from the `i + 2` layer trying the three pair removals; O(n^2) time, O(n) space |
| `find_minimum_cost_to_remove_array_elements_solution.kara` | the Solution template's arm, top-down recursion on the same `(first, i)` state, memoized in a flat table indexed by `first * (n + 1) + i` with `-1` for uncomputed, taking the minimum of the three pair removals; O(n^2) time and space, recursion depth about `n / 2` |
| `find_minimum_cost_to_remove_array_elements_brute.kara` | the statement read literally, no state compression and no memo: keep the remaining elements as an explicit list, remove each of the three pairs among the first three in turn (building the shortened list with an `enumerate().filter(...).map(...).collect()`), and remove fewer than three together for their maximum; exponential, about `3^(n/2)` lists |
| `differential.kara` | the three arms against a subset-DP oracle over the bitmask of elements still present, ten more properties |

Idiomatic probing notes. One gap-shaped diagnostic:
the Rust-idiomatic
`[cand1, cand2, cand3].iter().min().copied().unwrap_or(0)`
does not compile --
`error[E0236]: no method 'copied' on type 'Option': an
Option[ref T] copies its item out with .cloned()
(library/core-types.md), and for a Copy item opt ?? d
reads it or a default`. The suggested `.cloned()` form
is what the solution arm uses, and it works as
written. Everything else probed worked with no
diagnostics: the star arm's
`(1..top + 1).rev().step_by(2)` descending odd layers,
`Vec.filled` rolling rows and chained
`cand1.min(cand2).min(cand3)`, the brute arm's
tuple-destructuring closures in
`enumerate().filter(|(idx, _x)| ...).map(|(_idx, x)| x)`,
`nums.iter().max().unwrap_or(0)` for the fewer-than-
three case, and the differential oracle's bit
operations (`1 << n`, `mask & (1 << idx)`,
`mask & ~(1 << a) & ~(1 << b)`). One ownership
diagnostic while writing the differential's greedy
strategy: binding `let mut rest = nums;` and later
assigning an owned `Vec[i64]` to it gave
`error[E0200]: rest is a ref Vec[i64] (it was bound to
a borrow), so it cannot hold this owned Vec[i64]`;
binding `nums.clone()` instead is the fix the
diagnostic itself suggests. No other feature gap
found; nothing here needs a ledger row beyond the
`.copied()` note above. Ledger row B-2026-12-05-4
cites this kata.

All three arms print the same 3 lines: the examples
above plus `[5]`, `[5,9]`, `[9,5]`, `[1,2,3]`,
`[3,2,1]`, `[1,100,2,3]`, `[100,1,1,1]`, `[7,7,7,7]`,
`[1,2,3,4,5]`, `[5,4,3,2,1]`, `[1000000,1,1000000]`,
`[2,1,3,3,2,1]`, `[10,9,8,7,6,5]` and `[1,1000000]`,
separated by ` | ` (`12 | 5 | 5 | 9 | 9 | 4 | 4 |
102 | 101 | 14 | 9 | 9 | 1000001 | 7 | 24 |
1000000`); a big case, `n = 18` with
`nums[i] = ((i * 2654435761) % 1000000) + 1` (18 keeps
the brute arm's enumeration feasible), answering
`5246323`; and 2000 random cases from the LCG (`n` in
`1..14`, small enough for the brute arm, values in
`1..1000000`, within the constraints) (`2000 random
cases: checksum 442561955`). The checksum folds in
each answer as `check = (check * 131 + got) %
1000000007`.
`find_minimum_cost_to_remove_array_elements.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a subset-DP oracle: DP over the bitmask of elements
still present, in their original order, where the
first three set bits are the only elements an
operation may touch and removing a pair clears its
two bits -- no `(first, i)` state compression. 1500
random cases from the LCG (`n` in `1..12`, values in
`1..20`, so duplicates and ties are common). Writing
`ops` for the number of operations, `(n + 1) / 2`:

| | property |
|---|---|
| P1 | the three arms equal the subset-DP oracle |
| P2 | the answer is at least the maximum element |
| P3 | the answer is at most `ops` times the maximum element |
| P4 | scaling every value by 3 scales the answer by 3 |
| P5 | adding 4 to every value adds `4 * ops` |
| P6 | a constant array pays the constant once per operation |
| P7 | one element costs itself; two cost their maximum |
| P8 | raising one element by 5 raises the answer by 0..5 |
| P9 | three elements cost their maximum plus their minimum |
| P10 | the always-remove-the-first-two strategy never beats the answer |
| P11 | the arms agree |

All 22,500 checks pass: `1500 cases: checksum
38683661, 22500 checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer.

## Benchmarks

The bench runs the ★ arm on 40 random arrays of
`n = 1000` from the LCG (values in `1..1000000`), `n`
at the constraint maximum so each case runs about
`n^2 / 4` DP states, folding each answer into the
checksum. Every implementation prints `40 random
cases: checksum 622959683`; that sink was verified
identical across the Rust, C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against the
mirrors before timing. Generation is inside the timed
region for every implementation; per case the
generation loop is 1,000 LCG steps against about
250,000 DP states, so generation is a small fraction
of the work. The Go mirror is written but untested --
no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 2.2-2.6, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python median of 3): Kara 33 ms, Rust 82 ms (87 ms overflow-checks), C 28 ms, Python 9.84 s. Sink verified identical across Kara, Rust, C and Python mirrors. Go mirror written but untested -- no Go toolchain on this machine.

