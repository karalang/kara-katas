# 3706. Maximum Distance Between Unequal Words in Array II

Given an array of strings `words`, return
the maximum of `j - i + 1` over indices
`i < j` with `words[i] != words[j]`, or `0`
if no two words differ.

```
words = ["a", "b", "c"] -> 3
words = ["a", "a", "a"] -> 0
words = ["a", "b", "a"] -> 2
```

For `["a", "b", "c"]` the ends already
differ, so the whole array is the span. For
`["a", "a", "a"]` no pair qualifies. For
`["a", "b", "a"]` either adjacent pair gives
span 2, and the full span does not qualify
because the ends agree.

This is a premium problem: the official
examples and constraints were unreadable, so
the statement above is the problem as given
to this kata, the examples are illustrative
and mirror-verified (every arm and the
Python mirror produce them), and no official
constraints are claimed or fabricated here.
The "II" likely means a larger `n` than part
I -- an inference from the naming, not a
read constraint -- so the star arm is `O(n)`
rather than quadratic. Each arm takes
`words: ref Vec[String]` and returns `i64`
(the solution arm as
`Solution.max_distance_unequal_words`; the
brute arm as
`max_distance_unequal_words_brute`). The arms
also answer outside any plausible
constraints: an empty array, a single word
and an all-equal array all answer `0`, and
empty strings are ordinary words, equal only
to each other. String equality is exact: a
prefix is not equal, so `["aa", "a", "aa"]`
answers 2.

The trap is the middle. If the ends differ,
the answer is the whole array, `n`. If the
ends agree, the answer is set by the
differing words in the interior, and a lone
differing word at position `k` of an
otherwise constant array answers only
`max(k + 1, n - k)` -- as low as about
`n / 2` when it sits in the middle, not the
`n - 1` one might guess. The key fact is
that an optimum is always anchored at an
end: for any unequal pair `(i, j)` with
agreeing ends, if `words[j]` differs from
`words[0]` then `(0, j)` is at least as long,
and if `words[j]` equals `words[0]` then
`words[i]` differs from `words[n - 1]`, so
`(i, n - 1)` is at least as long. So only
the farthest index differing from the first
word and the earliest index differing from
the last word matter.

## Approaches

The star arm scans in from both ends. If
`words[0] != words[n - 1]` it returns `n` at
once. Otherwise it moves `j` in from the end
to the first word unequal to `words[0]` --
none means every word is equal and the
answer is `0` -- and `i` in from the start
to the first word unequal to `words[n - 1]`,
and answers `max(j + 1, n - i)`. Each scan
stops at its first differing word, so the
common case touches only a few words; the
worst case is `O(n)` string comparisons and
`O(1)` extra space. The Solution arm is the
template shape, one pass instead of two
inward scans: with agreeing ends it records
the first and last positions whose word
differs from `words[0]` and answers
`max(last_diff + 1, n - first_diff)`, or `0`
if there is no such position. The brute arm
transcribes the definition literally: every
pair `i < j`, taking `j - i + 1` whenever
the words differ, `O(n^2)` comparisons,
which is why the harness keeps its largest
cases under 1000 words. The differential
checks all three against an independent
oracle that, for each left index `i`, scans
in from the end to the farthest word unequal
to `words[i]` and takes the best span over
`i` -- no endpoint anchoring, no first/last
differing positions, no all-pairs
enumeration.

| file | mechanism |
|---|---|
| `max_distance_unequal_words.kara` ★ | two inward scans: ends differ answers `n`; otherwise farthest index differing from `words[0]` and earliest differing from `words[n - 1]`, answer `max(j + 1, n - i)`; `O(n)` comparisons worst case, early-stopping, `O(1)` space |
| `max_distance_unequal_words_solution.kara` | the Solution template's arm: single pass recording first and last positions differing from `words[0]` when the ends agree; `O(n)` comparisons, `O(1)` space |
| `max_distance_unequal_words_brute.kara` | every pair `i < j`, literal span `j - i + 1` when the words differ; `O(n^2)` comparisons, `O(1)` space |
| `differential.kara` | the three arms against an independent per-left-index farthest-partner oracle, twenty properties in all, the structured harness cases, degenerate inputs, exhaustive sweeps over two- and three-word alphabets, metamorphic transforms of the random cases, the 20 big cases, large cases at `n = 100000` (star and Solution only), and the 1000 random cases |

Idiomatic probing notes. A `ref Vec[String]`
parameter, `String !=` on indexed elements,
`i64.max`, `Vec[Vec[String]]` harness cases
passed by index, `pool[...].clone()` into a
`Vec[String]` built by `push`,
`shown.join(" ")`, a `struct Solution {}`
with `impl Solution`, a nested range
starting at `i + 1`, `Vec.filled(n, "aa")`
with element assignment, and `else if`
relabelling were all probed with `karac
check` and runs and work as written. No gaps
(classification: none).

