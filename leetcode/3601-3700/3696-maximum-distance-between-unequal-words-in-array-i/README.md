# 3696. Maximum Distance Between Unequal Words in Array I

You are given an array `words`. Return the
maximum of `j - i + 1` over indices `i < j`
with `words[i] != words[j]`, or `0` when no
such pair exists.

This is a premium problem. The secondary
examples are unreliable, so the examples
below are illustrative ones, verified
against the Python mirror rather than quoted
from LeetCode, and the constraints are
secondary-source values, flagged as such:
`1 <= words.length <= 100`, each word of
length at most `10`, consisting only of
lowercase English letters. If the real
constraints differ, the arms still answer
the literal question on any input.

```
words = ["apple", "banana", "cherry"] -> 3
words = ["same", "same", "same"] -> 0
words = ["a", "a", "b", "a", "a"] -> 3
words = ["x", "y", "x"] -> 2
```

In the first illustrative example the
endpoints already differ, so the whole array
counts. In the second every word is the
same, so there is no unequal pair and the
answer is `0`. In the third the endpoints
match and the lone `"b"` sits in the middle:
it pairs with an `"a"` two positions away on
either side for a span of `3`, and no wider
unequal pair exists -- shrinking one end at
a time from the full length would wrongly
promise `4`. In the fourth the `"y"` pairs
with either `"x"` for a span of `2`.

Each arm is
`fn max_distance_words(words: ref Vec[String]) -> i64`
(the solution arm as
`Solution.max_distance_words`; the brute arm
as `max_distance_words_brute`). The arms
also answer the empty array and a singleton,
outside the secondary constraints, with `0`,
and words of any case or length by the same
exact, case-sensitive string equality:
`"ab"` is not `"a"`, `"A"` is not `"a"`, and
the empty word is a word like any other.

Only the endpoints can be optimal. For a
fixed right end `j`, the widest unequal pair
ending at `j` starts at the first index whose
word differs from `words[j]`, and that start
only moves left as `j` moves right, so the
best right end is the last one; mirrored, the
best left end is the first one. Two traps
follow. The answer is the inclusive span
`j - i + 1`, not the gap `j - i`, so an
adjacent unequal pair answers `2`, not `1`.
And when the endpoints match, the answer is
not automatically `n - 1`: it is `n` minus
the run of the endpoint word at the nearer
end, which the third example shows dropping
to `3` at `n = 5`. The answer is `0` exactly
when at most one distinct word occurs, the
full length exactly when the endpoints
differ, and otherwise between `2` and
`n - 1`.

## Approaches

The star arm runs two endpoint scans: the
first index whose word differs from the last
word gives a candidate spanning to the end,
and the last index whose word differs from
the first word gives a candidate spanning
from the start; the answer is the wider of
the two, and `0` when both scans run off the
end because every word is equal. Each scan
stops at its first hit. The Solution arm
records each distinct word's first and last
occurrence in a `Map[String, (i64, i64)]`,
then takes the widest span
`last[b] - first[a] + 1` over ordered pairs
of distinct words: that span is itself an
unequal pair, and every unequal pair is
dominated by the span of its two words, so
the maximum span is the answer. The brute
arm transcribes the definition: every pair
`i < j` is examined and the widest unequal
span wins. The differential checks all three
against an independent oracle that enumerates
endpoint pairs by span length, longest first,
and returns the first length whose endpoints
differ.

| file | mechanism |
|---|---|
| `max_distance_words.kara` ★ | endpoint scan: first index differing from the last word, last index differing from the first word, wider span wins; worst-case `O(n)` comparisons, `O(1)` extra space |
| `max_distance_words_solution.kara` | the Solution template's arm: `Map[String, (i64, i64)]` first/last occurrence per distinct word, widest `last[b] - first[a] + 1` over ordered distinct pairs; expected `O(n + d^2)` time for `d` distinct words, `O(d)` space |
| `max_distance_words_brute.kara` | all pairs `i < j`, widest unequal span `j - i + 1`; `O(n^2)` comparisons, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (endpoint pairs enumerated by span length, longest first -- no endpoint scan, no occurrence map, no running maximum over pairs), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `words.len()`,
in-place exact comparison
`words[i] != words[n - 1]` with no clone,
`words.first()` / `words.last()` returning
`Some(word)`, `words.contains("b")`, and
`words.iter().position(|w| *w != "a")` /
`rposition` returning `Some(index)` in the
star arm; `span.entry(words[i].clone())
.or_insert((i, i))` with the entry then
overwritten as `*entry = (entry.0, i)` to
advance the last occurrence, and
`for (_word, fl) in span.iter()` with
`fl.0` / `fl.1` reads in the Solution arm;
and the inner range `i + 1..n` in the brute
arm were all probed with `karac check` and
runs and work as written. One gap: a `String`
cannot be moved out of a `Vec` element, so
building a new `Vec[String]` from `pool[...]`
or keying a map by `words[i]` is error
`E0515`, "cannot move a non-`Copy` value out
of a collection element", and needs
`.clone()` -- the map key is cloned even when
the word is already present (classification:
ownership surface, worked around with clone;
no other gaps).

