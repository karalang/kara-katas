# 3409. Longest Subsequence With Decreasing Adjacent Difference

Given an array `nums`, return the length of the longest
subsequence whose absolute differences between
consecutive elements form a non-increasing sequence:
for a subsequence `seq[0], seq[1], ..., seq[m]`,
`|seq[1] - seq[0]| >= |seq[2] - seq[1]| >= ... >=
|seq[m] - seq[m - 1]|`. A subsequence of length one or
two is always valid.

```
nums = [16, 6, 3]              ->  3
nums = [6, 5, 3, 4, 2, 1]      ->  4
nums = [10, 20, 10, 19, 10, 20] ->  5
```

**Constraints:** `2 <= nums.length <= 10^4`;
`1 <= nums[i] <= 300`.
Each arm is
`fn longest_subsequence(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.longest_subsequence`;
the brute arm as `longest_subsequence_brute`). The arms
also handle the out-of-constraint empty and singleton
arrays, returning 0 and 1.

The small value bound is the load-bearing constraint:
there are only 300 possible values and 300 possible
differences, so the star arm's state is value ×
difference rather than position × position, and its
cost does not grow with `n` beyond a factor of 300 per
element.

## Approaches

| file | mechanism |
|---|---|
| `longest_subsequence_with_decreasing_adjacent_difference.kara` ★ | DP by value and difference with a suffix maximum over the difference: `dp[v][d]` (stored flat as `dp[v * 300 + d]`) is the longest valid subsequence ending at an already-seen occurrence of `v` whose last adjacent difference is at least `d`, with a lone seen value counting as 1 at every `d`. For the current `x`, walking `d` from 299 down maintains the suffix maximum of the exact-difference candidates from predecessors `x - d` and `x + d`, and `dp[x][d]` is raised to it in place — safe because the only predecessor in row `x` itself is `d = 0`, read before it is written, last. O(n · 300) time, O(300 · 300) space |
| `longest_subsequence_with_decreasing_adjacent_difference_solution.kara` | the Solution template's arm: DP over index pairs, `dp[i][j]` (flat as `dp[i * n + j]`) the longest valid subsequence whose last two picks are exactly `nums[i]` and `nums[j]`. For each middle index `i`, `dp[k][i]` over `k < i` is folded into a suffix maximum over the previous difference `\|nums[i] - nums[k]\|`, so each `dp[i][j]` is read off that suffix at the new difference in O(1). O(n² + n · 300) time, O(n²) space |
| `longest_subsequence_with_decreasing_adjacent_difference_brute.kara` | enumerate subsequences by include/skip recursion over positions, carrying the last picked value, the cap the next difference must not exceed, and the length so far; the include branch goes first and a node is pruned when taking every remaining element could not beat the incumbent. O(2^n) in general, so the random cases stay small, but the include-first bound makes the structured big case linear |
| `differential.kara` | the three arms against a memoised forward-extension oracle (from a picked index and a difference cap, scan every later element within the cap and recurse), nine more properties |

Idiomatic probing notes. The one gap: there is no
index-built vector constructor — `Vec.filled_with`
does not exist (probed: `error[E0236]: no associated
function 'filled_with' on type 'Vec'`), so the
alternating big case and the random arrays are built
as `(0..n).map(|i| ...).collect()` (ledger row
B-2026-12-24-12). A fixed-size table
is also not the natural spelling here: `[i64; 4]` is
rejected with a helpful `error[E0001]` pointing at
`Array[i64, 4]`, which works (probed, with `0..=3`
and `.len()`), but a 301 × 300 literal is not
writable, so the table is a flat `Vec.filled`. The
nested form `Vec.filled(301, Vec.filled(300, 0))`
also checks and its rows are independent (probed),
but the flat table is what the harness runs at speed
under the interpreter. Everything else probed is
there: `(x - y).abs()` and even `x.abs_diff(y)`,
`x.max(y)`, `(0..300).rev()`, `nums.clone()` with
`push`, slices `nums[1..].to_vec()` and
`nums[0..n - 1].to_vec()`, and
`nums.iter().map(|x| x + 10).collect()`. Two
ownership spellings are worth recording: a bare
`Vec[i64]` parameter borrows, so `nums.clone()` at
such a call site draws a `redundant_clone` warning
(the differential arm passes `nums` directly), and a
`ref Vec[i64]` parameter is written without `ref` at
the call site (`error[E0001]` if written), while a
`mut ref` incumbent is forwarded as `mut best`.
`karac fmt --check` would collapse the harness's
shown-case list onto one line, exactly as it would
for the neighbouring katas; the list stays in the
pattern's one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `[]`, `[42]`, `[1, 300]`, `[300, 1]`,
`[7, 7, 7, 7]`, `[1, 2, 3, 4, 5]`, `[5, 4, 3, 2, 1]`,
`[1, 10, 2, 9, 3, 8]`, `[10, 1, 9, 2, 8, 3]`,
`[1, 100, 2, 3, 4]`, `[3, 1, 2]`, `[1, 3, 2]`,
`[2, 1, 3]`, `[300, 1, 300, 1]` and
`[1, 1, 2, 2, 3, 3]`
(`3 4 5 0 1 2 2 4 5 5 6 6 5 3 3 2 4 4`); a big case
of 1000 alternating extremes `1, 300, 1, 300, ...`,
where every adjacent difference is 299 and the whole
array is valid (`big case: 1000`) — chosen so all
three arms can run it: the star sweeps 1000 · 300
states, the solution arm's pair table is 1000 × 1000,
and the brute arm's include-first walk reaches the
full length immediately, after which its
remaining-length bound prunes every skip branch; and
2000 random cases from the LCG (length 2..13, values
from `1..=m` for `m` in 1..6, small enough for the
brute arm to enumerate, with frequent equal values
and small differences)
(`2000 random cases: checksum 661317454`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`longest_subsequence_with_decreasing_adjacent_difference.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a memoised forward-extension oracle: from a picked
index `i` with difference cap, scan every later `j`
whose difference from `nums[i]` is at most the cap and
recurse with that difference as the new cap, maximising
over the first pick at cap 300. No arm works forwards
from a picked index. 1500 random cases from the LCG
(length 2..10, values from `1..=m` for `m` in 1..5).

| | property |
|---|---|
| P1 | the three arms equal the forward-extension oracle |
| P2 | bounds: at least 2 (any pair is valid), at most `n` |
| P3 | appending a copy of the last element adds at most one and never hurts |
| P4 | translation invariance: shifting every value by 10 changes nothing |
| P5 | reflection invariance: `v -> 301 - v` changes nothing |
| P6 | a constant array of length `n` answers `n` |
| P7 | alternating extremes of length `n` answer `n` |
| P8 | dropping the last element loses at most one and never gains |
| P9 | dropping the first element loses at most one and never gains |
| P10 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum
803054974, 19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 8 queries from the LCG,
each of length 10000 (the constraint maximum) with
values in 1..300, so every call sweeps 10000 · 300
difference states, folding each answer into the
checksum. Every implementation prints
`8 queries: checksum 255862622`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 0.9 at the start and 1.3 at the end, so the
medians are soft), one warmup run then medians of 5
runs: Kara 140 ms, Rust 129 ms, C 119 ms, and Python
8.0 s (median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
