# 3703. Remove K-Balanced Substrings

You are given a string `s` consisting of
`'('` and `')'`, and an integer `k`. A
**k-balanced** substring is `'('` repeated
`k` times followed by `')'` repeated `k`
times. Repeatedly remove all
non-overlapping k-balanced substrings from
`s` until none remains, and return the
final string.

```
s = "(())", k = 1 -> ""
s = "(()(", k = 1 -> "(("
s = "((()))()()()", k = 3 -> "()()()"
```

In the first example the `"()"` in the
middle goes first, joining the outer halves
into a fresh `"()"`, which then goes too.
In the second, the middle `"()"` is the
only removal and `"(("` is left. In the
third, the leading `"((()))"` is itself
3-balanced and is removed whole, leaving
`"()()()"`, which contains no 3-balanced
substring.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`2 <= len(s) <= 10^5` and
`1 <= k <= len(s) / 2`. Each arm is
`fn remove_substring(s: ref String,
k: i64) -> String` (the solution arm as
`Solution.remove_substring`; the brute arm
as `remove_substring_brute`). The arms also
answer outside the constraints: `k <= 0`
answers `s` unchanged, and `k` past half
the length simply never cuts.

The key fact is that the pattern
`'('^k ')'^k` has no nontrivial
self-overlap: no proper suffix of it is
also a prefix (a suffix is all `')'`s or
ends in `')'^k`, a prefix is all `'('`s or
starts with `'('^k`, and the two shapes
never agree). So deleting occurrences in
any order -- one at a time, leftmost
first, or in simultaneous non-overlapping
passes as the statement words it -- always
ends at the same irreducible string, and a
greedy left-to-right stack is legitimate.
The trap is the seam: a removal can join
the characters on either side into a fresh
occurrence, as the first example shows, so
whatever is left of a cut must be
re-examined against what follows it rather
than declared final.

## Approaches

The star arm keeps the stack run-length
encoded as `(char, count)` pairs. Each
maximal run of the input merges into the
top run when the characters agree; then,
while the top two runs are `'('` with
count at least `k` under `')'` with count
at least `k`, `k` is cut from both counts,
exhausted runs are dropped, and
same-character runs exposed to each other
by a cut merge -- that merge is exactly a
fresh pattern forming across the seam.
Every cut removes `2k` characters, so the
total work is `O(len)` and the stack holds
`O(runs)` pairs. The Solution arm is the
template shape, a plain character stack:
push each character, and after every push
check whether the top `2k` characters are
the pattern and pop them if so; one check
per push suffices because the stack below
was already irreducible. That suffix check
costs `O(k)` per character, `O(len * k)`
worst-case. The brute arm transcribes the
statement with string operations: build
the pattern once, then while the current
string contains it, replace every
occurrence with the empty string and look
again, rescanning and reallocating the
whole string per pass. The differential
checks all three against an independent
oracle that repeats simultaneous
left-to-right passes, dropping each
non-overlapping occurrence as it is met
and keeping every other character, until
a pass changes nothing -- no stack, no run
lengths, no string replace.

| file | mechanism |
|---|---|
| `remove_k_balanced.kara` ★ | run-length stack of `(char, count)` pairs: input runs merge into the top, `k` is cut from an adjacent `'('` run / `')'` run pair while both counts reach `k`, exhausted runs drop and same-character runs exposed by a cut merge; `O(len)` time, `O(runs)` space |
| `remove_k_balanced_solution.kara` | the Solution template's arm: character stack, top `2k` characters checked against the pattern after each push and popped on a match; `O(len * k)` time, `O(len)` space |
| `remove_k_balanced_brute.kara` | literal repeated find-and-remove: while the string contains `'('^k ')'^k`, replace every occurrence with `""`; `O(passes * len)` time |
| `differential.kara` | the three arms against an independent simultaneous-pass oracle, twenty properties in all, the structured harness cases, degenerate and out-of-constraint inputs, an exhaustive sweep of every binary string of length 0..8 at `k = 1..3`, the 200 big cases, the 1000 random cases, and constraint-scale cases |

Idiomatic probing notes. A
`Vec[(char, i64)]` stack read as
`stack[top].0` / `.1` and rewritten by
indexed tuple assignment, `Vec.remove` of
a middle run, `s.chars()` collected into a
`Vec[char]`, tuple harness cases held in a
`Vec[(String, i64)]` and read through
`cases.iter()` as `c.0` / `c.1`,
`shown.join("|")`, character codes via
`c as i64`, a `struct Solution {}` with
`impl Solution`, and `"(".repeat(k) +
")".repeat(k)` with `t.contains(pattern)`
and `t.replace(pattern, "")` in a loop
were all probed with `karac check` and
runs and work as written (`replace`
removes all non-overlapping occurrences
in one pass: `"()()"` with `"()"` replaced
by `""` gives `""`). No gaps
(classification: none).

