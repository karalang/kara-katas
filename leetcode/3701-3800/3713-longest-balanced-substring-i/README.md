# 3713. Longest Balanced Substring I

You are given a string `s` consisting of
lowercase English letters. A substring of
`s` is balanced if all distinct
characters in the substring appear the
same number of times. Return the length
of the longest balanced substring of `s`.

```
s = "abbac" -> 4
s = "zzabccy" -> 4
s = "aba" -> 2
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= s.length <= 1000`, lowercase
English letters. Each arm takes `s: ref
String` and returns `i64` (Solution as
`Solution.longest_balanced`, brute as
`longest_balanced_brute`). Outside the
constraints the empty string answers 0.

The trap is the word *distinct*: absent
letters do not have to appear, so
`"abca"` answers 3 and any single repeated
character is balanced.

## Approaches

The star arm expands from each left edge
maintaining frequencies, the distinct
count and the maximum frequency; the
substring is balanced exactly when
`max_freq * distinct == length`, since
equality forces every distinct character
to occur `max_freq` times. The Solution
arm maintains buckets of how many distinct
characters occur exactly `f` times, and
tests `kinds == 1` (one non-empty bucket
size) instead. The brute arm recounts
every substring from scratch. The
differential oracle sorts each substring's
character codes and checks that every run
has the same length -- no frequency table,
no distinct/max tracking, no buckets.

| file | mechanism |
|---|---|
| `longest_balanced_substring_i.kara` ★ | expand from left; balanced iff `max_freq * distinct == len`; `O(n^2)` |
| `longest_balanced_substring_i_solution.kara` | expand from left with counts-of-counts buckets; balanced iff one bucket kind; `O(n^2)` |
| `longest_balanced_substring_i_brute.kara` | recount every substring from scratch; `O(n^3)` |
| `differential.kara` | three arms against a sorted-runs oracle; structured cases, every string of length <= 7 over 'a'..'c', 200 big cases, 1000 random cases, length-1000 scale cases (star and Solution) |

Idiomatic probing notes. `s.chars()`
collected into `Vec[char]`, char codes via
`c as i64 - 97`, `Vec.filled(26, 0)`
tables, `String.new()` with
`letters.char_at(k).unwrap()` pushes,
`"ab".repeat(500)`, and `shown.join(" ")`
were probed with `karac check` and runs
and work as written. One real stumble
while authoring the differential:
`s.chars().collect().len()` is rejected
(see mend notes) and was written as a
typed binding instead -- the kata's own
code needed no workaround beyond that
(classification: none for the kata).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
with likely user mistakes introduced.
Three mistakes were introduced into
copies of the star arm. (1) Untyped
collect, `let n = s.chars().collect()
.len();`: `error[E0236]: no method 'len'
here: the value it is called on still has
the open type 'C' of a generic call with
nothing to settle it, such as a
`collect()` with no target type. Bind the
value with its type first, `let v: Vec[T]
= ...collect();`, and call `len` on `v``
-- accurate and prescriptive for a human,
but `karac fix` offers no
machine-applicable fix for its own
prescription. Unfiled actionable gap: a
prepared ledger row is in
`~/workspace/kara-coding/ledger-kata-gaps-3710-3713.jsonl`
(deduped), so the gap statement is
**unfiled, row prepared**. (2) Python
`len(s)`: `error[E0100]: undefined name
'len': `len` is a method: `v.len()`` --
fix rewrote to `s.len()`, recheck clean.
(3) Rust `String::new()` in the harness
generator: `error[E0001]: `String::new`
is Rust's `::` path` -- fix applied,
recheck clean. No misleads.

All three arms print the same 3 lines:
the structured cases `4 4 2 1 2 3 3 6 6 6
3 4 4 6 0 1 4 2 2`, a big case of 200
strings of length 60 over 'a'..'f' (LCG
seed 3713; answers range 6..36) (`big
case: checksum 625286610`), and 1000
random cases (length 1..20 over 'a'..'d',
seed fresh) (`1000 random cases: checksum
222088493`).
`longest_balanced_substring_i.py` mirrors
the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is at most n, and at least 1 for non-empty s |
| P6 | the LeetCode examples and structured cases: 4, 4, 2, 1, 2, 3, 3, 6, 6, 6, 3, 4, 4, 6, 0, 1, 4, 2, 2 |
| P7 | exhaustive strings of length <= 7 over 'a'..'c' |
| P8 | the 200 big cases fold to 625286610 |
| P9 | the 1000 random cases fold to 222088493 |
| P10 | whole-string answers (145) and answer 1 (54) occur in those counts |
| P11 | the star arm is deterministic |
| P12-P14 | length 1000: "ab" repeated and "a" repeated answer 1000, "abc" repeated plus "a" answers 999 (star and Solution) |

All 23,524 checks pass: `1000 cases:
checksum 222088493, 23524 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 120 cases
generated in the loop, each a
320-character string over 'a'..'f', LCG
seeded 3713 continuing across cases;
generation is inside the timed region.
Every implementation prints `120 cases:
checksum 960082291`, verified on Kara
(`karac check` and the built binary), Rust
(with and without overflow checks), C and
Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load elevated at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 27 ms |
| Rust (`rustc -O`) | 20 ms |
| Rust (`rustc -O`, overflow-checks) | 24 ms |
| C (`clang -O3`) | 21 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.66 s |
