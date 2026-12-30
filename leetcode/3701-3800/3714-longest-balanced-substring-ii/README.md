# 3714. Longest Balanced Substring II

You are given a string `s` consisting
only of the characters `'a'`, `'b'` and
`'c'`. A substring of `s` is balanced if
all distinct characters in the substring
appear the same number of times. Return
the length of the longest balanced
substring of `s`.

```
s = "abbac" -> 4
s = "aabcc" -> 3
s = "aba" -> 2
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem (verified against public
sources 2026-12-30: `"abbac"` answers 4
via `"abba"`, `"aabcc"` answers 3 via
`"abc"`, `"aba"` answers 2).
Constraints: `1 <= s.length <= 100000`,
`s` contains only `'a'`, `'b'` and `'c'`.
Each arm takes `s: ref String` and
returns `i64` (Solution as
`Solution.longest_balanced`, brute as
`longest_balanced_brute`). Outside the
constraints the empty string answers 0.

The trap is the word *distinct*: absent
letters do not have to appear, so
`"abbac"` answers 4 even though `c`
occurs once in the whole string, and any
single repeated character is balanced.
Unlike #3713 (`n <= 1000`, 26 letters),
the `n <= 100000` bound rules out the
quadratic scan for the star arm.

## Approaches

The star arm splits by how many distinct
characters the balanced substring uses.
One: the longest run of a single
character. Two: for each pair `(x, y)`
the third character is a barrier, and
inside a barrier-free segment the running
difference `count(x) - count(y)` repeats
exactly across a substring with equal
`x` and `y` counts, so a map from each
difference to its first prefix position
gives the longest such substring. Three:
the pair of differences
`(count(a) - count(b), count(a) -
count(c))` repeats exactly across a
substring with all three counts equal,
so a map from that pair to its first
prefix position does the same. The
Solution arm instead expands from each
left edge maintaining frequencies, the
distinct count and the maximum frequency;
the substring is balanced exactly when
`max_freq * distinct == length`. The
brute arm recounts every substring from
prefix counts and checks every non-zero
count against the first. The differential
oracle sorts each substring's character
codes and checks that every run has the
same length -- no prefix differences, no
distinct/max tracking, no prefix counts.

| file | mechanism |
|---|---|
| `longest_balanced_substring_ii.kara` ★ | case split 1/2/3 distinct: longest run, per-pair prefix-difference maps (third char is a barrier), pair-of-differences map; `O(n)` |
| `longest_balanced_substring_ii_solution.kara` | expand from left; balanced iff `max_freq * distinct == len`; `O(n^2)` |
| `longest_balanced_substring_ii_brute.kara` | recount every substring from prefix counts, literal first-non-zero check; `O(n^2)` |
| `differential.kara` | three arms against a sorted-runs oracle; structured cases, every string of length <= 8 over 'a'..'c', 200 big cases, 1000 random cases, length-100000 scale cases (star; quadratic arms at length 1000) |

Idiomatic probing notes.
`Map[(i64, i64), i64]` tuple keys,
`Map.new()`/`insert`/`get` with
`if let Some(j) = first.get(key)`,
reassigning a fresh `Map.new()` at a
barrier, `s.chars()` collected into
`Vec[char]`, `Vec.filled(3, 0)` tables,
prefix arrays built with `push` of an
`if ... { 1 } else { 0 }` expression,
`"ab".repeat(50000)`, and
`shown.join(" ")` were probed with
`karac check` and runs and work as
written; the kata needed no workaround
(classification: none for the kata).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
with likely user mistakes introduced.
Three mistakes were introduced into
copies of the star arm. (1) Python
`len(cs)` at the three loop heads:
`error[E0100]: undefined name 'len':
`len` is a method: `v.len()`` at each
site -- fix applied 6 edits, recheck
clean. (2) Rust `Map::new()` at the
three map constructions:
`error[E0001]: `Map::new` is Rust's `::`
path -- Kāra writes a path with `.`:
`Map.new`` -- fix applied 3 edits,
recheck clean. (3) Map indexing in an
Option pattern, `if let Some(j) =
first[diff]`: `error[E0273]: pattern
`Some(..)` is an enum-variant pattern,
but the scrutinee has type `i64` — `i64`
is not an enum with a `Some` variant` --
accurate about the type (`first[diff]`
indexes to a bare `i64`) but it never
says the prescriptive thing, that
`first.get(diff)` is the spelling that
returns an `Option`, and `karac fix`
reports `(no fixable diagnostics ...)`,
leaving the error in place. Unfiled
actionable gap candidate (no duplicate
found in the bug ledger or the prepared
kata-gap rows, checked 2026-12-30): a
`Some(..)` pattern over a `Map` index
should hint at `.get(key)`, ideally with
a machine-applicable rewrite of
`m[k]` to `m.get(k)` in that position.
No misleads.

All three arms print the same 3 lines:
the structured cases `4 3 2 1 2 3 3 6 6 6
3 4 4 6 0 1 2 2 8 6 6`, a big case of 200
strings of length 60 over 'a'..'c' (LCG
seed 3714; answers range 6..60) (`big
case: checksum 780873597`), and 1000
random cases (length 1..20 over 'a'..'c',
seed fresh) (`1000 random cases: checksum
196792519`).
`longest_balanced_substring_ii.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is at most n, and at least 1 for non-empty s |
| P6 | the LeetCode examples and structured cases: 4, 3, 2, 1, 2, 3, 3, 6, 6, 6, 3, 4, 4, 6, 0, 1, 2, 2, 8, 6, 6 |
| P7 | exhaustive strings of length <= 8 over 'a'..'c' |
| P8 | the 200 big cases fold to 780873597 |
| P9 | the 1000 random cases fold to 196792519 |
| P10 | whole-string answers (128) and answer 1 (46) occur in those counts |
| P11 | the star arm is deterministic |
| P12-P14 | length 100000: "ab" repeated and "a" repeated answer 100000, "abc" repeated plus "a" answers 99999 (star); length-1000 "abc" plus "a" answers 999 (Solution and brute) |

All 56,340 checks pass: `1000 cases:
checksum 196792519, 56340 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 cases
generated in the loop, each a
20000-character string over 'a'..'c', LCG
seeded 3714 continuing across cases;
generation is inside the timed region.
Every implementation prints `20 cases:
checksum 939505412`, verified on Rust
(with and without overflow checks), C and
Python, and on Kara (`karac check` and
the built binary). `bench.sh` is
generated by `scripts/new-bench.sh`; Go
untested, no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 120 ms |
| Rust (`rustc -O`) | 95 ms |
| Rust (`rustc -O`, overflow-checks) | 92 ms |
| C (`clang -O3`) | 34 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.87 s |
