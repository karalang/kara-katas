# 3455. Shortest Matching Substring

Given a string `s` and a pattern string `p` containing
exactly two `'*'` characters, where each `'*'` matches any
sequence of zero or more characters, return the length of the
shortest substring of `s` that matches `p`, or -1 if there is
no such substring. The empty substring is considered valid,
so `p = "**"` answers 0.

```
s = "abaacbaecebce", p = "ba*c*ce"    ->  8
s = "baccbaadbc",    p = "cc*baa*adb" ->  -1
s = "a",             p = "**"         ->  0
s = "madlogic",      p = "*adlogi*"   ->  6
```

**Constraints:** `1 <= s.length <= 10^5`;
`2 <= p.length <= 10^5`; `s` contains only lowercase English
letters; `p` contains only lowercase English letters and
exactly two `'*'`. The two stars split `p` into three literal
parts `A`, `B`, `C` (any of them possibly empty), and a
substring matches exactly when it is `A`, then anything, then
`B`, then anything, then `C` -- so the answer is the shortest
span covering an occurrence of each part in order, with each
part starting at or after the previous part's end. Lengths
are `i64` for uniformity with the rest of the corpus: each
arm is `fn shortest_matching_substring(s: ref String, p: ref
String) -> i64` (the solution arm as
`Solution.shortest_matching_substring`; the brute arm as
`shortest_matching_substring_brute`).

## Approaches

| file | mechanism |
|---|---|
| `shortest_matching_substring.kara` ★ | split `p` into its three parts, find every occurrence of each part in `s` with KMP, then combine nearest: for a fixed `A` occurrence the earliest `B` starting at or after `A`'s end and the earliest `C` after that `B`'s end give the shortest completion, found with two `partition_point` lower bounds into the sorted occurrence lists |
| `shortest_matching_substring_solution.kara` | the Solution template's arm: a polynomial rolling hash of `s` (base 9113823, mod 1000000007) prices every window in O(1), so each part's occurrence list is the positions whose window hash matches, verified literally on a hit; the three lists are then combined by a two-pointer sweep, the `B` and `C` pointers only moving forward as `A` advances |
| `shortest_matching_substring_brute.kara` | every substring of `s` (empty ones included) against the whole pattern, matched literally by the classic wildcard DP: for each start a `dp[j]` row says whether `p[0..j]` matches the substring built so far, a star either matching empty or consuming the new letter and staying; the pattern is never split |
| `differential.kara` | the three arms against a latest-start oracle, eight more properties |

An empty part occurs at every position `0..n` in both
occurrence-list arms, which folds `"**"` (answer 0),
leading/trailing stars and empty middles into the same
combine step with no special cases; a part longer than `s`
simply has no occurrences.

Idiomatic probing notes. `p.split("*")` collected into
`Vec[Str]` is the natural split here and preserves empty
parts (`"**"` gives three empty pieces), and a `Str` piece
answers `.bytes()` directly, so the arms never copy the parts
into `String`s. Collecting the same split into `Vec[String]`
is rejected -- `Vec[String]` implements `FromIterator[String]`,
not `FromIterator[Str]` -- and needs
`.map(|q| q.to_string())` first; the compiler's error says
exactly that, so it reads as a designed boundary rather than
a gap. `partition_point(|x| x < a + la)` on a `Vec[i64]` is
the lower bound the star arm wants; `binary_search` returns
only an `Option` (no insertion point) and there is no
`binary_search_by`, so `partition_point` is the idiom to
reach for. `s.bytes()` gives the zero-copy `Slice[u8]` view
all three arms index, `b'*'` is the star literal, `Vec.filled`
builds the KMP table, the hash prefix/powers and the brute
DP rows, and `(0..n + 1).map(|i| i).collect()` is the
empty-part occurrence list. Building the harness strings is
`String.new()` plus `push(letters[i])` / `push('*')` /
`push_str(...)`, string concatenation with `+` works on both
`String` and literal operands (`"z" + s + "z"`, `s + "**"`),
and the differential's property helpers
(`s.chars().rev().collect()` and a `chars().map(...)` letter
swap, both collected into `String`) work as written. One
repro for the record, from probing rather than the kata
itself: the Rust turbofish spelling
`collect::<Vec[String]>()` is a parse error whose message
names the Kāra spelling (`Vec[String].from_iter(it)`) -- a
good error, not a missing feature. No feature gap found;
nothing here needs a ledger row. Ledger row
B-2026-12-05-3 cites this kata.

All three arms print the same 3 lines: the examples above
plus `"aaaa"`/`"a*a*"`, `"abc"`/`"*b*"`, `"ba"`/`"a**b"`,
`"aaaaaa"`/`"aa*aa*aa"` and `"xyz"`/`"**z"`
(`8 -1 0 6 2 1 -1 6 1`); a big case, `"abcdefghij"` repeated
300 times (3000 letters) against `"ab*cd*ef"`, whose parts
already sit consecutively at the start
(`big case: shortest 6`); and 2000 random cases from the LCG
(`s` of 1..40 letters over `a..c`, pattern parts of 0..3
letters over `a..c` -- the small alphabet keeps matches and
misses both common) (`2000 random cases: checksum
57545920`). The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`shortest_matching_substring.py` mirrors the ★ arm, KMP and
`bisect_left` combine and all, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
latest-start oracle: naive occurrence lists (literal
comparison at every position -- no KMP, no hash) combined
backwards, where sweeping `B`'s occurrences pairs each with
the latest `A` ending by its start, and sweeping `C`'s pairs
each with the latest such start ending by its start. Where
the arms fix `A` and reach forward for the earliest finish,
the oracle fixes the finish and reaches back for the latest
start. 1500 random cases from the same LCG generation as the
harness.

| | property |
|---|---|
| P1 | the three arms equal the latest-start oracle |
| P2 | a match spans at least the three parts and at most `s`; length 0 exactly when all parts are empty |
| P3 | reversing both strings preserves the answer |
| P4 | padding `s` with a letter the pattern never uses preserves the answer |
| P5 | swapping `a` and `b` in both strings preserves the answer |
| P6 | `"**"` answers 0; anchoring all of `s` as one part (`s + "**"`, `"**" + s`) answers `s.length` |
| P7 | a part with a letter outside `s`'s alphabet never occurs: `"z**"` and `"**z"` answer -1 |
| P8 | the parts concatenated match themselves with both stars empty, hitting the P2 lower bound |
| P9 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum 557599375,
24000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 500 random cases from the LCG
(`s` of 8000..12000 letters over `a..d`, pattern parts of
2..5 letters over `a..d`), folding each case's answer into
the checksum. Every implementation prints `500 random cases:
checksum 773133848`; that sink was verified identical across
the Kara, Rust, C and Python mirrors. Generation is inside
the timed region for every implementation: at ~5 million LCG
steps per run it is a large share of the compiled times,
alongside three KMP scans of each `s`.

BENCHTAB

Measured by hand under the build lock (load average about
3.5 at the start, sibling katas benching on the same VM, so
the medians are soft), one warmup run then medians of 5 runs:
Kara 113 ms, Rust 156 ms, C 126 ms, and Python 3.9 s (median
of 3). The Go mirror is written but untested -- no Go
toolchain on this machine.
