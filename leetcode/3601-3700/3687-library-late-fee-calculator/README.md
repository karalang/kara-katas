# 3687. Library Late Fee Calculator

You are given an array `daysLate`, where each
element is how many days late one library
book is. The late fee for a book depends on
its tier: 1 day late costs 1, 2 to 5 days
late costs 2 per day late, and more than 5
days late costs 3 per day late. Return the
total late fee for all the books.

```
daysLate = [1, 3, 6] -> 25
daysLate = [4, 1, 7, 2] -> 34
```

In the first example the fees are 1 for the
1-day book, `2 * 3 = 6` for the 3-day book
and `3 * 6 = 18` for the 6-day book, totalling
25. In the second they are `2 * 4 = 8`, 1,
`3 * 7 = 21` and `2 * 2 = 4`, totalling 34.

This is a premium problem, and the statement
and examples here follow a secondary source,
not the LeetCode page itself. The constraints
were not readable from that source, so none
are stated here rather than guessed. Each arm
is `fn late_fee(days_late: ref Vec[i64]) ->
i64` (the solution arm as `Solution.late_fee`;
the brute arm as `late_fee_brute`). The arms
also answer inputs outside the statement's
domain, consistently in every arm: the empty
array answers 0, and a non-positive entry
(0 or negative days late) matches no tier and
contributes 0 -- the tier formula applies
only for `d >= 1`.

There is no interaction between books: each
fee depends only on that book's own days
late, so the total is just the sum of the
per-book tier prices. The only trap is the
tier boundaries. Exactly 1 day is its own
flat tier (1, not `2 * 1`), the middle tier
runs through 5 inclusive (`2 * 5 = 10`), and
6 days jumps to the top rate (`3 * 6 = 18`),
so one extra day across that boundary raises
a book's fee by 8 -- the largest single-day
increase anywhere in the schedule.

## Approaches

The star arm prices and sums in one iterator
chain: `iter().map(closure).sum()`, where the
block-bodied closure runs the tier chain --
exactly 1, then 2..5, then above 5, else 0
-- for each book. The Solution arm is the
same pricing as an explicit loop, adding each
book's fee to a running total with an
if / else-if chain. The brute arm maintains
no accumulator and no iterator: it recurses
over the index, answering the head book's fee
plus the total for the suffix after it, with
the empty suffix answering 0. The differential
checks all three against an independent
oracle that never prices a book: it aggregates
the input by tier -- the count of 1-day books,
and the count and day-sum of each other tier
-- and applies each tier's rate once to its
aggregate.

