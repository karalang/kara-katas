# 3205. Maximum Array Hopping Score I

Given an array `nums`, get the **maximum** score starting
from index 0 and **hopping** until you reach the last
element of the array. In each hop, you can jump from index
`i` to any index `j > i`, and you get a score of
`(j - i) * nums[j]`.

```
nums = [1,5,8]            ->  16
nums = [4,5,2,8,9,1,3]    ->  42
```

**Constraints:** `2 <= nums.length <= 10^3`;
`1 <= nums[i] <= 10^5`.

The kata keeps the statement's shape: each arm is
`fn maximum_array_hopping_score_i(nums: Vec[i64]) -> i64`
(the solution arm as
`Solution.maximum_array_hopping_score_i`; the brute arm as
`maximum_array_hopping_score_i_brute`). Values are `i64` for
uniformity with the rest of the corpus, even though the
statement's bounds cap the score below `10^8`.

The whole problem turns on one reading: a hop from `i` to
`j` earns one copy of `nums[j]` for every unit step it
spans, so the score is a sum over the `n - 1` unit steps,
where the step ending at position `i` is paid at the value
of whichever landing index the hop covering it ends on --
some `j >= i`. That step's best possible rate is the suffix
maximum `max(nums[i..])`, and all of those rates are
achievable at once by hopping only onto suffix records.
`nums[0]` is never read: no hop lands on the start.

## Approaches

| file | mechanism |
|---|---|
| `maximum_array_hopping_score_i.kara` ★ | suffix-maximum greedy: one right-to-left pass over `nums[1..]` accumulating the running maximum, which is exactly the per-step rate the unit-step reading prices |
| `maximum_array_hopping_score_i_solution.kara` | the Solution template's arm: suffix-record segments -- collect the indices where the suffix maximum changes as `(index, value)` pairs on a stack, then charge each record for its whole segment of steps at once instead of step by step |
| `maximum_array_hopping_score_i_brute.kara` | quadratic DP over every possible last hop: `dp[i]` is the best score reaching `i`, priced against every `j < i` as `dp[j] + (i - j) * nums[i]`; no suffix structure used at all |
| `differential.kara` | the three arms against a subset-enumeration oracle, eight more properties |

Idiomatic probing notes. Everything natural here works as
written. The star arm's reverse pass is
`for i in (1..nums.len()).rev()` with `best.max(nums[i])`;
the iterator spelling
`nums.iter().skip(1).rev().fold((0, 0), ...)` with a tuple
accumulator also checks and runs, as do
`nums.iter().skip(1).max()` (an `Option`, `Some(9)` on the
second example) and `records.last()` on the solution arm's
`Vec[(i64, i64)]` stack (`Some((4, 9))`). The brute's table
is `Vec.filled(n, 0)`, and the differential's oracle uses
bitmask enumeration (`1 << (n - 2)`, `(mask >> (i - 1)) & 1`)
directly. Tuple destructuring of a stack entry,
`let (index, value) = records[k];`, works in the segment
charge. No feature gap found; nothing here needs a ledger
row.

All three arms print the same 3 lines: the examples above
plus `[2, 1]`, `[1, 1, 1, 1]`, `[5, 4, 3, 2, 1]`,
`[1, 2, 3, 4]`, `[10, 1, 100]` and `[3, 100000]`
(`16 42 1 3 10 12 200 100000`); a big case, one array of
4000 values `(i % 1000) + 1` for `i` in 1..4000, whose
suffix maximum is 1000 for every step but the last
(`big case: n=4000, score 3998001`); and 2000 random arrays
from the LCG (2..21 values in 1..100000) (`2000 random
cases: checksum 232674762`). Every checksum folds each
score in as `check = (check * 131 + score) % 1000000007`.
`maximum_array_hopping_score_i.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal oracle (enumerate every subset of the intermediate
indices as a hop sequence's landing set and score each
sequence hop by hop as the statement defines it -- no
suffix maximum, no DP table). 1500 random cases from the
same LCG family as the harness (2..13 values in 1..1000,
small enough for the oracle's enumeration).

| | property |
|---|---|
| P1 | the three arms equal the subset-enumeration oracle |
| P2 | the direct hop and the step-by-step walk bound the score below; every step at the largest landing value bounds it above |
| P3 | scaling the values scales the score |
| P4 | `nums[0]` is never read: replacing it changes nothing |
| P5 | appending a landing helps by at least the final unit hop onto it |
| P6 | a constant array pays the constant per step |
| P7 | a strictly decreasing array: the step-by-step walk is optimal |
| P8 | a strictly increasing array: the direct hop is optimal |
| P9 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum 715647920,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10000 random arrays from the
LCG (800..1200 values in 1..100000), folding each score
into the checksum. Every implementation prints `10000
random cases: checksum 128285842`; that sink was verified
identical across the Kara, Rust, C and Python mirrors. The
C mirror keeps each array in a fixed stack buffer where
the others allocate a fresh Vec per case, which is C's
usual small edge in this corpus. Generation is inside the
timed region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average about
2.0-2.7, sibling katas benching on the same VM, so the
medians are soft -- plain Rust came out slower than its
overflow-checks twin, which is noise, not signal), one
warmup run then medians of 5 runs: Kara 47 ms, Rust 83 ms
(48 ms with overflow checks on), C 33 ms, and Python
5.03 s (median of 3). Ten million LCG draws and Vec pushes
dominate the compiled times, which is why Kara and the
equal-safety Rust twin cluster together while C's stack
buffer pulls ahead. The Go mirror is written but untested
-- no Go toolchain on this machine.
