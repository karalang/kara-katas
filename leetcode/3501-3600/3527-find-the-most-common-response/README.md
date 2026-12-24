# 3527. Find the Most Common Response

You are given a 2D string array
`responses` where each `responses[i]`
is an array of strings representing
survey responses from the `i`th day.

Return the **most common** response
across all days after removing
**duplicate** responses within each
`responses[i]`. If there is a tie,
return the *lexicographically
smallest* response.

```
responses = [["good","ok","good","ok"],
  ["ok","bad","good","ok","ok"],
  ["good"],["bad"]]        -> "good"
responses = [["good","ok","good"],
  ["ok","bad"],["bad","notsure"],
  ["great","good"]]        -> "bad"
```

In the first example, after removing
duplicates within each day, `"good"`
appears on 3 days, `"ok"` and `"bad"`
on 2 each. In the second, `"bad"`,
`"good"` and `"ok"` each appear on 2
days, and `"bad"` is the
lexicographically smallest of those.

**Constraints:** `1 <= responses.length
<= 1000`; `1 <= responses[i].length <=
1000`; `1 <= responses[i][j].length <=
10`; `responses[i][j]` consists of only
lowercase English letters. Each arm is
`fn find_common_response(responses: ref
Vec[Vec[String]]) -> String` (the
solution arm as
`Solution.find_common_response`; the
brute arm as
`find_common_response_brute`), keeping
LeetCode's own method name
(`findCommonResponse`) for the
question. The arms also handle the
out-of-constraint empty survey, and a
survey of empty days (answer `""`).

## Approaches

The count that matters is days, not
occurrences: a word repeated five
times on one day still contributes one
to its total. So every arm first
collapses each day to its distinct
words, in effect, and then compares
day-counts, breaking ties toward the
lexicographically smallest word. The
three arms collapse and count three
different ways; only the star arm uses
hash tables for both steps.

| file | mechanism |
|---|---|
| `find_common_response.kara` ★ | a `Set[String]` per day deduplicates it, each distinct word bumps its day-count in a `Map[String, i64]` via `entry`/`or_insert`, and a final scan over the map keeps the largest count, ties to the lexicographically smallest word (both comparisons applied, so map iteration order cannot affect the answer); O(total responses) expected time |
| `find_common_response_solution.kara` | the Solution template's arm: no hash table -- every response becomes a `(word, day)` pair, the pairs are sorted by word then day with `sort_by`, and one scan counts the distinct day indices in each word's run; runs arrive in lexicographic order, so only a strictly larger count replaces the best; O(total responses log total responses) time |
| `find_common_response_brute.kara` | the statement literally: collect every distinct response by a linear `contains` scan, then for each candidate recount from scratch the days containing it by scanning every day; no hash table, no sorting, no incremental counting; O(distinct words * total responses) time |
| `differential.kara` | the three arms against an independent oracle (an association list: distinct words and day-counts in parallel vectors searched linearly -- no hash table, no sorting, no per-candidate recount), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written:
`seen.contains(word)` borrowing the
`ref String` from iterating a day (no
clone needed to test membership, a
clone only to insert),
`*counts.entry(word.clone()).or_insert(0)
+= 1`, the map scan
`for (word, count) in counts.iter()`
with `*word < best` for the tie-break,
`sort_by` with `a.0.cmp(b.0)` returning
`Ordering` and an `Ordering.Equal`
fall-through to the day comparison,
nested `Vec[Vec[Vec[String]]]` literals
with bare string literals coercing to
`String`, `f"q{*word}"` prefixing in
the differential, and folding an answer
into a checksum over `answer.chars()`.
One diagnostic was hit and fixed in the
differential's first draft:
`warning[redundant_clone]` on
`t.eqs(a0.clone(), want.clone())` and
friends -- a bare parameter borrows, so
the clones copied for nothing; passing
`a0` and `want` directly cleared every
warning. No feature gap was hit and no
silent workaround is hidden anywhere.