| file | mechanism |
|---|---|
| `late_fee.kara` ★ | `days_late.iter().map(\|d\| { tier chain }).sum()`; `O(n)` time, `O(1)` extra space |
| `late_fee_solution.kara` | the Solution template's arm: an explicit loop over `days_late.iter()` with an if / else-if tier chain accumulating into a running total; `O(n)` time, `O(1)` extra space |
| `late_fee_brute.kara` | literal recursion over the index: head book's fee plus the suffix total, no iterator and no accumulator; `O(n)` time, `O(n)` call-stack space |
| `differential.kara` | the three arms against an independent oracle (tier-count aggregation: `count1 + 2 * sum_mid + 3 * sum_high` -- no per-book pricing), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-domain inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`days_late.iter().map(|d| { ... }).sum()` in
the star arm -- a block-bodied closure whose
if / else-if / else chain yields the tier
price, with `*d` dereferencing the borrowed
element inside the closure -- plain iteration
with a mutable accumulator in the Solution
arm, and a recursive helper taking the array
by `ref` and an `i64` index in the brute arm,
plus `days.clone()`, `days.sorted()` and
tuple destructuring of the tier aggregates in
the differential, were all probed with
`karac check` and runs and work as written.
No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the two examples plus extras,
answers separated by ` | `: the examples
`[1, 3, 6]` and `[4, 1, 7, 2]`; the empty
array; each tier boundary alone (1, 2, 5 and
6, pinning the 5-to-6 jump from 10 to 18); 0
and -3, outside the statement's domain; three
1s; the whole middle tier `[2, 3, 4, 5]`;
three high-tier books `[6, 7, 8]`; one book
at every boundary `[1, 2, 3, 4, 5, 6]`; a lone
10; zeros mixed with a 1 and a 6; `[5, 6]`
across the boundary; a lone 100; and three
3s: `25 | 34 | 0 | 1 | 4 | 10 | 18 | 0 | 0 |
3 | 28 | 63 | 47 | 30 | 19 | 28 | 300 | 18`;
a big case of 200 deterministic cases, case
`t` of length `1 + t % 100` with element `i`
equal to `1 + (37 * t + 53 * i) % 30`, spanning
`1..30` so every tier is hit often (`big
case: checksum 370194216`); and 1000 random
cases from the LCG (seed `3687`: length
uniform in `1..20`, each element uniform in
`1..12`, so the 1-day tier is the rarest --
534 cases contain a 1, 884 a middle-tier
book, 957 a high-tier book, 493 all three
tiers, 54 are singletons and 78 are all
high-tier) (`1000 random cases: checksum
304516205`). Every checksum folds each case
total `x` as `check = (check * 131 + x) %
1000000007`. `late_fee.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it never
prices a book, but aggregates the input by
tier -- the count of 1-day books, and the
count and day-sum of the 2..5 and >5 tiers --
and applies each tier's rate once to its
aggregate, `count1 + 2 * sum_mid + 3 *
sum_high`, so no per-book fee is ever formed
-- no map-and-sum as in the star arm, no
accumulating loop as in the Solution arm, and
no recursion as in the brute arm. Cases are
1000 random cases from the LCG (seed `3687`,
the same generation as the harness), the 200
deterministic big cases, the structured
harness cases, and degenerate and
out-of-domain inputs (the empty array, 0 and
negative entries, the tier boundaries alone
and together, and a book 1000000 days late).
The checksum folds each oracle total as in
the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the total lies between the day-sum and three times it (every fee is 1 to 3 per day late) |
| P7 | the total lies between `n` and `36n` (each book costs at least 1 and at most 36) |
| P8 | the tier counts partition the input |
| P9 | appending a 1-day book adds exactly 1 |
| P10 | appending a middle-tier 4 adds exactly 8 |
| P11 | appending a high-tier 6 adds exactly 18 |
| P12 | appending a non-positive entry adds exactly 0 |
| P13 | reversing the input changes nothing |
| P14 | the case concatenated with itself costs exactly double |
| P15 | splitting the case in half, the halves' fees add to the total |
| P16 | the head book priced alone by the oracle, plus the tail, is the total |
| P17 | making the first book a day later strictly raises the total, by at most 8 (the 5-to-6 tier jump) |
| P18 | sorting the input changes nothing |
| P19 | the star arm is deterministic |
| P20 | each generated case is in the valid domain |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-domain inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | each tier, all three tiers together, singletons and all-high-tier inputs all actually occur among the random cases (534, 884, 957, 493, 54 and 78) |

All 19,699 checks pass: `1000 cases: checksum
304516205, 19699 checks over 3 arms: 0
failures`. The checksum folds each oracle
total as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded `3687`
(`state = (state * 1103515245 + 12345) %
2147483648`) continues across cases, and each
case is 100 elements, each element
`state % 30 + 1` after one LCG step, so values
span `1..30` and every fee tier is hit often.
Each case's total late fee folds into the sink
as `check = (check * 131 + total) %
1000000007`; generation is inside the timed
region for every implementation. Every
implementation prints `20000 cases: checksum
601644248`; that sink was verified on the Kara
bench source (`karac check` and `karac
__mir-run`), the C mirror (`clang -O3`, an
explicit tier-chain loop over a stack array)
the Rust mirror (`rustc -O`, with and without
overflow checks) and the Python mirror. The
Kara bench binary is built with `karac build
--release` (`bench.sh` generated by
`scripts/new-bench.sh`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1-2.8, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 20 ms |
| Rust (`rustc -O`) | 22 ms |
| Rust (`rustc -O`, overflow-checks) | 22 ms |
| C (`clang -O3`) | 16 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.82 s |
