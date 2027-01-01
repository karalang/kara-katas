# 3726. Remove Zeros in Decimal Representation

Given a positive integer `n`, return
the integer formed by removing every
zero digit from its decimal
representation.

```
n = 1020030 -> 123
n = 105 -> 15
n = 999 -> 999
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= n <= 10^15`. Each arm takes
`n: i64` and returns `i64` (Solution as
`Solution.remove_zeros`, brute as
`remove_zeros_brute`).

The traps are preserving a gap where a
zero was removed -- `1020030` answers
123, not 1023 or 12030, and `105`
answers 15, not 105 -- stripping only
trailing zeros, and mishandling the
ends of the range: a zero-free `n`
answers itself, while `10^15` itself,
the maximum, collapses to 1. Because
`n` is positive its leading digit is
nonzero, so the answer is never empty
and never has a leading zero; that is
what makes the star arm's parse unwrap
safe.

## Approaches

The star arm is a string filter: render
`n` with an f-string, keep every
character that is not `'0'`, and parse
the kept text back to `i64`. The
Solution arm is arithmetic place value,
least significant digit first: peel
digits with `% 10` and `/ 10`, add each
nonzero digit at the current place
value, and advance the place by a
factor of ten only when a digit is
kept -- advancing it for a skipped zero
would preserve exactly the gap the
removal must close. The brute arm
transcribes the definition with an
explicit digit list: peel every digit
into a `Vec` (least significant first,
zeros included), then walk the list
backwards folding each nonzero digit
into the answer with `ans * 10 + d`.
The differential oracle extracts digits
most-significant first by dividing out
the highest power of ten not exceeding
`n` -- no text filter, no place-value
accumulation from the right, no digit
list.

| file | mechanism |
|---|---|
| `remove_zeros_in_decimal_representation.kara` ★ | string filter: f-string render, keep non-`'0'` chars, parse back; `O(d)` |
| `remove_zeros_in_decimal_representation_solution.kara` | arithmetic place value from the right, place advances only on a kept digit; `O(d)` time, `O(1)` space |
| `remove_zeros_in_decimal_representation_brute.kara` | explicit digit list, walked backwards folding nonzero digits; `O(d)` |
| `differential.kara` | three arms against a most-significant-digit power-of-ten oracle; structured cases, every `n` in 1..5000, every length <= 7 pattern over {0, 1, 9} with nonzero lead, 200 big cases, 1000 random cases, `10^15`-scale cases |

Idiomatic probing notes.
`f"{n}"` rendering, `s.chars()`
iteration with `kept.push(c)`,
`i64.parse(kept).unwrap()`, struct
`Solution {}` with `impl Solution`, and
the digit-list `Vec[i64]` push with an
indexed backward walk were probed with
`karac check` and runs and work as
written. A `s.replace("0", "")` variant
of the star arm (probed in a copy)
also checks and runs byte-identical.
The kata needed no workaround
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in this karac
(kara-wt-bugs-a, checked `--help`
2026-12-31); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm in
`/tmp` with likely user mistakes
introduced. Three probes were run.
(1) Python `int(kept)` for the parse
back: `error[E0100]: undefined name
'int': a number is read from text with
`s.parse()`, which returns a `Result`
(`s.parse().unwrap()` stops the program
on bad text, as Python's raises)` --
but following the hint literally,
`kept.parse().unwrap()`, still fails:
`error[E0236]: `.parse()` on a string
takes its target from an expected
`Option[T]`; here only a later use
names it (`i64`), so name the type:
`i64.parse(kept)``. The spelling that
checks is `i64.parse(kept).unwrap()`,
which neither message states whole;
`karac fix` reports no fixable
diagnostics. (2) Comparing the char
against a string, `c != "0"`:
`error[E0208]: cannot compare 'char'
and 'String'` -- accurate, but nothing
names the char literal `'0'` the
comparison wants, and `karac fix`
reports no fixable diagnostics.
(3) Bare `kept.parse()` as the return
value: `error[E0200]: expected 'i64',
found 'Result[?T0, ParseError]'` plus
the E0236 above naming `i64.parse(s)`
-- following that alone still leaves a
`Result` where an `i64` belongs
(`error[E0200]: ... `Result` wraps the
'i64'; unwrap it first`), so the two
hints must be combined by hand;
`karac fix` reports no fixable
diagnostics. Unfiled actionable gap
candidates (no duplicate found in the
prepared kata-gap rows, checked
2026-12-31): the `int(...)` and bare
`.parse()` diagnostics should name the
whole checking spelling
`i64.parse(s).unwrap()` when the
expected type is known (and ideally
offer it as a machine-applicable fix),
and a `char` vs single-character
`String` comparison should suggest the
char literal. Gaps filed: none;
duplicate: none found; unfiled: the
parse-spelling and char-literal hint
candidates in (1)-(3).

All three arms print the same 3 lines:
the structured cases `123 15 999 1 1 1
11 1 11 12345 1 99999999 12345 7
999999999999999 11 25 55 17 3456789`,
a big case of 200 generated 15-digit
values (first digit 1..9, each later
digit zero on one draw in four, else
1..9; LCG seed 3726; answers range
1381952..72819946342777) (`big case:
checksum 975291534`), and 1000 random
cases (1..15 digits, same digit rule,
seed fresh; 755 answers shrink below
`n`) (`1000 random cases: checksum
918009537`). The checksum fold is
`((check * 131 + ans) % 1000000007 +
1000000007) % 1000000007`, so every
language agrees. `remove_zeros_in_decimal_representation.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `1 <= answer <= n`, digit sum preserved, answer digit count equals the nonzero digit count of `n`, answer zero-free |
| P6 | the LeetCode examples and structured cases: 123, 15, 999, 1, 1, 1, 11, 1, 11, 12345, 1, 99999999, 12345, 7, 999999999999999, 11, 25, 55, 17, 3456789 |
| P7 | every `n` in 1..5000, and every digit pattern of length <= 7 over {0, 1, 9} with a nonzero leading digit |
| P8 | the 200 big cases fold to 975291534, answers ranging 1381952..72819946342777 |
| P9 | the 1000 random cases fold to 918009537 |
| P10 | 755 of the random answers shrink below `n` |
| P11 | the star arm is deterministic |
| P12-P15 | `10^15` scale: `1000000000000000` answers 1 (star), fifteen 9s answer themselves (Solution), `909090909090909` answers 99999999 (brute), `100200300400500` answers 12345 (oracle through `check_case`) |

All 68,283 checks pass: `1000 cases:
checksum 918009537, 68283 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100000
cases generated in the loop, each a
15-digit `n` (first digit 1..9, each
later digit zero on one draw in four,
else 1..9), LCG seeded 3726 continuing
across cases; generation is inside the
timed region. Every implementation
prints `100000 cases: checksum
909656020`, verified on Kara
(`karac check` and `karac run`), Rust
(with and without overflow checks), C
and Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-31 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.4-1.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 29 ms |
| Rust (`rustc -O`) | 30 ms |
| Rust (`rustc -O`, overflow-checks) | 28 ms |
| C (`clang -O3`) | 21 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.85 s |
