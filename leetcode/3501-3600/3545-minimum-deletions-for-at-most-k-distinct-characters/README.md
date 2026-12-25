# 3545. Minimum Deletions for At Most K Distinct Characters

You are given a string `s` of
lowercase English letters and an
integer `k`. Delete the minimum
number of characters from `s` so
that the remaining string has at
most `k` distinct characters.
Return that minimum number of
deletions.

```
s = "abc", k = 2 -> 1
s = "aabb", k = 2 -> 0
s = "yyyzz", k = 1 -> 2
```

In the first example one of the
three letters must go whole, which
is one deletion. In the second
there are already only two distinct
letters, so nothing is deleted. In
the third, keeping the three `y`s
and deleting both `z`s (2) beats
keeping the `z`s and deleting the
three `y`s.

**Constraints:** `1 <= len(s) <= 16`,
`1 <= k <= 16`, `s` is lowercase
English letters. Each arm is
`fn min_deletion(s: String, k: i64)
-> i64` (the solution arm as
`Solution.min_deletion`; the brute
arm as `min_deletion_brute`),
keeping LeetCode's own method name
(`minDeletion`) for the question.
The arms are general in the length
of `s` and in `k`, past the stated
caps: the harness's big case uses a
120-character string and one extra
asks `k = 26`, and the bench uses
strings of length 1000.

## Approaches

Deleting part of a letter never
helps: a letter counts as distinct
until its last copy goes, so an
optimal deletion set is a set of
whole letters, and the cheapest
letters to remove are the least
frequent ones. Keeping the `k` most
frequent letters and deleting the
smallest `distinct - k` frequencies
whole is optimal; the three arms
reach that answer three different
ways.

| file | mechanism |
|---|---|
| `min_deletion.kara` ★ | one pass into a 26-slot frequency array, collect the nonzero frequencies, sort them, sum the smallest `distinct - k`; O(n + 26 log 26) time, O(26) space |
| `min_deletion_solution.kara` | the Solution template's arm: count into a `Map[char, i64]` through `entry`/`or_insert`, then repeatedly extract the smallest remaining frequency by scanning for the minimum and overwriting its slot with a sentinel (`len(s) + 1`), no full sort; O(n + 26^2) time |
| `min_deletion_brute.kara` | the statement literally: distinct letters in first-appearance order, each frequency counted by rescanning `s`, plain recursion enumerates every keep/delete subset of letters (the keep branch only while a distinct slot is free), recording the deletion count of every leaf that kept at most `k` letters |
| `differential.kara` | the three arms against an independent oracle (frequency-of-frequencies histogram walked downward), fourteen more properties |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found: the 26-slot
count array indexed by `c as i64 -
97`, `freqs.sort()` on a `Vec[i64]`,
`Map[char, i64]` with `Map.new()`
and `*counts.entry(c).or_insert(0)
+= 1`, iterating `counts.iter()` as
`(_letter, count)` pairs,
`char.try_from(97 + pick).unwrap()`
to build generated strings,
`s.clone()` with `push_str(s)` for
the doubled string, and
`String.from_utf8(s.bytes().iter()
.rev().collect()).unwrap()` for the
reversed string in the differential.
The brute arm's subset enumeration
is why the harness keeps its
distinct-letter counts small (at
most 9 in the random cases, 10 in
the big case): a full-alphabet
extra at `k = 16` would ask it for
2^26 subsets.

