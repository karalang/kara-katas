# 3727. Maximum Alternating Sum of Squares

Given an integer array `nums`, you may
rearrange its elements in any order.
The alternating score of a rearrangement
`arr` is
`arr[0]^2 - arr[1]^2 + arr[2]^2 - arr[3]^2 + ...`.
Return the maximum possible alternating
score after rearranging.

```
nums = [1, 2, 3] -> 12
nums = [1, -1, 2, -2, 3, -3] -> 16
```

This is a public problem; the statement,
examples and constraints were verified
against public mirrors of the LeetCode
problem (algo.monster/liteproblems/3727
and others, checked 2027-01-01).
Constraints: `1 <= nums.length <= 10^5`
and `-4 * 10^4 <= nums[i] <= 4 * 10^4`.
Each arm takes `nums: ref Vec[i64]` and
returns `i64` (Solution as
`Solution.max_alternating_sum`, brute as
`max_alternating_sum_brute`).

There are `ceil(n / 2)` even indices
(added) and `floor(n / 2)` odd indices
(subtracted), and squaring erases each
element's sign, so the whole problem is
choosing which squares are added: the
largest `ceil(n / 2)` of them, with the
smallest `floor(n / 2)` subtracted. The
traps are sorting `nums` itself instead
of the squares -- a large negative
belongs in an added slot, not a
subtracted one, so `[-1, -2, -3]` answers
12 -- giving the extra slot to the
subtracted side on odd `n` (`[1, 2, 3]`
answers 12, not 6), alternating the
sorted squares `+ - + -` instead of
splitting them into two halves, and
accumulating in 32 bits: `10^5` squares
of 40000 overflow `i32` many times over,
so every value here is `i64`. The answer
is never negative.

## Approaches

The star arm sorts the squares ascending
and splits them at the middle: subtract
the smallest `floor(n / 2)`, add the
largest `ceil(n / 2)`. The Solution arm
never fully sorts: a three-way
(Dutch national flag) quickselect
partition rearranges the squares in place
until the smallest `floor(n / 2)` sit in
the first `floor(n / 2)` slots, then
subtracts that prefix and adds the rest;
the three-way partition is what keeps an
array of equal squares -- the worst case
for a two-way partition -- at one pass
instead of `O(n^2)`. The brute arm is
repeated extraction: scan for the largest
square not yet taken (a used-flag `Vec`
marks taken squares), add the first
`ceil(n / 2)` extractions and subtract
the rest, `O(n^2)`. The differential
oracle is a DP over how many added slots
have been filled, `dp[k]` the best signed
sum using `k` added slots among the
elements seen -- it never compares two
squares against each other at all.

| file | mechanism |
|---|---|
| `maximum_alternating_sum_of_squares.kara` ★ | sort squares ascending, subtract smallest half, add largest half; `O(n log n)` |
| `maximum_alternating_sum_of_squares_solution.kara` | three-way quickselect partition to split smallest/largest halves without sorting; `O(n)` average |
| `maximum_alternating_sum_of_squares_brute.kara` | repeated largest-remaining extraction with used flags; `O(n^2)` |
| `differential.kara` | three arms against a DP-over-added-slots oracle; structured cases, every array of length 1..6 over {-2, -1, 0, 1, 2}, 200 big cases, 1000 random cases, constraint-scale cases |

