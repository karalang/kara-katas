# 3557. Find Maximum Number of Non-Intersecting Substrings

You are given a string `word` of
lowercase English letters. Return the
maximum number of non-intersecting
substrings of `word` that each have
length at least 4 and start and end
with the same letter.
Non-intersecting substrings share no
character; they may be adjacent.

```
word = "abcdeafdef" -> 2
word = "bcdaaaab" -> 1
```

In the first example `"abcdea"` and
`"fdef"` are two such substrings, and
no third fits. In the second, two
substrings of length at least 4 in a
length-8 string would have to be
exactly `"bcda"` and `"aaab"`, neither
of which starts and ends with the
same letter, so the answer is 1 (for
example the whole string, or
`"aaaa"`).

**Constraints:** `1 <= word.length <=
2 * 10^5`, `word` consists of
lowercase English letters. Each arm
is `fn max_substrings(word: ref
String) -> i64` (the solution arm as
`Solution.max_substrings`; the brute
arm as `max_substrings_brute`). Each
taken substring uses at least 4
characters, so the answer is at most
`word.length / 4 <= 50000` and fits
comfortably in an `i64`.

## Approaches

This is interval scheduling: the
valid substrings are intervals, and
the most non-intersecting ones are
found by repeatedly taking the valid
substring that finishes earliest. The
arms differ in how they find that
optimum -- a first-occurrence scan
that takes a substring the moment one
can close, a prefix DP that looks
back through prev-occurrences, and a
literal recursion over every choice --
so the differential can check them
against an oracle that lists every
valid interval, sorts by end, and
greedily picks. The traps are all in
the distance arithmetic: length at
least 4 means the closing letter is
at distance at least 3 from the
opening one (a repeat 1 or 2 places
later is too short, but that earliest
occurrence must be kept, since a later
repeat can still close against it),
and after a substring is taken the
next one must start strictly after
its end, so the closing character
itself is not a possible start and
every remembered first occurrence is
reset.

| file | mechanism |
|---|---|
| `max_substrings.kara` ★ | greedy by earliest finish: scan left to right keeping each letter's first occurrence since the last cut in a `Vec[i64]` of 26 entries; when the current letter was first seen at or before `i - 3`, that closes the earliest-finishing valid substring, so take it, `fill(-1)` to reset every first occurrence, and continue without recording the closing character as a start |
| `max_substrings_solution.kara` | the Solution template's arm: prefix DP where `dp[k]` is the answer for the first `k` characters; for a substring ending at `j` the best start is the latest occurrence of `word[j]` at or before `j - 3` (since `dp` never decreases), reached by stepping back through a prev-occurrence array built from a last-seen table, stepping over at most the positions `j - 1` and `j - 2` |
| `max_substrings_brute.kara` | the statement literally: recursion from each position either skips that character or takes any substring starting there of length at least 4 whose last letter matches its first, continuing after its end, and keeps the best over all choices; no memoisation, so it is exponential in the worst case and the harness caps its cases at length 24 (random cases at length 18) |
| `differential.kara` | the three arms against an independent oracle (every valid interval listed as `(end, start)`, sorted, and greedily picked when it starts after the last picked end), thirteen more properties, and an exhaustive sweep of every string of length at most 7 over {a, b, c} |

Idiomatic probing notes. Probed and
working as written: `Vec.filled(26,
-1)` for the first-occurrence and
last-seen tables and `Vec.filled(n +
1, 0)` for the DP table;
`first.fill(-1)` to reset the star
arm after a cut; indexing a
`Vec[i64]` by `bytes[i] - b'a'`;
`word.bytes()` with indexing and
`len()`; recursion taking a
`ref Slice[u8]`; `max(a, b)`;
`"abca".repeat(k)` for the harness
patterns; `String.from_utf8` over a
`Vec[u8]` of letter bytes; string
slicing `s[0..len].to_string()`;
sorting a `Vec[(i64, i64)]` of
`(end, start)` intervals, which sorts
lexicographically -- exactly the
oracle's by-end-then-start order; and
`ch.is_ascii_lowercase()`. Three gaps
were found exactly as probed:
`word.bytes()` has type `Slice[u8]`,
not `Vec[u8]`, so passing it where a
`ref Vec[u8]` is expected fails with
`error[E0200]: expected 'ref Vec[u8]',
found 'Slice[u8]': '.to_vec()' copies
the elements into a 'Vec'` (the brute
arm takes a `ref Slice[u8]` instead);
there is no char subtraction, so
`ch - 'a'` fails with `error[E0208]:
type 'char' does not implement trait
Sub` (use the byte difference
`bytes[i] - b'a'` or `ch as i64 - 97`
instead); and a `sort_by` comparator
returning an `i64` difference is
rejected with `error[E0200]: expected
'Ordering', found 'i64'` (the oracle
needs no comparator, since tuple sort
is already lexicographic).

