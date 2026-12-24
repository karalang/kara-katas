# 2559. Count Vowel Strings in Ranges

You are given a 0-indexed array of strings `words` and
a 2D array of integers `queries`. Each query
`queries[i] = [l_i, r_i]` asks for the number of strings
in `words[l_i..r_i]` (inclusive) that start and end
with a vowel (`a`, `e`, `i`, `o`, `u`). Return an array
`ans` of length `queries.length` with the answer to
each query.
Constraints: `1 <= words.length, queries.length <=
10^5`, `1 <= words[i].length <= 10`, `words[i]` consists
only of lowercase English letters, `0 <= l_i <= r_i <
words.length`.

```
words = ["aba","bcb","ece","aa","e"], queries = [[0,2],[1,4],[1,1]]  ->  [2,3,0]
words = ["a","e","i"], queries = [[0,2],[0,1],[2,2]]                ->  [3,2,1]
```

In the first, `aba`, `ece`, `aa` and `e` start and end
with a vowel and `bcb` does not, so `[0,2]` counts
`aba` and `ece`, `[1,4]` counts `ece`, `aa` and `e`,
and `[1,1]` counts only `bcb`, for 0. A one-letter
vowel counts, its first and last character being the
same. Because every query is a range count over a
fixed per-word yes/no, prefix sums answer each query
in O(1): with `prefix[i + 1]` the number of counting
words among the first `i + 1`, query `[l, r]` is
`prefix[r + 1] - prefix[l]`. Empty words and empty
`words`/`queries`, outside the stated constraints,
answer as not-counting / empty in all arms so the
harnesses can exercise them. The harness folds each
answer into its checksums via `(check * 131 + got) %
1000000007`.

Each arm is `fn vowel_strings(words: Vec[String],
queries: Vec[Vec[i64]]) -> Vec[i64]` (the solution arm
as `Solution.vowel_strings`; the brute arm as
`vowel_strings_brute`).

## Approaches

| file | mechanism |
|---|---|
| `vowel_strings.kara` ★ | explicit loop building the prefix array, each word tested by `chars().next()`/`chars().last()` with `is_some_and(is_vowel)` (a `match` on the five vowels); each query answered `prefix[r + 1] - prefix[l]`. O(n + q) |
| `vowel_strings_solution.kara` | the Solution template's arm: the same prefix sums built the iterator way -- `words.iter().scan(0, ...)` threading the running count, words tested as bytes (`b'a'` etc.), queries `map`ped to the prefix difference and `collect`ed. O(n + q) |
| `vowel_strings_brute.kara` | no prefix sums: each query recounts its whole range, collecting each word's characters and comparing first/last against the five vowels one by one. O(q * n) worst case |
| `differential.kara` | the three arms against the statement read literally (below), seven more properties |

Probing notes: the idiomatic forms work as written --
a `Vec[String]` literal `["aba", "bcb", ...]`,
`is_some_and(is_vowel)` on `chars().next()`/`last()`,
byte literals `b'a'` in a `match`, `Vec[i64]` equality
(`a != b`) in the differential, `words.iter().rev()
.cloned().collect()`, `w.chars().rev().collect()` for
respelling, `f"e{w}e"` wrapping, and
`starts_with(v)`/`ends_with(v)` in the oracle. Two
spellings differ from Rust and both are caught by
diagnostics naming the fix: Kāra's `scan` closure takes
the state by value and returns `Some((next_state,
item))`, where the Rust form writing through `*acc` is
rejected with the tuple form spelled out; and
`"aeiou".contains(c)` with a `char` is rejected in
favour of `c.to_string()`. A per-query
`words[l..=r].iter().filter(...).count()` also
type-checks and answers correctly, but rescans each
range like the brute arm, so the solution arm keeps
the `scan` prefix. No feature gap found; nothing here
needs a ledger row.

The three arms print the same 3 lines: the two examples
above plus `["bcb","aaa","e"]` at four queries, a single
consonant, all five one-letter vowels, the four
end-combinations `ab`/`ba`/`aa`/`bb`, length-10 words,
empty queries and empty everything (`2,3,0 | 3,2,1 |
2,0,1,1 | 0 | 5,3 | 1,0,1 | 2,0 |  | `, the last two
cases empty); every list of 1..3 words over the six
kinds `a`/`b`/`aa`/`ab`/`ba`/`bb` asked every query
`l <= r` (`big sweep: 258 lists, 1410 answers, 770 in
all, checksum 975271631`); and 2000 random cases from
the LCG (1..9 words of 1..4 letters, every other letter
drawn as a vowel, 1..6 queries) (`2000 random cases:
7447 in all, checksum 873126693`). `vowel_strings.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle: each query recounts its range word by
word, testing `starts_with`/`ends_with` against the
five one-letter vowel strings, sharing neither the
prefix sums nor the first/last character reads with the
arms. 1500 random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | one answer per query, each between 0 and its range width |
| P3 | reversing the words and mirroring every query changes nothing |
| P4 | spelling every word backwards changes nothing |
| P5 | wrapping every word in `e` at each end makes every answer its range width |
| P6 | splitting each query at its middle: the halves add up to the whole |
| P7 | appending a vowel-ended word leaves the original answers alone, 1 for itself |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum
585655212, 16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 random cases from the
LCG (1..32768 words of 1..10 letters each, 368362 words
and as many queries in all, every other letter drawn as
a vowel). Every implementation prints `20 random
cases: checksum 445228134`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, so the numbers are as much about
building the words from the LCG as about the prefix
sums themselves. BENCHTAB

Measured by hand under the build lock (load average
about 1.0; mins in parentheses), whole-process medians
of 5 runs after warmup, Python 3 runs, rounds
interleaved across implementations: Kara 72.4 ms
(70.8), Rust 75.1 ms (71.1), C 39.8 ms (39.4), Python
2967.9 ms -- Kara and Rust are level at the median,
both allocating a string per word, while C writes into
a fixed buffer and runs about 1.8x faster. The Go
mirror is written but untested -- no Go toolchain on
this machine.