All three arms print the same 3 lines. The
first line is the answers of the three
illustrative examples above (3, 0, 2) plus
extras, in order: the empty array and a
single word, answering 0; `["a", "a"]`
answering 0 and `["a", "b"]` answering 2;
`["a", "a", "b"]` and `["a", "b", "b"]`,
answering 3; `["a", "a", "b", "a", "a"]`
answering 3, the lone differing word in the
middle; `["a", "b", "a", "a"]` answering 3
and `["a", "a", "a", "b", "a"]` answering 4;
`["a", "b", "c", "a"]` answering 3, not 4;
`["aa", "a", "aa"]` answering 2;
`["", "a", ""]` answering 2 and `["", ""]`
answering 0; `["a", "b", "b", "b", "a"]`
answering 4; `["a", "a", "b", "b", "a", "a"]`
answering 4; `["x", "y", "x", "y"]`
answering 4; and `["a", "b", "a", "b", "a"]`
answering 4: `3 0 2 0 0 0 2 3 3 3 3 4 3 2 2
0 4 4 4 4`; a big case folding the answers
over 20 cases from the LCG (seed `3706`,
`n = 300 + draw % 700` words from the pool
`["aa", "bb", "cc", "dd"]` by `draw % 4`;
draw is at most 32767, so `n` is in
`300..999` and the brute arm stays feasible)
(`big case: checksum 27245363`); and 1000
random cases from the LCG (seed `3706`
fresh: `n = 2 + draw % 39`, in `2..40`,
words from the same pool) (`1000 random
cases: checksum 601486189`). Every checksum
folds an answer as `check = (check * 131 +
got) % 1000000007`; answers are at most the
array length, so the fold is exact in `i64`.
`max_distance_unequal_words.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: for each
left index `i` it scans in from the end to
the farthest word unequal to `words[i]` and
takes the best span over `i`. Cases are the
1000 random harness cases, the 20 big
harness cases, the structured harness cases
with hardcoded answers, degenerate inputs,
exhaustive sweeps of every array of length
0..7 over `{"a", "b"}` and length 0..5 over
`{"a", "b", "c"}`, metamorphic transforms of
each random case (reversal, doubling every
word, relabelling the pool, dropping either
end), a lone-differing-word formula sweep,
and large cases where only the star and
Solution arms run: `n = 100000` with a lone
differing word in the middle answering
50001, at index 1 answering 99999, differing
words at indices 25000 and 75000 answering
75001, every word the same answering 0, and
alternating words answering 100000 (the brute
arm and the oracle are quadratic there).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is 0, or a span of at least 2 and at most the array length |
| P6 | the three illustrative examples, 3, 0 and 2, on the star arm |
| P7 | the structured harness cases, all arms against the oracle and the hardcoded answers |
| P8 | degenerate inputs (`[]`, `["only"]`, `["x", "x", "x"]`, `["", ""]`, `["", "x"]`), all arms against the oracle and the hardcoded answers |
| P9 | exhaustive sweeps: every array of length 0..7 over `{"a", "b"}` and length 0..5 over `{"a", "b", "c"}`, all arms against the oracle |
| P10 | reversing a random case keeps the answer |
| P11 | doubling every word doubles the answer (0 stays 0) |
| P12 | relabelling the pool words (`aa <-> bb`, `cc <-> dd`) keeps the answer |
| P13 | the star arm is deterministic |
| P14 | the answer is `n` exactly when the ends differ |
| P15 | if every word is the same, the answer is 0 |
| P16 | dropping the first or the last word never increases the answer |
| P17 | the 20 big cases, all arms against the oracle, folding to the harness big checksum |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum, and every regime occurs among the random cases (`n = 2` 38 times, `n = 40` 34, answer 0 16, answer `n` 759, answer `n - 1` 213, agreeing ends with a positive answer 225) |
| P19 | large cases at `n = 100000`, star and Solution only: lone differing word in the middle 50001, at index 1 99999, differing words at 25000 and 75000 75001, all equal 0, alternating 100000 |
| P20 | a lone differing word at position `k` of a constant array of length `n` answers `max(k + 1, n - k)`, swept over `n` in 2..11 and every `k`, on the star and Solution arms |

All 16,497 checks pass: `1000 cases:
checksum 601486189, 16497 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 2000 cases
generated in the loop. The LCG seeded `3706`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`)
continues across cases. Each case is 2000
copies of one 32-character pool word with a
single differing pool word near the middle:
`pos = 900 + draw % 201`, then the differing
word is `pool[1 + draw % 3]`; the pool words
differ only in their last character, so every
comparison scans the full word. This is the
hard shape for the star arm -- the ends agree
and the only differing word is interior, so
both inward scans run about half the array
instead of stopping at an end -- and the
answer is `max(pos + 1, 2000 - pos)`.
Generation is inside the timed region for
every implementation: each case builds its
array by pushing the pool word 2000 times,
then assigns the differing word. Kara and
Rust clone the pool word into owned strings;
C, Go and Python share the pool entries, as
is idiomatic there. The sink folds each
answer with `fold(check, ans)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`; answers are at most 2000, so
the fold is exact in `i64`. Every
implementation prints `2000 cases: checksum
260338164`; that sink was verified on the
Kara bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`,
with and without overflow checks), the C
mirror (`clang -O3`) and the Python mirror.
The Kara bench binary is built and measured
by the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain in this environment.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.5-0.9, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 237 ms |
| Rust (`rustc -O`) | 94 ms |
| Rust (`rustc -O`, overflow-checks) | 96 ms |
| C (`clang -O3`) | 20 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.38 s |