All three arms print the same 3 lines. The
first line is the four illustrative examples
plus extras, answers space-separated: the
examples `["apple", "banana", "cherry"]`,
`["same", "same", "same"]`,
`["a", "a", "b", "a", "a"]` and
`["x", "y", "x"]`; the empty array; a
singleton; `["a", "a"]`; `["a", "b"]` and
`["b", "a"]`; endpoints differing at length
3 both ways; `["a", "b", "a"]`; a lone `"b"`
one in from either end at length 4; a lone
`"b"` in the middle of seven `"a"`s;
`["a", "b", "c", "a"]`; `["ab", "a", "ab"]`,
exact equality; `["", "a", ""]`, the empty
word; `["a", "A", "a"]`, case-sensitive;
`["x", "x", "y", "z", "x"]` and its mirror;
five distinct words; alternating `"a"`/`"b"`
at lengths 5 and 4; ten `"a"`s; five `"a"`s,
a `"b"`, five `"a"`s;
`["cat", "dog", "cat", "dog", "cat"]`; and
`["one", "two", "three", "one"]`:
`3 0 3 2 0 0 0 2 2 3 3 2 3 3 4 3 2 2 2 4 4 5
4 4 0 6 4 3`; a big case of 200 arrays of
length 100, the secondary constraint ceiling,
each word `"b"` when the LCG draw (seed
`3696`) is a multiple of 8 and `"a"`
otherwise (`big case: checksum 673988216`);
and 1000 random cases from the LCG (seed
`3696`, fresh: length uniform in `1..12`,
each word drawn from the pool
`["a", "a", "a", "b", "c"]`, so 169 cases
answer `0`, 509 answer the full length, 239
answer one less than the length, 83 shrink
deeper than that, 92 are singletons, 54 are
all-distinct, 399 have equal endpoints, and
520 use three distinct words against 311
using two) (`1000 random cases: checksum
60226363`). Every checksum folds each answer
with `fold(check, ans)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. `max_distance_words.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it
enumerates endpoint pairs by span length,
longest first -- for each length from `n`
down to `2`, every `i` with
`j = i + length - 1` -- and returns the first
length whose endpoints differ, or `0` -- so
no endpoint scan as in the star arm, no
first/last occurrence map as in the Solution
arm, and no running maximum over `i < j`
pairs as in the brute arm. Cases are 1000
random cases from the LCG (seed `3696`, the
same generation as the harness), the 200 big
cases, the structured harness cases, and
degenerate and out-of-constraint inputs (the
empty array, a singleton, an equal and an
unequal pair, 100 and 150 copies of one word,
75 alternating `"a"`/`"b"` pairs, a lone
`"b"` buried between 60 `"a"`s on each side,
and ten-letter words, past the secondary
ceiling). The checksum folds each oracle
answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the illustrative examples |
| P6 | bounds: the answer is `0` or a span in `2..n`, and `0` exactly when at most one distinct word occurs |
| P7 | achievability: a positive answer is realized by an unequal pair at exactly that span; a zero answer has no unequal pair |
| P8 | optimality, literally: no unequal pair spans wider than the answer |
| P9 | the full length is answered exactly when the endpoints differ |
| P10 | reversing the array changes nothing |
| P11 | relabeling every word (`a`→`x`, `b`→`y`, `c`→`z`) changes nothing |
| P12 | appending a word, already present or brand new, never shrinks the answer and never passes the new length |
| P13 | dropping the first or the last word never grows the answer |
| P14 | two or more distinct words answer at least `2`; one distinct word answers exactly `0` |
| P15 | equal endpoints cap the answer at `n - 1` |
| P16 | appending a copy of the first word never shrinks the answer |
| P17 | the endpoint-scan characterization, recomputed from the first index differing from the last word and the last index differing from the first |
| P18 | an all-distinct input of length at least 2 answers its full length; a one-distinct input answers `0` |
| P19 | the star arm is deterministic |
| P20 | each generated case is in the valid domain |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | zero, full-length, `n - 1`, deeper-shrink, singleton, all-distinct, equal-endpoint and two/three-distinct inputs all actually occur among the random cases (169, 509, 239, 83, 92, 54, 399, 311 and 520) |

All 19,727 checks pass: `1000 cases:
checksum 60226363, 19727 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded `3696`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`) continues
across cases, and each case is an array of
100 words -- the secondary constraint ceiling
-- each word `"b"` when the draw is a multiple
of 8 and `"a"` otherwise, so about twelve
words in a hundred are `"b"`, the endpoints
usually match, and the answer shrinks in from
100 by the run of `"a"`s at the nearer end
(answers run from 57 to 100, with 4357 of the
20000 answering the full 100). Each case runs
the two endpoint scans and takes the wider
span; generation is inside the timed region
for every implementation. The sink folds each
answer with `fold(check, ans)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`20000 cases: checksum 993931512`; that sink
was verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`, with and without overflow checks,
a `Vec<String>` of one-letter words), the C
mirror (`clang -O3`, the same scans over a
byte buffer, since the workload's words are
single lowercase letters) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.2-1.7, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 15 ms |
| Rust (`rustc -O`) | 131 ms |
| Rust (`rustc -O`, overflow-checks) | 218 ms |
| C (`clang -O3`) | 7 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.86 s |