All three arms print the same 3 lines. The
first line is the answers of the three
examples above plus extras, joined by `|`
so empty answers stay visible as empty
fields, in order: `"()"` at `k = 1`
answering `""`; `")("` at `k = 1`
answering `")("`; `"((()))"` at `k = 2`
answering `"()"` and at `k = 3` answering
`""`; `"(()())"` at `k = 1` answering `""`
and at `k = 2` answering itself (it holds
no `"(())"`); `")()()("` at `k = 1`
answering `")("`; `"(((())))"` at `k = 2`
answering `""` (cutting the inner
`"(())"` joins the outer halves into a
fresh `"(())"`); `"((()))((()))"` at
`k = 3` answering `""` and at `k = 2`
answering `"()()"`; `"((())))"` at `k = 3`
answering `")"`; `"()()()"` at `k = 2`
answering itself and at `k = 1` answering
`""`; `"(((("` and `"))))"` at `k = 2`
answering themselves; `"(())"` at `k = 5`
answering itself; the degenerate `""`,
`"("` and `")"` at `k = 1` answering
themselves and `"()"` at `k = 0` answering
itself; ten `'('` then ten `')'` at
`k = 3` answering `"()"` and at `k = 5`
answering `""`; `"(()))("` at `k = 1`
answering `")("`; `"((())())"` at `k = 2`
answering `""`; `")())(()"` at `k = 1`
answering `"))("`; and `"((())"` at
`k = 1` answering `"("`:
`|((|()()()||)(|()|||(()())|)(|||()()|)|()()()||((((|))))|(())||(|)|()|()||)(||))(|(`;
a big case folding the answers over 200
cases from the LCG (seed `3703`, each 60
characters drawn one at a time with
`draw % 2 == 0` giving `'('`, then
`k = 1 + draw % 3`) (`big case: checksum
222901150`); and 1000 random cases from
the LCG (seed `3703` fresh: length
`2 + draw % 15`, that many characters,
then `k = 1 + draw % 3`)
(`1000 random cases: checksum
720931053`). Every checksum folds an
answer string with `fold_str`: first
`fold(check, len)`, then `fold(acc, code)`
for each character code in order, where
`fold(check, v) = (check * 131 + v) %
1000000007`, so even an empty answer moves
the checksum. `remove_k_balanced.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and the simultaneous-pass
oracle described above, which shares no
mechanism with any arm. Cases are 1000
random cases from the LCG (seed `3703`,
the same generation as the harness), the
200 big harness cases, the structured
harness cases, degenerate and
out-of-constraint inputs, an exhaustive
sweep of every binary string of length
0..8 at `k = 1..3` (1533 cases), and
constraint-scale cases where only the arms
run: `'('` repeated 50000 then `')'`
repeated 50000 at `k = 25000` answering
`""` and at `k = 3` answering `"(())"` on
the star arm, and `"()"` repeated 50000 at
`k = 1` answering `""` on the Solution and
brute arms and at `k = 2` answering itself
on the star arm.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | no k-balanced substring remains in the answer |
| P6 | idempotence: removing again changes nothing |
| P7 | the length shrinks by a multiple of `2k` and never grows, so the parity is preserved |
| P8 | the answer is a subsequence of the input |
| P9 | the balance (opens minus closes) is preserved |
| P10 | each character count drops by a multiple of `k` |
| P11 | no pattern in the input means the answer is the input |
| P12 | the three examples, `""`, `"(("` and `"()()()"`, on the star arm |
| P13 | the structured harness cases, all arms against the oracle, joined answers at the harness string |
| P14 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P15 | exhaustive sweep: every binary string of length 0..8 at `k = 1..3`, all arms against the oracle |
| P16 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P18 | `k = 1, 2, 3`, empty and unchanged answers, length-2 and length-16 inputs and single-character strings all actually occur among the random cases (351, 302, 347, 11, 556, 63, 80 and 63) |
| P19 | the star arm is deterministic |
| P20 | constraint scale: the 50000/50000 halves and `"()"` repeated 50000 answer as stated above |

All 31,496 checks pass: `1000 cases:
checksum 720931053, 31496 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer with `fold_str` as in the
harness.

## Benchmarks

The bench runs the ★ arm on 2000 cases
generated in the loop. The LCG seeded
`3703` (`state = (state * 1103515245 +
12345) % 2147483648`, `draw = state /
65536`) continues across cases, and each
case draws 2000 characters one at a time
(`draw % 2 == 0` gives `'('`, else `')'`,
so runs form naturally) with `k = 3`
fixed; generation is inside the timed
region for every implementation. The sink
folds each answer string with `fold_str`
as in the harness. Every implementation
prints `2000 cases: checksum 592405`; that
sink was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror. The
Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh --group 3701-3800`,
builds with `karac build --release`); the
Go mirror is untested.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 126 ms |
| Rust (`rustc -O`) | 136 ms |
| Rust (`rustc -O`, overflow-checks) | 142 ms |
| C (`clang -O3`) | 84 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 3.50 s |
