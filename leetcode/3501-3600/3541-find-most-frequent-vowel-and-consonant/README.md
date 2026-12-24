# 3541. Find Most Frequent Vowel and Consonant

You are given a string `s` consisting of
lowercase English letters. Find the vowel
(`'a'`, `'e'`, `'i'`, `'o'`, or `'u'`) with
the maximum frequency and the consonant
(any other letter) with the maximum
frequency, and return the sum of the two
frequencies. If a class has no letter in
`s`, its frequency is 0.

```
s = "successes" -> 6
s = "aeiaeia" -> 3
```

In the first example the vowels are `u`
once and `e` twice, so the most frequent
vowel is `e` with frequency 2; the
consonants are `s` four times and `c`
twice, so the most frequent consonant is
`s` with frequency 4; the answer is
`2 + 4 = 6`. In the second there is no
consonant at all, and `a` appears three
times, so the answer is `3 + 0 = 3`.

**Constraints:** `1 <= s.length <= 100`,
`s` consists of lowercase English letters.
Each arm is `fn max_freq_sum(s: String)
-> i64` (the solution arm as
`Solution.max_freq_sum`; the brute arm as
`max_freq_sum_brute`), keeping LeetCode's
own method name (`maxFreqSum`) for the
question.

## Approaches

The answer is two independent maxima
added together, one per class, and the
only subtlety is the missing class: it
contributes 0, not an error and not the
other class's maximum. The three arms
count the letters three different ways;
only the star arm touches each character
exactly once with no per-letter state
beyond a fixed array.

| file | mechanism |
|---|---|
| `max_freq_sum.kara` ★ | single pass into a 26-slot count array (`c as i64 - 97`), then one scan of the slots routing slots 0, 4, 8, 14, 20 (a, e, i, o, u) to the vowel maximum and the other 21 to the consonant maximum; a missing class keeps its maximum at 0; O(n) time, O(1) space |
| `max_freq_sum_solution.kara` | the Solution template's arm: count into a `Map[char, i64]` through `entry/or_insert`, then fold the entries, routing each letter by a `match` on the five vowels; only letters that occur get an entry, so a missing class contributes 0; O(n) time, O(k) space |
| `max_freq_sum_brute.kara` | the statement literally: for each of the 26 letters, scan the whole string counting that letter, and fold the count into its class maximum; no count array, no map; O(26n) time, O(1) space |
| `differential.kara` | the three arms against an independent oracle (sort the characters, walk the runs of equal letters, fold each run length into its class maximum), thirteen more properties |

Idiomatic probing notes. Two gaps,
documented in the arms rather than
silently worked around. Probed,
`"aeiou".contains(c)` is rejected:
`error[E0200]: 'contains' takes a `Str`
pattern, found 'char'` (the diagnostic
suggests `c.to_string()`), so the solution
arm classifies with a `match` spelling out
the five vowels and the brute arm with an
explicit comparison chain. Probed, char
subtraction `c - 'a'` is also rejected:
`error[E0208]: type 'char' does not
implement trait Sub`, so the star arm
indexes its count array with
`c as i64 - 97`. Everything else probed
worked as written: `Map[char, i64]` with
`entry/or_insert` and `counts.iter()`
folding, `char.try_from(97 + pick)
.unwrap()` to build generated strings,
`s.chars().rev().collect()` and
`s.chars().count()`, `Vec[char].sort()`,
and a bare `String` parameter borrowing
its argument, so the same string can be
handed to every arm in turn. No other
diagnostic was hit and no other feature
gap was found.

All three arms print the same 3 lines: the
two examples above plus `"a"`, `"b"`
(single letters, one per class), `"aeiou"`
and `"bcdfg"` (each class alone, every
letter once), `"aaaa"`, `"zzzz"`,
`"aabbaa"`, `"queue"` (u and e tie as
vowels), `"rhythm"` (no vowel, h twice),
`"aeiouaeiou"`, `"bbbbbbaaaaaa"` (both
maxima 6), the whole alphabet,
`"mississippi"`, `"bookkeeper"`, `"abst"`
and `"yyzz"` (y is a consonant), in order:
`6 3 1 1 1 1 4 4 6 3 2 2 12 2 8 5 2 2`;
a big case folding the answer for every
string over the five letters a, e, i, b, c
of length 1..=6 (19,530 strings, built
from a base-5 code) (`big case: checksum
357475469`); and 1000 random strings from
the LCG (seed `3541`: length
`1 + draw % 100`, then that many letters
`draw % 26`, covering the full constraint
range) (`1000 random cases: checksum
789266654`). Every checksum folds as
`check = (check * 131 + got) % 1000000007`.
`max_freq_sum.py` mirrors the ★ arm (the
same 26-slot count list) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle: sort
the characters and walk the runs of equal
letters -- each run's length is that
letter's frequency, folded into its class
maximum. No count array (the star arm), no
map (the solution arm), no per-letter
rescans (the brute arm); the answer comes
from the sorted order alone. 1000 random
cases from the LCG (seed `3541`, the same
generation as the harness).

| | property |
|---|---|
| P1 | the three arms equal the sorted-runs oracle |
| P2 | the answer lies in `1..=length`, and is at least 2 when both classes appear |
| P3 | reversing the string changes nothing |
| P4 | sorting the characters changes nothing |
| P5 | appending an `a` raises the vowel maximum to the better of the old one and the new a-count |
| P6 | appending a `b` likewise for the consonant maximum |
| P7 | doubling the string doubles the answer |
| P8 | deleting every consonant leaves exactly the vowel maximum |
| P9 | deleting every vowel leaves exactly the consonant maximum |
| P10 | a single character answers 1 |
| P11 | the two examples, on every arm |
| P12 | appending a `y` follows the same rule as P6 |
| P13 | rotating the string changes nothing |
| P14 | the arms agree |

All 22,000 checks pass: `1000 cases:
checksum 789266654, 22000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 100,000
strings of length 100 generated in the
loop from the LCG (seed `3541`): each
character advances `seed = (seed *
1103515245 + 12345) % 2147483648` and
takes the letter `(seed / 65536) % 26`,
and the checksum folds in every answer as
`check = (check * 131 + got) % 1000000007`.
Generation is inside the timed region for
every implementation; it is one LCG step,
one division and one character push per
character, the same order of work as the
arm's counting pass. Every implementation
prints `100000 strings: checksum
472505677`; that sink was verified on the
Kara bench source (via `karac __mir-run`),
the Rust mirror, the C mirror and the
Python mirror, and `bench.sh` checks the
compiled Kara sink against the Rust, C and
Go mirrors before timing. The workload is
sized so the Python mirror runs in about
eleven seconds; the compiled mirrors
process ten million characters each.

BENCHTAB

Measured by hand under the build lock (load about 2.6, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 52 ms, Rust 43 ms (48 ms overflow-checks), C 30 ms, Python 3.74 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