Idiomatic probing notes. Building a
`Vec[i64]` of squares from a
`ref Vec[i64]`, `sq.sort()`, struct
`Solution {}` with `impl Solution`,
in-place `Vec[i64]` swaps through a
temporary, `Vec[bool]` from
`Vec.filled(n, false)`, and
`Vec.filled(100000, 40000)` were probed
with `karac check` and runs and work as
written. The kata needed no workaround
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in this karac
(kara-wt-bugs-a, checked `--help`
2027-01-01); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm in
`/tmp` with likely user mistakes
introduced. Three probes were run, and
all three were repaired end to end.
(1) Python `len(nums)` for the loop
bound: `error[E0100]: undefined name
'len': `len` is a method: `v.len()``,
with a machine-applicable edit;
`karac fix` rewrites it to
`0..nums.len()` and the result checks
and runs byte-identical. (2) Python
power `nums[i] ** 2`:
`error[E0001]: `**` is Python's power
operator: Kāra has none, and raises a
number to a power with `x.pow(n)` ...`;
`karac fix` rewrites it to
`nums[i].pow(2)`, which checks and runs
byte-identical. (3) Python slice sums
`sum(sq[k:]) - sum(sq[:k])` in place of
the sign loop: two `error[E0001]:
`v[a:b]` is Python's and Go's slice:
Kāra slices with a range, `v[a..b]` ...`
diagnostics, and `karac fix` over its
passes rewrites the line to
`(sq[k..]).iter().sum() - (sq[..k]).iter().sum()`,
which also checks and runs
byte-identical -- the fix composes past
the first diagnostic to repair the
`sum(...)` spelling too. No misleads and
no failures: fix 3, mislead 0, fail 0.
Gaps filed: none; duplicate: none found
in the prepared kata-gap rows
(`ledger-kata-gaps-*.jsonl`, checked
2027-01-01); unfiled: none -- every
diagnostic already names a checking
spelling and `karac fix` applies it.

All three arms print the same 3 lines:
the structured cases `12 16 1 0 25 0 3 3
12 20 25 1600000000 0 3200000000 2000 0
49 1 19 79999`, a big case of 200
generated arrays of length 100 (values
`(draw % 1601 - 800) * 50`, so in
-40000..40000 in steps of 50; LCG seed
3727; answers range
29025975000..46927407500) (`big case:
checksum 654279217`), and 1000 random
cases (length 1..30, same value rule,
seed fresh; 923 answers exceed 10^9)
(`1000 random cases: checksum
361856915`). The checksum fold is
`((check * 131 + ans) % 1000000007 +
1000000007) % 1000000007`, so every
language agrees.
`maximum_alternating_sum_of_squares.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `0 <= answer <= sum of squares`, `sum of squares - answer` even, odd length answers at least the smallest square, sign-flip and reversal invariance |
| P6 | the LeetCode examples and structured cases: 12, 16, 1, 0, 25, 0, 3, 3, 12, 20, 25, 1600000000, 0, 3200000000, 2000, 0, 49, 1, 19, 79999 |
| P7 | every array of length 1..6 over {-2, -1, 0, 1, 2} (19530 arrays) |
| P8 | the 200 big cases fold to 654279217, answers ranging 29025975000..46927407500 |
| P9 | the 1000 random cases fold to 361856915 |
| P10 | 923 of the random answers exceed 10^9 |
| P11 | the star arm is deterministic |
| P12-P15 | constraint scale: 100000 copies of 40000 answer 0 (star), 99999 copies of -40000 answer 1600000000 (Solution), 2000 values alternating 40000/0 answer 1600000000000 (brute), length-1000 patterned case answers 403062410000 (oracle through `check_case`) |

All 187,787 checks pass: `1000 cases:
checksum 361856915, 187787 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 1000
cases generated in the loop, each an
array of length 1000 with values
`(draw % 1601 - 800) * 50` in
-40000..40000, LCG seeded 3727
continuing across cases; generation is
inside the timed region. Every
implementation prints `1000 cases:
checksum 639186852`, verified on Kara
(`karac check` and `karac run`), Rust
(with and without overflow checks), C
and Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2027-01-01 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; run under the kara-build.sh lock but VM load ~3.0-3.6 from parallel workers, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 37 ms |
| Rust (`rustc -O`) | 24 ms |
| Rust (`rustc -O`, overflow-checks) | 24 ms |
| C (`clang -O3`) | 173 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.03 s |
