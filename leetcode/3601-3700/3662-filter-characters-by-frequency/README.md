# 3662. Filter Characters by Frequency


**Premium problem -- statement not
directly readable.** LeetCode 3662 is
premium, so the official statement,
examples, and constraints could not be
read from LeetCode itself. What public
mirrors verify is the shape,
consistently across three of them: an
Easy string problem (topics Hash Table,
String, Counting) whose signature is
`filterCharacters(s, k)`, asking for the
characters of a lowercase string `s`
that occur fewer than `k` times in the
whole string, every occurrence kept,
order preserved, empty string when none
qualify. The two examples and the
constraints below are as reported by two
of those mirrors and checked
arithmetically here -- mirror-verified,
not quoted from LeetCode; one mirror's
extra test case was arithmetically wrong
(it claimed "abacabad" at k = 3 gives
"dddd"; the frequencies give "bcbd") and
was not used.


You are given a string `s` consisting of
lowercase English letters and an integer
`k`. Construct a new string containing
only those characters of `s` which
appear fewer than `k` times in the
entire string. The order of characters
in the new string must be the same as
their order in `s`, and every occurrence
of a qualifying character is kept.
Return the resulting string, or the
empty string if no character qualifies.


```
s = "aadbbcccca", k = 3 -> "dbb"
s = "xyz", k = 2 -> "xyz"
```

In the first example `a` appears 3
times, `d` once, `b` twice and `c` 4
times; only `d` and `b` appear fewer
than 3 times, and preserving their order
gives `"dbb"`. In the second, each
character appears once, fewer than 2, so
the whole string is returned.


**Constraints (mirror-reported, see the
flag above):** `1 <= s.length <= 100`,
`s` consists of lowercase English
letters, `1 <= k <= s.length`. Each arm
is `fn filter_characters(s: ref String,
k: i64) -> String` (the solution arm as
`Solution.filter_characters`; the brute
arm as `filter_characters_brute`). The
arms also answer the degenerate cases
outside the constraints: the empty
string gives the empty string, `k <= 1`
gives the empty string (every character
present occurs at least once, so none
occurs fewer than `k` times), `k` above
the length keeps the whole string, and
characters outside `a..z` -- uppercase,
spaces, non-ASCII -- are counted and
filtered by exactly the same rule.


The key observation is that whether a
character is kept depends only on its
total frequency in `s`, never on where
it stands: all occurrences of a
character are kept together or dropped
together. So the frequencies can be
counted once, in a first pass, and a
second pass over `s` in order then keeps
each character whose count is below `k`.
The strictness of the comparison is the
whole boundary: a character occurring
exactly `k` times is dropped, which is
why `k = 1` always answers empty.


## Approaches


The star arm counts letters into a fixed
26-slot table indexed by `c - 'a'` and
pushes each character whose slot is
below `k` into the output; characters
outside `a..z` go into a small overflow
list of `(char, count)` pairs searched
linearly, which stays empty on
constraint-abiding input. The Solution
arm counts in a `Map[char, i64]` instead
and filters `s.chars()` by the stored
count: it needs no alphabet assumption
and no overflow list, and pays a hash
lookup per character in both passes
where the star arm indexes a table. The
brute arm is the statement literally: no
table at all, the whole string recounted
from scratch at every position to decide
that position's character. It assumes
nothing about counting once, which is
what lets it validate the other arms'
two-pass modelling. The differential
checks all three against an independent
oracle that sorts a copy of the
characters and scans the runs of equal
characters to decide which distinct
characters qualify, then keeps the
original characters in that kept set.


| file | mechanism |
|---|---|
| `filter_characters.kara` ★ | frequency count in a fixed 26-slot `Vec[i64]` table (`Vec.filled(26, 0)`, indexed by `c as i64 - 'a' as i64`) plus a linear overflow list for characters outside `a..z`, then a filtering pass pushing into a `String`; `O(n)` time, `O(1)` space besides the output |
| `filter_characters_solution.kara` | the Solution template's arm: frequency count in a `Map[char, i64]` via `entry(c).or_insert(0)`, then `s.chars().filter(...)` by stored count, collected; expected `O(n)` time, `O(distinct)` space besides the output |
| `filter_characters_brute.kara` | literal definition: at every position, recount that character over the whole string and keep it exactly when the recount is below `k`; `O(n^2)` time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (sort a copy of the characters, scan runs to build the kept set, filter the original by membership -- no table, no Map, no recount), twenty-three properties in all, plus the structured harness cases, degenerate inputs, a length-100 ceiling string, length-100000 stress strings, the 200 big-case strings, and the 1000 random cases |