All three arms print the same 3 lines:
the two examples above plus `[["a"]]`,
`[["b", "a"]]`, `[["z", "z", "z"],
["a"], ["a"]]` (the same-day repeats
lose to two separate days),
`[["good", "good"], ["bad", "bad"],
["good"]]`, `[["ok"], ["ok"], ["bad"],
["bad"], ["great"]]` (a tie broken
lexicographically), `[["aaaaaaaaaa",
"b"], ["b"]]`, `[["abc", "abd"],
["abd", "abc"], ["abe"]]`,
`[["only", "only", "only"]]`, `[[], []]`
(out of constraint, shown as `(empty)`)
and `[["c", "b", "a"], ["a", "b"],
["b"]]`, in order: `good bad a a a good
bad b abc only (empty) b`; a big case,
100 days of 50 entries drawn from a
six-word pool (`bad`, `good`, `great`,
`notsure`, `ok`, `fine`) by the LCG
(seed `1234567`) (`big case: checksum
221990638`, the answer folded from `0`);
and 1000 random cases from the LCG
(seed `3527`: 1..=6 days drawn first,
then per day 1..=8 entries, each a pool
word, the small pool forcing constant
same-day repeats and ties) (`1000
random cases: checksum 853378687`). The
checksum folds in each answer as
`check = (check * 131 + code) %
1000000007` over its characters, then
once more with its length.
`find_common_response.py` mirrors the ★
arm (a set per day, a dict across days)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
an association list -- distinct words
and their day-counts in two parallel
vectors searched linearly, each day's
distinct words found by a linear
`contains` scan and bumped by a linear
search for the word's slot. No hash
table (the star arm), no sorting (the
solution arm), no per-candidate recount
against the raw input (the brute arm).
1000 random cases from the LCG (seed
`3527`, the same generation as the
harness: 1..=6 days, 1..=8 entries per
day, six-word pool).

| | property |
|---|---|
| P1 | the three arms equal the association-list oracle |
| P2 | the answer is one of the responses that occurred |
| P3 | no word appears on more days than the answer |
| P4 | no word tied with the answer is lexicographically smaller |
| P5 | duplicating every entry within its day changes nothing |
| P6 | reversing the day order, or the entries within each day, changes nothing |
| P7 | appending a day containing only the answer keeps it the answer |
| P8 | appending a day with a new, lexicographically larger word changes nothing |
| P9 | removing duplicate entries within each day first changes nothing |
| P10 | one day holding only the answer answers it; the first day alone answers its lexicographically smallest distinct word |
| P11 | doubling the whole survey changes nothing |
| P12 | prefixing every word with `q` prefixes the answer |
| P13 | the empty survey and one empty day answer `""` on every arm |
| P14 | the arms agree |

All 24,000 checks pass: `1000 cases:
checksum 853378687, 24000 checks over 3
arms: 0 failures`. The checksum folds
in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 20 surveys
of 1000 days x 100 responses (the
constraint maximum day count), words
drawn from a 32-word pool by the LCG
(seed `3527`), folding each survey's
answer characters, then its length,
into the checksum. That is 2 million
responses per run, each hashed into a
per-day set and, when distinct that
day, into the day-count map; with 100
draws from 32 words a word is present
on about 96% of days, so day-counts
land near 960 and the winner varies by
survey rather than tying trivially.
Every implementation prints `20
surveys: checksum 486800414`; that sink
was verified on the Python mirror, and
`bench.sh` checks the compiled Kara
sink against the Rust, C and Go mirrors
before timing. Generation is inside
the timed region for every
implementation; it draws the same 2
million words the arm then hashes, so
generation and counting are the same
order of work. The Kāra and Rust
mirrors clone pool strings into the
survey, while the Go, Python and C
mirrors reference the pool strings
directly (C's tables are a small
hand-written open-addressing hash table,
since C has none in its standard
library).
BENCHTAB

Measured by hand under the build lock (load about 1.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 323 ms, Rust 294 ms (283 ms overflow-checks), C 82 ms, Python 844 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
