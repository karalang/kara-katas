# 3722. Sum of K Subarrays With Length at Least M

Given an integer array `nums` and
integers `k` and `m`, return the
maximum total sum of exactly `k`
non-overlapping subarrays, each of
length at least `m`.

```
nums = [1,2,-1,3,3,4], k = 2, m = 2 -> 13
nums = [-10,3,-1,-2], k = 4, m = 1 -> -10
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= nums.length <= 2000`,
`-10000 <= nums[i] <= 10000`,
`1 <= m <= 3`, and `k * m <=
nums.length`. Each arm takes
`nums: ref Vec[i64]`, `k: i64` and
`m: i64` and returns `i64` (Solution as
`Solution.sum_of_k_subarrays`, brute as
`sum_of_k_subarrays_brute`).

The traps are answering 0 or a single
best subarray when every value is
negative -- exactly `k` segments are
forced, however bad, so
`[-10,3,-1,-2]` with `k = 4, m = 1`
answers -10, not 3 -- letting segments
overlap or shrink below `m`, and
forgetting that a segment may stretch
over a negative dip to reach later
positives, or must stretch when
`k * m == n` leaves exactly one
placement. The answer is bounded by
`2000 * 10000` in magnitude, so a
sentinel of `-400000000000000` for
"not yet placeable" can never collide
with a real total.

## Approaches

The star arm builds prefix sums and
runs a DP over segment count:
`prev[i]` is the best total of the
segments placed so far inside the first
`i` elements. In each of the `k`
rounds, `cur[i]` either skips element
`i - 1` or ends the new segment at
`i`; a segment starting at `s <= i - m`
contributes `prev[s] + prefix[i] -
prefix[s]`, so a running best of
`prev[s] - prefix[s]`, updated with
the newly eligible `s = i - m` as `i`
grows, gives every ending candidate in
O(1). The Solution arm runs the same
segment-count DP but places every
segment explicitly: for each end it
tries every start `s` with
`s + m <= end`, with no running best.
The brute arm transcribes the
definition: choose the start and end
boundaries of the first remaining
segment, sum its elements one by one,
recurse on the rest, and keep the best
total over every choice. The
differential oracle places the last
segment by its length, adding
`nums[i-len..i]` element by element to
the best total for one fewer segment --
no prefix sums, no running best, no
boundary choice, no recursion.

| file | mechanism |
|---|---|
| `sum_of_k_subarrays_with_length_at_least_m.kara` ★ | prefix sums; segment-count DP with running best of `prev[s] - prefix[s]`; `O(n k)` |
| `sum_of_k_subarrays_with_length_at_least_m_solution.kara` | segment-count DP trying every segment start for every end; `O(n^2 k)` |
| `sum_of_k_subarrays_with_length_at_least_m_brute.kara` | literal recursion over segment start/end boundaries, elements summed one by one; exponential in `k` |
| `differential.kara` | three arms against a last-segment-by-length oracle; structured cases, every sequence of length <= 7 over {-2, 0, 3} × every valid (k, m) in 1..3, 200 big cases, 1000 random cases, n = 2000 scale cases |

Idiomatic probing notes.
`Vec.filled(n + 1, neg)` DP tables with
indexed assignment, plain recursion
over boundary choices, a variadic
`max(best, cand)` (probed in a copy of
the star arm: checks and runs
byte-identical), and `shown.join(" ")`
were probed with `karac check` and runs
and work as written; the kata needed no
workaround (classification: none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-c, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm in
`/tmp` with likely user mistakes
introduced. Four probes were run.
(1) Python `float('-inf')` for the
sentinel: `error[E0001]: Unterminated
character literal` -- accurate about
the single quotes, but `karac fix`
reports no fixable diagnostics and
nothing names the i64 sentinel the DP
actually wants; with double quotes,
`float("-inf")` draws `error[E0100]:
undefined name 'float': a number is
read from text with `s.parse()` ...
infinity is `f64.INFINITY`` -- again no
machine-applicable fix, and following
the hint would still leave an `f64`
where an `i64` total belongs.
(2) Python list-multiplication DP fill
`[0] * (n + 1)`: `error[E0208]: type
'Vec[i64]' does not implement trait
Mul; there is deliberately no `impl
Mul for Vec[T]` -- use `a.extend(b)`
to append b's elements to a` -- the
extend advice answers a different
intent (appending, not filling) and
never names `Vec.filled(n + 1, 0)`, the
spelling this kata uses; `karac fix`
reports no fixable diagnostics.
Unfiled actionable gap candidate (no
duplicate found in the bug ledger or
the prepared kata-gap rows, checked
2026-12-30): a `[x] * n` fill-shaped
`Vec * i64` error should name
`Vec.filled(n, x)`, the way the
`String * n` error already names
`repeat`. (3) Python `len(nums)`:
`error[E0100]: undefined name 'len':
`len` is a method: `v.len()`` -- fix
rewrote to `nums.len()`, recheck clean.
(4) Variadic `max(best, cand)` is not
a mistake at all: it checks and runs
identical (see idiomatic probing
above). Gaps filed: none; duplicate:
none; unfiled: the `Vec.filled` hint
candidate in (2).

All three arms print the same 3 lines:
the structured cases `13 -10 5 -5 6 6
-3 -6 20 10 4 12 0 4 8 8 3 8 -8 18
-10 30`, a big case of 200 arrays of
length 18 with values in -9..9, `m` in
1..3 and `k` in 1..3 (LCG seed 3722;
answers range 0..77) (`big case:
checksum 365179196`), and 1000 random
cases (length 3..12, values in -6..6,
`m` in 1..3, `k` in 1..min(4, len/m),
seed fresh; 164 answers negative)
(`1000 random cases: checksum
472641558`). The checksum fold
normalizes negative answers into
`0..1000000007` so every language
agrees. `sum_of_k_subarrays_with_length_at_least_m.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is at most the sum of the positive elements and at least `k * m * min(nums)` |
| P6 | the LeetCode examples and structured cases: 13, -10, 5, -5, 6, 6, -3, -6, 20, 10, 4, 12, 0, 4, 8, 8, 3, 8, -8, 18, -10, 30 |
| P7 | exhaustive sequences of length <= 7 over {-2, 0, 3} crossed with every valid (k, m), k and m in 1..3 |
| P8 | the 200 big cases fold to 365179196, answers ranging 0..77 |
| P9 | the 1000 random cases fold to 472641558 |
| P10 | 164 of the random answers are negative |
| P11 | the star arm is deterministic |
| P12-P15 | n = 2000: all ones with k = 100, m = 3 answer 2000 (star), all ones with k = 2, m = 3 answer 2000 (Solution), all minus ones with k = 10, m = 3 answer -30 (star), alternating 5, -1 with k = 1, m = 1 answers 4001 (star), twelve -2s with k = 4, m = 3 answer -24 (brute exact cover) |

All 160,985 checks pass: `1000 cases:
checksum 472641558, 160985 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 300 cases
generated in the loop, each 1000 values
in -10..10, then `m` in 1..3 and `k` in
1..20 drawn after the values, LCG
seeded 3722 continuing across cases;
generation is inside the timed region.
Every implementation prints `300 cases:
checksum 717240891`, verified on Kara
(`karac check`, `karac run` and the
built binary), Rust (with and without
overflow checks), C and Python.
`bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~3.6 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 17 ms |
| Rust (`rustc -O`) | 15 ms |
| Rust (`rustc -O`, overflow-checks) | 16 ms |
| C (`clang -O3`) | 15 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.29 s |