Idiomatic probing notes. `Vec.filled(26,
0)` for the star arm's table (a `[0;
26]` literal builds an `Array`, not a
`Vec` -- error[E0200] names
`Vec.filled`), indexing by `c as i64 -
'a' as i64` (`char` does not implement
`Sub`, error[E0208], so the casts are
the spelling), `String.new()` with
`out.push(c)`, counting with
`*counts.entry(c).or_insert(0) += 1`,
and filtering with `s.chars().filter(|c|
(counts.get(c) ?? 0) < k).collect()` in
the Solution arm were all probed with
`karac check` and runs and work as
written. The filter closure receives the
`char` by value (writing `*c` is
error[E0209], a `char` is copied),
`counts.get(c)` is an `Option[ref i64]`
read with the `??` default (there is no
`.copied()` on it; error[E0236] names
`.cloned()` and `??`), and the oracle's
`s.chars().collect().sorted()` chain
fails with error[E0236] -- the
`collect()` has no target type to settle
its open type parameter -- so the
collected `Vec[char]` is bound with its
type first and sorted after. No gaps
(classification: none; every rejected
spelling is designed API with the
alternative named in the error or at
hand).


All three arms print the same 3 lines.
The first line is the two examples
(`[dbb] [xyz]`) plus extras, each answer
as `[result]` with empty as `[]`, in
order: four copies at `k = 2` (`[]`); a
single letter at `k = 1` (`[]`) and at
`k = 2` (`[a]`); three doubled letters
at `k = 3` (`[aabbcc]`); three letters
each exactly `k = 2` times (`[]`, the
strict-inequality boundary); a mixed
string whose only frequent letter is
`a`, four times, at `k = 3` (`[bcbd]`);
`"programming"` at `k = 2`, keeping the
singletons in order (`[poain]`); three
`a`'s, two `b`'s and a `c` at `k = 3`
(`[bbc]`); reverse-alphabet singletons
at `k = 1` (`[]`) and `k = 2` (`[zyx]`,
original unsorted order); `"banana"` at
`k = 2` (`[b]`) and at `k = 3`
(`[bnn]`); `"mississippi"` at `k = 3`
(`[mpp]`); four `a`'s around two `b`'s
at `k = 3` (`[bb]`); five doubled
letters at `k = 3` (`[abcdeabcde]`) and
at `k = 2` (`[]`); five `z`'s around a
`y` at `k = 4` (`[y]`); the whole
alphabet at `k = 2` (kept whole) and at
`k = 1` (`[]`); ten copies at `k = 10`
(`[]`, frequency equals `k`) and at `k =
11` (all kept, `k` above the length);
`"hello"` at `k = 2` (`[heo]`, the
doubled `l` drops); `"bookkeeper"` at `k
= 3` (`[bookkpr]`, the tripled `e`
drops); and a lone `z` at `k = 100`
(`[z]`): `[dbb] [xyz] [] [] [a] [aabbcc]
[] [bcbd] [poain] [bbc] [] [zyx] [b]
[bnn] [mpp] [bb] [abcdeabcde] [] [y]
[abcdefghijklmnopqrstuvwxyz] [] []
[aaaaaaaaaa] [heo] [bookkpr] [z]`; a big
case of 200 strings of length 20 over
`a..f` from the LCG (seed `3662`), each
preceded by a draw setting `k` uniform
in `1..6`, 140 of them nonempty and 18
kept whole (`big case: checksum
43186453`); and 1000 random cases from
the LCG (seed `3662`, fresh: length
uniform in `1..12`, `k` uniform in
`1..6`, letters uniform in `a..e`, with
199 empty, 526 kept whole and 275
partial results) (`1000 random cases:
checksum 341285396`). Every checksum
folds a result as `fold(check, result
length)` then `fold(check, char code)`
per character, where `fold(check, v) =
(check * 131 + v) % 1000000007`.
`filter_characters.py` mirrors the ★ arm
and its output is byte-identical.


## Differential


`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no counting mechanism
with any arm: it sorts a copy of the
characters, scans the runs of equal
characters to decide which distinct
characters occur fewer than `k` times,
and keeps the original characters that
are in that kept set -- no 26-slot table
as in the star arm, no frequency `Map`
as in the Solution arm, and no per-
position recount as in the brute arm. It
does share the frequency modelling with
the star and Solution arms; the brute
arm, which recounts the whole string at
every position exactly as the statement
reads, is what validates that modelling,
and it agrees with the oracle on every
case. Cases are 1000 random cases from
the LCG (seed `3662`, the same
generation as the harness), the 200
deterministic big-case strings, the
structured harness cases, degenerate
inputs (the empty string, `k` below the
domain, `k` above the length, and
uppercase, space and non-ASCII
characters), a length-100 string cycling
the alphabet at the constraint ceiling
(`a..v` four times, `w..z` three, so `k
= 4` keeps exactly the 12 `w..z`
positions; all arms), and length-100000
stress strings cycling the alphabet,
where `k = 4000` keeps everything and `k
= 3000` keeps nothing (star, Solution
and oracle arms; the brute arm's recount
is quadratic). The checksum folds each
oracle result as in the harness.


| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal recount check) |
| P4 | the arms agree with each other |
| P5 | the examples, `"dbb"` and `"xyz"` |
| P6 | at `k = 1` the answer is always empty |
| P7 | at `k` above the length the whole string is kept |
| P8 | the result is a subsequence of `s` (order preserved, nothing invented) |
| P9 | kept characters occur in the result exactly as often as in `s`, dropped characters are absent (every occurrence of a qualifying character is kept) |
| P10 | reversing `s` reverses the result |
| P11 | relabeling `a..e` by a rotation relabels the result the same way |
| P12 | appending a fresh letter `z` appends it to the result exactly when `k > 1` |
| P13 | doubling `s` and doubling `k` doubles the result |
| P14 | the result at `k` is a subsequence of the result at `k + 1` (raising `k` only keeps more) |
| P15 | filtering the result again at the same `k` changes nothing |
| P16 | the result is no longer than `s` and uses no more distinct characters |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate inputs against the oracle, the length-100 ceiling string on all arms, and length-100000 stress strings on the star, Solution and oracle arms |
| P21 | the 200 big-case strings, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | empty, whole-string and partial results all actually occur among the random cases (199, 526 and 275) |

All 17,723 checks pass: `1000 cases:
checksum 341285396, 17723 checks over 3
arms: 0 failures`. The checksum folds
each oracle result as in the harness.


## Benchmarks


The bench runs the ★ arm on 120 cases
generated in the loop. Each case is a
string of `n = 25000` lowercase letters
drawn from the LCG seeded `3662` (`state
= (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across cases. The first draw
of a case sets `k` to 950 or 1000 by its
parity; each letter is then `'a' + draw
% 26`, so each of the 26 letters occurs
about 962 times and roughly half of them
fall below either threshold: kept
results run from 4645 to all 25000
characters, about 15676 on average, and
every case counts all 25000 letters and
builds its result, so no case exits
early. The work is the two passes over
the string -- counting into the 26-slot
table, then filtering into the output --
on top of the same generation loop every
implementation runs. Generation is
inside the timed region for every
implementation. The sink folds each
result as `fold(check, result length)`
then `fold(check, char code)` per
character, where `fold(check, v) =
(check * 131 + v) % 1000000007`. Every
implementation prints `120 cases:
checksum 448040583`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
C mirror counts in a fixed 26-slot table
with the same overflow list for
characters outside `a..z` (empty on this
workload) over byte buffers, where the
other mirrors spell the table their own
way; the counting itself is the same.
The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`,
builds with `karac build --release`);
measured medians are below, and the Go
mirror is untested, no Go toolchain.


BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.6-1.5, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 62 ms |
| Rust (`rustc -O`) | 57 ms |
| Rust (`rustc -O`, overflow-checks) | 57 ms |
| C (`clang -O3`) | 48 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.22 s |