All three arms print the same 3 lines:
the two examples above plus a lone
`a` and `aaa` (same letter at both
ends but length 3 is too short, 0),
`aaaa` (exactly length 4, 1), `aaab`
(0), `abca` (1), `abcb` (the b's are
only 3 apart, 0), `abcd` (no repeat,
0), `aaaaa` (one substring and a
leftover, 1), `aaaaaaaa` (2),
`abcaabca` (2), `abcdabcd` (1),
`abccba` (1), `abcabcab` (2) and
`aabbaabb` (1), in order: `2 1 0 0 1
0 1 0 0 1 2 2 1 1 2 1`; a big case
kept moderate so the brute arm's
recursion stays feasible -- every
letter repeated 4, 8 and 12 times,
cyclic strings over alphabets of size
2, 3, 4, 6, 13 and 26 at lengths 8,
12, 16, 20 and 24 both plain
(`i mod alpha`) and strided
(`7i mod alpha`), the patterns `abca`,
`aaab`, `abcd`, `abcc`, `aaaa`,
`abcab` and `aabb` repeated 1 to 6
times, and every prefix of
`abcdeafdefbcdaaaab` and of its
reverse (`big case: checksum
391646903`); and 1000 random cases
from the LCG (seed `3557`: six in ten
over the alphabet {a, b, c}, three in
ten over {a..f} and one in ten over
all 26 letters, each of length 1..18,
so valid substrings are frequent in
most cases while the brute arm stays
feasible) (`1000 random cases:
checksum 852068979`). Every checksum
folds as `check = (check * 131 + got %
1000000007 + 1) % 1000000007`.
`max_substrings.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: every valid interval is listed
as `(end, start)`, the intervals are
sorted (tuple sort is lexicographic,
so by end then start), and each
interval that starts after the last
picked end is picked -- the textbook
interval-scheduling optimum over the
explicit interval set. No
first-occurrence scan with reset (the
star arm), no prefix DP or
prev-occurrences (the Solution arm),
and no literal recursion (the brute
arm). 1000 random cases from the LCG
(seed `3557`, the same generation as
the harness), plus an exhaustive sweep
of every string of length at most 7
over {a, b, c} and the structured
harness cases, each checked against
the oracle on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the interval-scheduling oracle |
| P2 | the answer is non-negative and at most `n / 4` |
| P3 | the answer is 0 exactly when there is no valid interval |
| P4 | the oracle's picked intervals number the answer and are pairwise non-intersecting |
| P5 | every picked interval has length at least 4 and the same letter at both ends |
| P6 | the two examples, on every arm |
| P7 | appending any letter never decreases the answer |
| P8 | prepending any letter never decreases the answer |
| P9 | reversing the string changes nothing |
| P10 | relabelling every letter by an alphabet rotation changes nothing |
| P11 | doubling the string at least doubles the answer |
| P12 | the answer is at least the sum of the answers for the two halves |
| P13 | each generated case is in the constraint domain: length 1..18 here, lowercase only |
| P14 | the arms agree with each other |
| P15 | every string of length at most 7 over {a, b, c}, plus the structured cases, all arms against the oracle |

All 31,885 checks pass: `1000 cases:
checksum 852068979, 31885 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 3000
lowercase strings of length 2000
generated in the loop from the LCG
(seed `3557`), each letter uniform in
a..z. Generation is inside the timed
region for every implementation:
6000000 letters per run. Every
implementation prints `3000 cases:
checksum 549462599`; that sink was
verified on the Kara mirror (built
with `karac build --release` in a
temporary copy), the Rust mirror
(`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror.
The Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.7-2.7, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 52 ms, Rust 51 ms (52 ms overflow-checks), C 60 ms, Python 3159 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
