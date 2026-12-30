# 3707. Equal Score Substrings

Given a string `s` of lowercase English
letters, the *score* of a string is the sum
of the alphabet positions of its characters,
where `'a' = 1`, `'b' = 2`, ..., `'z' = 26`.
Return `true` if `s` can be split into two
non-empty substrings with equal scores, and
`false` otherwise.

```
s = "adcb" -> true
s = "bace" -> false
```

For `s = "adcb"` the split after index 1
gives `"ad"` scoring `1 + 4 = 5` and `"cb"`
scoring `3 + 2 = 5`. For `s = "bace"` the
three splits score `2 | 11`, `3 | 8` and
`6 | 5`, none equal.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`2 <= s.length <= 100` and `s` consists of
lowercase English letters. Each arm is
`fn equal_score_substrings(s: ref String) ->
bool` (the solution arm as
`Solution.equal_score_substrings`; the brute
arm as `equal_score_substrings_brute`). The
arms also answer outside the constraints: a
string shorter than 2 is `false`, since no
split into two non-empty parts exists. The
total score is at most `100 * 26 = 2600`.

Equal halves force an even total, and then
the split is exactly where a prefix first
reaches half the total. Prefix scores
strictly increase -- every letter scores at
least 1 -- so at most one split can work,
and a scan may stop as soon as the prefix
passes the target. That monotonicity is also
what makes the two-ended claim safe: always
extending the side with the smaller score
never crosses an equal split, because the
side that had already reached it would hold
exactly half the total while the other side,
still short of the split, held less. The
traps are the boundaries: the split must
leave both sides non-empty, so the prefix
scan never takes the last character, and an
odd total -- the alphabet itself, total 351
-- is `false` without any split existing to
check. Reversal is a free check: a split of
the reversed string is a split of the
original, mirrored, so the answer is
reversal-invariant, and the doubled string
`s + s` always splits between the copies.

## Approaches

The star arm sums the total score, rejects
an odd total at once, and walks the prefix
toward half the total, stopping early when
the prefix passes the target. The Solution
arm never computes the total: two pointers
claim characters from the two ends, always
extending the smaller-scoring side (the left
on a tie), and the sides end equal exactly
when an equal split exists -- the first
claim takes the first character for the left
and the second the last for the right, so
both sides end non-empty. The brute arm
transcribes the definition literally: for
every split point it sums both substrings
from scratch and compares, `O(len^2)`. The
differential checks all three against an
independent oracle that scores each
character by searching for it in the alphabet
string and, for every split, walks the whole
string adding the left scores and
subtracting the right ones, answering true
exactly when some signed sum is zero -- no
total, no half, no claiming, no separately
summed sides.

| file | mechanism |
|---|---|
| `equal_score_substrings.kara` ★ | total score, odd-total rejection, then a prefix scan toward half the total with early stop past the target; `O(len)` time, `O(len)` space for the collected characters |
| `equal_score_substrings_solution.kara` | the Solution template's arm: two pointers claim from both ends, always extending the smaller-scoring side, never computing the total; `O(len)` time, `O(len)` space |
| `equal_score_substrings_brute.kara` | every split point, both substrings re-summed from scratch and compared; `O(len^2)` time, `O(len)` space |
| `differential.kara` | the three arms against an independent signed-sum oracle, twenty properties in all, the structured harness cases, degenerate inputs, every string over `'a'..'c'` of length at most 6, equal and adjacent letter pairs, constraint-scale strings of length 99 and 100, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `s.chars()`
collected into a `Vec[char]`, char codes via
`c as i64 - 96`, a `struct Solution {}` with
`impl Solution`, `Vec[char]` indexing from
both ends, `String.new()` with `push` of
`alpha.char_at(k).unwrap()`, `Vec[String]`
harness cases read through `cases.iter()`,
`shown.join(" ")`, string concatenation for
the doubled string, and `"z".repeat(100)`
construction were all probed with
`karac check` and runs and work as written.
No gaps (classification: none).

