# 3692. Majority Frequency Characters

You are given a string `s` consisting of
lowercase English letters. For each integer
`k`, the frequency group `k` is the set of
characters that occur exactly `k` times in
`s`. The majority frequency group is the
group with the largest number of distinct
characters; if two or more groups tie, the
group with the larger `k` is the majority
frequency group. Return a string containing
the characters of the majority frequency
group, in sorted order.

```
s = "aaabbbccdddde" -> "ab"
s = "abcd" -> "abcd"
s = "pfpfgi" -> "fp"
```

In the first example `a` and `b` occur 3
times each, `c` 2 times, `d` 4 times and
`e` once, so the groups are `{a, b}` at
`k = 3`, `{c}` at `k = 2`, `{d}` at `k = 4`
and `{e}` at `k = 1`; the `k = 3` group has
the most distinct characters, giving `"ab"`.
In the second every character occurs once,
so the single group at `k = 1` is all four
letters. In the third `p` and `f` occur
twice and `g` and `i` once, so the `k = 2`
group `{f, p}` ties the `k = 1` group
`{g, i}` at two distinct characters and
wins on the larger `k`, giving `"fp"`.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`1 <= s.length <= 100` and `s` consists only
of lowercase English letters. Each arm is
`fn majority_freq(s: ref String) -> String`
(the solution arm as
`Solution.majority_freq`; the brute arm as
`majority_freq_brute`). The arms also answer
the empty string, outside the constraints,
with `""`, and characters outside `a..z` by
the same literal grouping.

The distinct characters are partitioned by
their frequency, and the majority group is
the lexicographic maximum of
`(group size, k)`: most distinct characters
first, larger `k` only to break a tie. Two
traps follow. It is not the most frequent
characters that win -- in the first example
`d`, the single most frequent character,
loses because its group has one distinct
character -- and a tie goes to the larger
`k`, not the smaller, which is the whole
content of the third example. The answer is
sorted, not in order of first appearance
(`"fp"`, not `"pf"`), and its length is at
most the number of distinct characters, so
at most 26 on lowercase input.

## Approaches

The star arm uses two tables: a 26-slot
count table indexed by `c - 'a'`, then a
group-size table indexed by frequency `k`
counting how many distinct characters land
in each group. Scanning `k` upward and
updating on a strictly larger group, or an
equal nonempty group, leaves the majority
`k` with the tie already resolved toward
larger `k`, and the letters with that count
are collected and sorted. The Solution arm
counts in a `Map[char, i64]`, builds a
second `Map[i64, i64]` from frequency to
group size, and takes the lexicographic
maximum of `(group size, k)` over the map;
that maximum is unique, so unspecified map
iteration order cannot change it, and the
picked characters are sorted before joining.
The brute arm keeps no table at all: it
sorts `s`, run-length encodes the sorted
string into `(char, count)` pairs in sorted
order, rescans the pair list for each pair
to count how many pairs share its
frequency, and emits the pairs whose count
is the winning `k`. The differential checks
all three against an independent oracle that
lists the distinct characters in order of
first appearance, recounts each one in `s`
from scratch, enumerates every candidate
`k`, builds that group literally from the
recounts, and keeps the largest group, ties
toward larger `k`.

