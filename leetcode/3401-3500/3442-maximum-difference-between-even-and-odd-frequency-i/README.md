# 3442. Maximum Difference Between Even and Odd Frequency I

Given a string `s` consisting of lowercase English
letters, find the maximum difference
`freq(a1) - freq(a2)` between the frequency of a
character `a1` with an odd frequency and the frequency
of a character `a2` with an even frequency. Only
characters present in `s` count, and `s` is guaranteed
to contain at least one character with an odd frequency
and at least one with an even frequency.

```
s = "aaaaabbc" -> 3
s = "abcabcab" -> 1
```

In the first example `a` occurs 5 times, `b` twice and
`c` once, so the largest odd frequency is 5 and the
smallest even frequency is 2. In the second, `a` and
`b` occur 3 times each and `c` twice, giving `3 - 2`.

**Constraints:** `3 <= s.length <= 100`; `s` consists
only of lowercase English letters, with at least one
odd-frequency and at least one even-frequency character
present. Each arm is `fn max_difference(s: String) ->
i64` (the solution arm as `Solution.max_difference`;
the brute arm as `max_difference_brute`). The answer
can be negative -- `"aab"` answers `-1` -- and the arms
handle strings longer than the constraint maximum. If
either parity is absent (outside the guarantee: the
empty string, `"aaa"`, `"aabb"`, the whole alphabet
once each) all three arms answer `0` by convention.

The two choices are independent: the difference is
maximised by the largest odd frequency and the smallest
even frequency separately, so no pair ever needs to be
considered together -- except in the brute arm, which
does exactly that. The one trap is absent letters: a
frequency table holds `0` for them, and `0` is even, so
the even side must exclude zeros or every answer would
be the largest odd frequency. The three arms differ in
how they count and how they extract the extremes: a
fixed table probed with iterator `max`/`min`, a
`Map[char, i64]` folded over its values, or recounts of
the distinct characters paired up exhaustively.

## Approaches

| file | mechanism |
|---|---|
| `maximum_difference_between_even_and_odd_frequency_i.kara` ★ | count once into a fixed `Array[i64, 26]` indexed by letter, then `freq.iter().filter(\|f\| *f % 2 == 1).max()` and `freq.iter().filter(\|f\| *f > 0 and *f % 2 == 0).min()` pick the extremes (the `> 0` excludes absent letters), matched as a pair of `Option`s. O(n + 26) time, O(1) extra space |
| `maximum_difference_between_even_and_odd_frequency_i_solution.kara` | the Solution template's arm: counts in a `Map[char, i64]` keyed by the letter, built with `*counts.entry(c).or_insert(0) += 1` so only present letters get an entry, then one `counts.values().fold(...)` tracks the largest odd and smallest even count as a pair. O(n) average time |
| `maximum_difference_between_even_and_odd_frequency_i_brute.kara` | the statement literally: each distinct character (one that does not occur earlier in the string) is recounted from scratch with `chars.iter().filter(\|c\| c == chars[i]).count()`, then every pair of frequencies is tried and the largest odd-minus-even difference kept. O(d * n + d^2) for d distinct letters |
| `differential.kara` | the three arms against a literal alphabet-pair oracle (below), seven more properties, and the two examples on every arm and the oracle |