All three arms print the same 3 lines.
Answers print as `1` / `0`. The first line
is the answers of the two examples above
plus extras, in order: `"aa"` and `"zz"`
true and `"ab"`, `"ba"`, `"az"` and `"za"`
false; `"abc"` true and `"acb"` false;
`"abcd"` and its reverse `"dcba"` false;
`"aaaa"` true, `"aaa"` and `"aaaaa"` false;
`"aabbaa"`, `"zaza"` and `"azaz"` true; the
alphabet and its reverse false; `"mm"` true
and `"mn"`, `"nm"` false; the
out-of-constraint `""`, `"a"` and `"z"`
false; and `"aaabaaa"`, `"abca"` and
`"bbaa"` false against `"cba"` and `"bac"`
true: `1 0 1 0 0 1 0 0 1 0 0 0 1 0 0 1 1 1
0 0 1 0 0 0 0 0 0 0 0 1 1`; a big case
folding the answers over 200 cases from the
LCG (seed `3707`, each 100 characters over
the full alphabet, 10 of them true) (`big
case: checksum 464380139`); and 1000 random
cases from the LCG (seed `3707` fresh:
length `2 + draw % 19`, in `2..20`, then
that many characters over `'a'..'f'` -- the
small alphabet makes equal splits common
enough to exercise both answers, 137 true
against 863 false) (`1000 random cases:
checksum 909045896`). Every checksum folds
an answer as a bit with `fold(check, bit)`,
where `fold(check, v) = (check * 131 + v) %
1000000007`. `equal_score_substrings.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it scores
each character by searching for it in the
alphabet string (no character-code
arithmetic), then for every split walks the
whole string once adding the scores on the
left and subtracting the scores on the
right, answering true exactly when some
signed sum is zero. Cases are the 1000
random harness cases, the 200 big harness
cases, the structured harness cases,
degenerate inputs, every string over
`'a'..'c'` of length at most 6 (1093
strings), equal and adjacent letter pairs,
and constraint-scale strings: length 100
all `'z'`, all `'a'` and `"ab"` repeated,
all true, and length 99 all `'a'` (odd total
99) and all `'z'` (total 2574, half 1287, no
multiple of 26), both false.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | an odd total score never splits |
| P6 | the two examples, `"adcb"` true and `"bace"` false, on the star arm |
| P7 | degenerate inputs `""`, `"a"`, `"z"`, all arms against the oracle |
| P8 | every equal pair `"aa".."zz"` splits |
| P9 | every adjacent pair `"ab".."yz"` does not split |
| P10 | exhaustive sweep over `'a'..'c'`, every length 0..6, all arms against the oracle |
| P11 | reversal invariance on the random cases |
| P12 | the doubled string always splits between the copies |
| P13 | the star arm is deterministic |
| P14 | each generated case is in the valid domain (length 2..20 over `'a'..'f'`) |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P18 | length-2, length-20, true and odd-total inputs all actually occur among the random cases (46, 60, 137 and 509) |
| P19 | constraint scale, length 100: all `'z'`, all `'a'` and `"ab"` repeated all split (star and Solution) |
| P20 | constraint scale, length 99: all `'a'` and all `'z'` do not split (star and Solution) |

All 15,705 checks pass: `1000 cases:
checksum 909045896, 15705 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded `3707`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`)
continues across cases, and each case is a
100-character string (the length ceiling)
drawn one character at a time over the full
alphabet (`draw % 26`); generation is inside
the timed region for every implementation.
741 of the cases answer true. The sink folds
each answer as a bit with `fold(check, bit)`,
where `fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`20000 cases: checksum 664562891`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, with and without
overflow checks), the C mirror (`clang -O3`)
and the Python mirror. The Kara bench binary
is built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain in this environment.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.5-0.9, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 75 ms |
| Rust (`rustc -O`) | 16 ms |
| Rust (`rustc -O`, overflow-checks) | 17 ms |
| C (`clang -O3`) | 7 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.82 s |