All three arms print the same 3
lines: the three examples above
plus a single letter at `k = 1` and
at the `k` maximum 16, two distinct
letters at `k = 1` and `k = 2`,
`"abc"` at `k = 3` and `k = 1`,
`"aabbc"` at `k = 2` and `k = 1`,
three letter groups of sizes 3, 3,
2 at `k = 1` and `k = 2`, nine
distinct letters twice at `k = 16`
and three distinct letters at
`k = 26` (more slots than letters
either way, so 0), `"mississippi"`
at `k = 2` and `k = 3`,
`"bookkeeper"` at `k = 2`, three
groups of four at `k = 2`,
`"abacaba"` at `k = 1` and `k = 2`,
and one letter repeated at `k = 1`,
in order: `1 0 2 0 0 1 0 0 2 1 3 5
2 0 0 3 1 5 4 3 1 0`; a big case
(one string of length 120 over a
10-letter alphabet, LCG seed
`1234567`, sweeping `k` over
`1..=11` and folding every answer,
so the boundary where distinct
crosses `k` is crossed wherever it
falls) (`big case: checksum
482782914`); and 1000 random cases
from the LCG (seed `3545`: length
`1..=16`, an alphabet size `2..=9`,
letters drawn modulo the alphabet
size, then `k` in `1..=10`, so
length and `k` stay inside the
stated constraints while the
alphabet cap keeps the brute arm's
enumeration feasible) (`1000 random
cases: checksum 273989250`). Every
checksum folds as `check = (check *
131 + got + 1) % 1000000007`, the
same fold in every arm, the Python
mirror and the differential.
`min_deletion.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: each letter's frequency is
counted by rescanning `s` for that
letter, `hist[f]` counts the letters
occurring `f` times, and walking
`f` downward while taking up to `k`
letters gives the most characters
any `k` distinct letters can keep;
the answer is `len(s)` minus that.
No sorted frequency list (the star
arm), no map with extract-min (the
Solution arm), no subset
enumeration (the brute arm). 1000
random cases from the LCG (seed
`3545`, the same generation as the
harness).

| | property |
|---|---|
| P1 | the three arms equal the histogram oracle |
| P2 | the answer lies in `0..=len(s)`, and is 0 exactly when `distinct <= k` |
| P3 | at `k = 26` and at `k = distinct` the answer is 0 |
| P4 | at `k = 1` the answer is `len(s)` minus the largest frequency |
| P5 | one more distinct slot never deletes more |
| P6 | while `distinct > k` the extra slot strictly helps; otherwise the answer is already 0 |
| P7 | reversing the string changes nothing |
| P8 | cyclically relabelling every letter (`z -> a`) changes nothing |
| P9 | doubling the string doubles the answer |
| P10 | appending a letter that already occurs leaves the answer unchanged or one higher |
| P11 | appending a brand-new letter costs exactly one more deletion when `distinct >= k`, and nothing when a slot is free |
| P12 | the three examples, on every arm |
| P13 | a string of one repeated letter needs no deletions |
| P14 | the arms agree |
| P15 | one slot short of distinct deletes exactly the least frequent letter whole |

All 28,000 checks pass: `1000
cases: checksum 273989250, 28000
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 30,000
strings of length 1000 generated in
the loop from the LCG (seed
`3545`): each character advances
`seed = (seed * 1103515245 + 12345)
% 2147483648` and takes the letter
`(seed / 65536) % 26`, and case `i`
is asked `k = 1 + i % 26`, so every
`k` from 1 to 26 is exercised and
the strings are far past the stated
length cap, which the arm is
general in. Generation is inside
the timed region for every
implementation; it is one LCG step,
one division and one character push
per character, the same order of
work as the arm's counting pass.
The Python mirror keeps the string
as a `bytearray` and counts by byte
value; the generated letters and
answers are the same. Every
implementation prints `30000
strings: checksum 82068460`; that
sink was verified on the Kara bench
source (compiled with
`karac build --release`,
`KARAC_AUTO_PAR=0`), the Rust
mirror, the C mirror and the Python
mirror, and `bench.sh` checks the
compiled Kara sink against the
Rust, C and Go mirrors before
timing. The workload is sized so
the compiled mirrors run in the low
hundreds of milliseconds; they
process thirty million characters
each.

BENCHTAB

Measured by hand under the build
lock (load about 1.5, sibling work
on the same VM, so medians are
soft), one warmup then medians of
5 whole-process runs (Python 3):
Kara 144 ms, Rust 149 ms (143 ms
overflow-checks), C 122 ms, Python
9.89 s. Sinks identical across
Kara/Rust/C/Python; Go mirror
untested, no Go toolchain.