Idiomatic probing notes. The star arm as written --
`let mut freq: Array[i64, 26] = [0; 26];` indexed by
`b - 97`, `freq.iter().filter(|f| *f % 2 == 1).max()`
and the matching `.min()`, and matching the two
`Option`s as a tuple -- checks and runs as written, as
do the solution arm's entry API and
`counts.values().fold((0, 9223372036854775807), ...)`
carrying a tuple accumulator, and the brute arm's
`chars[0..i].iter().any(|c| c == chars[i])`
distinctness test and `filter(...).count()` recount.
One diagnostic did surface, in the harness rather than
an arm: joining the shown answers via
`shown.iter().map(|v| f"{v}").collect::<Vec[String]>()`
is rejected with ``error[E0001]: `::<..>` after a method
name is Rust's turbofish; Kāra has no call-site type
arguments, and this `collect`'s result is the receiver
of a further call -- the collection is named before the
call: `Vec[String].from_iter(it)` `` -- so the harness
binds `let parts: Vec[String] = ...collect();` first,
the annotated-binding spelling used elsewhere. No other
feature gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `"aab"` (`-1`), `"aaabbbcc"`, `"abbbcc"`,
`"aaaaabb"`, `"abcdd"` (`-1`), `"aabbccd"` (`-1`),
`"aaaaaaabbbbcc"`, `"zzy"` (`-1`), the whole alphabet
once each, `""`, `"aaa"` and `"aabb"` (the last four
outside the guarantee, answering `0`), joined by
` | `; a big case at the constraint-maximum length 100
-- 51 `'a'`s, 48 `'b'`s and one `'c'`, so `51 - 48`;
and 2000 random cases from the LCG, each built from
per-letter counts over the first `k` letters (`k` in
2..8): `'a'` gets an odd count 1..9, `'b'` an even
count 2..10, and every later letter a count in 0..9
(0 means absent), so an odd-frequency and an
even-frequency character are always present, as the
statement guarantees. The checksum folds each answer
in as `((check * 131 + got) % 1000000007 + 1000000007)
% 1000000007`, the outer correction keeping the fold
non-negative when `got` is.

```
3 | 1 | -1 | 1 | 1 | 3 | -1 | -1 | 5 | -1 | 0 | 0 | 0 | 0
big case: length 100, answer 3
2000 random cases: checksum 81461091
```

`maximum_difference_between_even_and_odd_frequency_i.py`
mirrors the ★ arm (frequency table, max-odd/min-even
probes) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle: it recounts every letter of the
alphabet from scratch and tries every ordered pair
`(a1, a2)` of letters, keeping the largest
`freq(a1) - freq(a2)` with `freq(a1)` odd and
`freq(a2)` even and positive. No arm enumerates letter
pairs: the star probes a fixed table with iterator
`max`/`min`, the solution folds a map's values, and
the brute pairs up recounts of the distinct letters
present. 1500 random cases from the LCG (the same
per-letter-count generation as the harness), plus the
two examples on all three arms and the oracle before
the loop.

| | property |
|---|---|
| P1 | the three arms equal the literal alphabet-pair oracle |
| P2 | the answer is the largest odd frequency minus the smallest even frequency (both recounted), and is odd, also when negative |
| P3 | reversing the string changes no frequency, so the answer is unchanged |
| P4 | tripling the string triples every frequency and the answer; doubling makes every frequency even, so the convention answers `0` |
| P5 | appending a fresh `'z'` (odd frequency 1) leaves the answer unchanged; appending `"zz"` makes 2 the smallest even frequency |
| P6 | construction: `2k+1` copies of `'a'` and two `'b'`s answer `2k - 1` |
| P7 | outside the guarantee -- empty, odd-only, even-only -- every arm answers `0` |
| P8 | the arms agree |

All 24,008 checks pass: `1500 cases: checksum
954113519, 24008 checks over 3 arms: 0 failures`. The
checksum folds each oracle answer in as in the harness.

## Benchmarks

The bench runs the ★ arm on 200,000 cases from the
LCG, each built from per-letter counts over the first
`k` letters (`k` in 2..8, `'a'` odd 1..9, `'b'` even
2..10, later letters 0..9) -- the harness generation
scaled up, so both parities are always present --
folding each answer into the checksum with the
negative-safe fold above. Every implementation prints
`200000 random cases: checksum 414604419`; that sink
was verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed region
for every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.4 at the start, with sibling katas benching on
the same VM, so the medians are soft), one warmup run
then medians of 5 runs (Python median of 3): Kara
294 ms, Rust 316 ms, C 105 ms, Python 5.49 s. The Go
mirror is written but untested -- no Go toolchain on
this machine.