| file | mechanism |
|---|---|
| `majority_freq.kara` ★ | 26-slot count table, then a group-size table indexed by `k`; scan `k` upward updating on `>` or equal-nonempty (tie to larger `k`), collect the letters with the winning count and sort; `O(n)` time, `O(n)` space for the group table |
| `majority_freq_solution.kara` | the Solution template's arm: `Map[char, i64]` counter, `Map[i64, i64]` frequency-to-group-size, lexicographic maximum of `(group size, k)`, collect and sort; expected `O(n)` time, `O(distinct)` space |
| `majority_freq_brute.kara` | sort `s`, run-length encode into `(char, count)` pairs, rescan the pairs for each pair to size its group, emit the winning `k`'s pairs in sorted order; `O(n log n + d^2)` time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (distinct characters in first-appearance order, each recounted from scratch, then enumerate every `k` and build the group literally -- no count table, no maps, no sorting or run-length encoding), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `Vec.filled(26, 0)`
and `Vec.filled(n + 1, 0)` for the star
arm's tables, indexing by `c as i64 - 'a' as
i64`, `(b'a' + i as u8) as char` to turn a
slot back into a letter, `picked.sort()` on
a `Vec[char]`, `*counts.entry(c).or_insert(0)
+= 1` and `for (c, n) in counts.iter()` in
the Solution arm, and `s.sorted()` with tuple
replacement `pairs[last] = (c, pairs[last].1
+ 1)` in the brute arm were all probed with
`karac check` and runs and work as written.
One gap: there is no counter or group-by
helper -- `s.counter()` is error E0236, "no
method 'counter' on type 'String'", and
`s.chars().group_by(|c| c)` is error E0236,
"no method 'group_by' on type 'StrChars'" --
so every arm builds its frequency groups by
hand (classification: stdlib surface, worked
around with the tables, maps and recount; no
other gaps).

All three arms print the same 3 lines. The
first line is the three examples plus extras,
each answer as `[result]` (empty as `[]`),
space-separated: the examples
`"aaabbbccdddde"`, `"abcd"` and `"pfpfgi"`;
the empty string; lone `"a"` and `"z"`;
`"aa"`; `"zyx"` answering `"xyz"`; `"aabb"`;
`"aab"` and `"abb"`, where the doubled
letter wins the size tie on larger `k`;
`"abcab"`; `"aaabbbcc"`; four doubled letters
and `"abcdabcd"`, each answering `"abcd"`;
the whole alphabet answering itself;
`"zzzyyyxxw"` answering `"yz"`;
`"mississippi"` answering `"is"`; `"banana"`
answering `"a"`, every group of size one so
the largest frequency wins; `"bookkeeper"`
answering `"bpr"`, the `k = 1` group beating
the `k = 2` group; `"aabbbcccc"` and
`"aaabbc"`, all groups of size one;
`"zyzzy"`; ten `a`'s; `"abcdeabcdeabc"`
answering `"abc"`; five doubled letters
answering `"abcde"`; `"abccdd"`, where the
`k = 2` group ties the `k = 1` group and wins
on larger `k`; and `"abbbcc"`:
`[ab] [abcd] [fp] [] [a] [z] [a] [xyz] [ab]
[a] [b] [ab] [ab] [abcd] [abcd]
[abcdefghijklmnopqrstuvwxyz] [yz] [is] [a]
[bpr] [c] [a] [z] [a] [abc] [abcde] [cd]
[b]`; a big case of 200 strings of length
100, the constraint ceiling, over `a..z` from
the LCG (seed `3692`) (`big case: checksum
342717096`); and 1000 random cases from the
LCG (seed `3692`, fresh: length uniform in
`1..20`, letters uniform in `a..e`, so 282
cases tie for the largest group size, 304
answer from the `k = 1` group and 696 from a
group with `k > 1`, 202 answers are a single
character, 127 cases are all-distinct, 67
have one distinct character, 845 have more
than one frequency group, and 52 are
singletons) (`1000 random cases: checksum
725951624`). Every checksum folds a result as
`fold(check, result length)` then
`fold(check, char code)` per character, where
`fold(check, v) = (check * 131 + v) %
1000000007`. `majority_freq.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it lists
the distinct characters in order of first
appearance, recounts each one in `s` from
scratch, then enumerates every candidate
frequency `k` from 1 to the length and builds
that group literally from the recounts,
keeping the group that is largest, ties
toward the larger `k` -- so no counting table
as in the star arm, no hash maps as in the
Solution arm, and no sorting or run-length
encoding as in the brute arm. Cases are 1000
random cases from the LCG (seed `3692`, the
same generation as the harness), the 200 big
cases, the structured harness cases, and
degenerate and out-of-constraint inputs (the
empty string, the whole alphabet forwards and
backwards, 100 and 150 copies of one letter,
75 copies each of `a` and `b`, and 60 `a`'s
with 40 each of `b` and `c`, past the ceiling).
The checksum folds each oracle answer as in
the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the answer is sorted, with no character repeated |
| P7 | every answer character occurs in `s`, all the same number of times |
| P8 | no distinct character outside the answer shares that frequency (the group is complete) |
| P9 | no frequency group beats the answer: none larger, none the same size with a larger `k` |
| P10 | the answer is nonempty and no longer than the distinct count or 26 |
| P11 | reversing the input changes nothing |
| P12 | sorting the input changes nothing |
| P13 | duplicating the whole input changes nothing (every frequency doubles, same partition) |
| P14 | shifting every letter `a..e` to `f..j` shifts the answer the same way |
| P15 | restricting `s` to the answer characters leaves the answer unchanged |
| P16 | the answer characters account for `best_k * answer length <= n` positions |
| P17 | the frequency groups partition the distinct characters |
| P18 | an all-distinct input answers its sorted self; a one-distinct input answers that character |
| P19 | the star arm is deterministic |
| P20 | each generated case is in the valid domain |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | tie, `k = 1`, `k > 1`, single-character-answer, all-distinct, one-distinct, multi-group and singleton inputs all actually occur among the random cases (282, 304, 696, 202, 127, 67, 845 and 52) |

All 19,725 checks pass: `1000 cases:
checksum 725951624, 19725 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded `3692`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`) continues
across cases, and each case is a string of 100
lowercase letters -- the constraint ceiling --
each letter `'a' + draw % 26` after one LCG
step, so each of the 26 letters occurs about
4 times and the majority group runs from 4 to
14 distinct characters, about 7 on average.
Each case counts its letters into the 26-slot
table, builds the group-size table, picks the
majority group (most distinct, ties toward
larger `k`) and collects it sorted; generation
is inside the timed region for every
implementation. The sink folds each result as
`fold(check, result length)` then
`fold(check, char code)` per character, where
`fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`20000 cases: checksum 565262614`; that sink
was verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`, with and without overflow checks,
the same two tables), the C mirror (`clang
-O3`, the same tables over byte buffers) and
the Python mirror. The Kara bench binary is
built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.5, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 32 ms |
| Rust (`rustc -O`) | 36 ms |
| Rust (`rustc -O`, overflow-checks) | 37 ms |
| C (`clang -O3`) | 18 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.27 s |
