# 3723. Maximize Sum of Squares of Digits

Given integers `num` and `sum`, return
the largest `num`-digit number (as a
string, leading digit non-zero) whose
digits add up to `sum` and whose
squares add up to as much as possible,
or `""` if no such number exists.

```
num = 2, sum = 3 -> "30"
num = 2, sum = 17 -> "98"
num = 1, sum = 10 -> ""
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= num <= 200000` and
`1 <= sum <= 2000000`. Each arm takes
`num: i64` and `sum: i64` and returns
`String` (Solution as
`Solution.maximize_sum_of_squares_of_digits`,
brute as
`maximize_sum_of_squares_of_digits_brute`).

Squares are convex: moving one unit
from a smaller digit to a larger digit
that is still below 9 raises the sum
of squares (the gain `2d + 1` grows
with `d`), so an optimum is as unequal
as possible -- as many 9s as the sum
allows, at most one partial digit, and
zeros everywhere else. Putting the 9s
first, then the partial digit, then
the zeros also makes it the largest
such number, which is what breaks ties
like `"98"` over `"89"`. The traps are
spreading the sum evenly (`num = 2`,
`sum = 3` is `"30"`, not `"21"`),
returning a shorter string instead of
padding with zeros (`num = 4`,
`sum = 1` is `"1000"`), dropping the
partial digit when `sum % 9` is
non-zero, and forgetting the empty
answer when `sum > 9 * num` -- note
the constraint `sum <= 2000000`
exceeds the capacity `9 * 200000 =
1800000`, so the top of the sum range
is always impossible.

## Approaches

The star arm uses the count form
directly: `nines = sum / 9`, one digit
of `sum % 9` when that is non-zero,
and zeros for the remaining positions,
built with `"9".repeat(nines)` and
`"0".repeat(zeros)`. The Solution arm
applies the same convexity argument
one position at a time: at each
position it takes `min(9, remaining)`
and pushes that digit, with no
division and no repeat. The brute arm
uses no convexity insight at all: an
exhaustive DP over positions and the
sum still to place, `best[pos][rem]`
being the most squares the positions
from `pos` on can contribute while
adding to exactly `rem`, trying every
digit 0..9 at every state, then
reading the answer back left to right
taking the largest digit that can
still reach the table optimum. The
differential oracle deals the sum out
one unit at a time from all zeros,
each unit going to a currently largest
digit below 9 (leftmost on ties),
because raising a digit `d` gains
`2d + 1` squares -- no count division,
no per-position choice, no DP table.

| file | mechanism |
|---|---|
| `maximize_sum_of_squares_of_digits.kara` ★ | count form: `sum / 9` nines, at most one partial digit, zeros, via `repeat`; `O(num)` |
| `maximize_sum_of_squares_of_digits_solution.kara` | per-position greedy `min(9, remaining)`, digits pushed one by one; `O(num)` |
| `maximize_sum_of_squares_of_digits_brute.kara` | exhaustive DP over (position, remaining sum) trying every digit, read back largest-first; `O(num * sum)` states |
| `differential.kara` | three arms against a unit-by-unit marginal-gain oracle; structured cases, every num in 1..7 × every sum in 1..70, 200 big cases, 1000 random cases, num = 200000 scale cases |

Idiomatic probing notes.
`"9".repeat(nines)` and
`"0".repeat(zeros)`,
`"0123456789".char_at(rem).unwrap()`
for the partial digit, `return ""`,
variadic `min(9, remaining)`,
`String.new()` with `push`, a flat
`Vec.filled((num + 1) * (sum + 1), -1)`
DP table, and `shown.join(" ")` were
probed with `karac check` and runs and
work as written; the kata needed no
workaround (classification: none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-31); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three probes were run.
(1) Python string multiplication
`"9" * nines`: `error[E0208]: s * n is
Python's string repetition: Kāra
repeats text with s.repeat(n)` --
`karac fix` rewrote it to
`"9".repeat(nines)`, recheck clean.
(2) Pushing the partial digit as a
number, `out.push(rem)`:
`error[E0200]: 'push' expects a Char
argument, found 'i64'` -- accurate,
but nothing names a digit-to-char
spelling (`"0123456789".char_at(rem)`,
or appending `f"{rem}"`), and `karac
fix` reports no fixable diagnostics.
Unfiled actionable gap candidate (no
duplicate found in the bug ledger or
the prepared kata-gap rows, checked
2026-12-31): a `String.push(i64)`
type error should hint how an integer
digit becomes a `char`. (3) Python
`len(s)` in the checksum fold:
`error[E0100]: undefined name 'len':
len is a method: v.len()` -- fix
rewrote to `s.len()`, recheck clean.
Gaps filed: none; duplicate: none;
unfiled: the `String.push(i64)` hint
candidate in (2).

All three arms print the same 3 lines:
the structured cases `"30" "98" "" "1"
"9" "" "910" "990" "999" "" "1000"
"8000" "9000" "9100" "99998" "99999"
"" "1000000000" "99" "" "992000"
"9999999" "" "200"`, a big case of 200
cases with `num` in 12..20 and `sum`
in 1..160 (LCG seed 3723; 20 answers
empty) (`big case: checksum
10943582`), and 1000 random cases
(`num` in 1..8, `sum` in 1..80, seed
fresh; 502 answers empty) (`1000
random cases: checksum 192746637`).
The checksum fold folds the answer
length, then each character code, with
`fold(c, v) = (c * 131 + v) %
1000000007`, so empty answers count
too. `maximize_sum_of_squares_of_digits.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is empty exactly when `sum > 9 * num`; a non-empty answer has length `num`, digits summing to `sum`, in nonincreasing order |
| P6 | the LeetCode examples and structured cases: "30", "98", "", "1", "9", "", "910", "990", "999", "", "1000", "8000", "9000", "9100", "99998", "99999", "", "1000000000", "99", "", "992000", "9999999", "", "200" |
| P7 | exhaustive num in 1..7 crossed with every sum in 1..70 |
| P8 | the 200 big cases fold to 10943582, 20 of them empty |
| P9 | the 1000 random cases fold to 192746637 |
| P10 | 502 of the random answers are empty |
| P11 | the star arm is deterministic |
| P12-P15 | num = 200000: sum 1800000 is all 9s (star), sum 1799999 is 199999 9s then an 8 (star), sum 900000 is 100000 9s then 100000 0s (star), sum 1 is a 1 then 199999 0s (Solution), sum 2000000 answers "" (star and Solution), and the brute DP at num = 40, sum = 359 is 39 9s then an 8 |

All 14,747 checks pass: `1000 cases:
checksum 192746637, 14747 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 300 cases
generated in the loop, each `num` in
2000..8000 then `sum` in 1..30000,
LCG seeded 3723 continuing across
cases; generation is inside the timed
region. Every implementation prints
`300 cases: checksum 221104739`,
verified on Kara (`karac check` and
the MIR run), Rust (with and without
overflow checks), C and Python.
`bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-31 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.4-1.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 18 ms |
| Rust (`rustc -O`) | 15 ms |
| Rust (`rustc -O`, overflow-checks) | 15 ms |
| C (`clang -O3`) | 14 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.31 s |
