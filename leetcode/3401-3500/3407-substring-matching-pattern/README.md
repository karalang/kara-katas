# 3407. Substring Matching Pattern

Given a string `s` and a pattern string `p` containing
exactly one `'*'` character, where the `'*'` can be
replaced with any sequence of zero or more characters,
return `true` if `p` can be made a substring of `s`, and
`false` otherwise.

```
s = "leetcode", p = "ee*e"  ->  true
s = "car",      p = "c*v"   ->  false
s = "luck",     p = "u*"    ->  true
```

**Constraints:** `1 <= s.length <= 50`;
`1 <= p.length <= 50`; `s` contains only lowercase
English letters; `p` contains only lowercase English
letters and exactly one `'*'`. The star splits `p` into
a prefix and a suffix (either possibly empty), and a
substring matches exactly when the prefix occurs in `s`
and the suffix occurs at or after that occurrence's end
-- the star eats whatever lies between, possibly
nothing, so the two parts may touch but never overlap.
Each arm is
`fn has_match(s: ref String, p: ref String) -> bool`
(the solution arm as `Solution.has_match`; the brute arm
as `has_match_brute`).

## Approaches

| file | mechanism |
|---|---|
| `substring_matching_pattern.kara` ★ | split `p` at the star with `split_once`, then two KMP scans: the first ends where the earliest prefix occurrence ends (the occurrence to take, since it leaves the longest remainder for the suffix), the second searches that remainder for the suffix; an empty part matches at the current gap, O(\|s\| + \|p\|) time and O(\|p\|) space |
| `substring_matching_pattern_solution.kara` | the Solution template's arm: the library searches -- `split_once` for the parts, `find` for the earliest prefix occurrence, and `contains` on the slice from that occurrence's end for the suffix; empty parts need no special case |
| `substring_matching_pattern_brute.kara` | every substring of `s` (the empty ones included) against the whole pattern, matched literally by the classic wildcard DP: for each start a `dp[j]` row says whether `p[0..j]` matches the substring built so far, a star either matching empty or consuming the new letter and staying; the pattern is never split, O(\|s\|^2 * \|p\|) time |
| `differential.kara` | the three arms against a naive occurrence-pair oracle (every prefix occurrence paired with every suffix occurrence at or after its end, compared byte by byte), nine more properties |

Idiomatic probing notes. `p.split_once("*")` is the
natural split here, returning `Option[(Str, Str)]` with
empty parts preserved, and a `Str` part answers
`.bytes()`, `.len()` and `.to_string()` directly.
`s.find(part)` returns an `Option` index (`Some(0)` for
an empty part) and a slice answers `.contains(part)`
(true for an empty part, even at the very end), which
together are the solution arm. The one gap: there is no
offset search -- neither `find_from` nor `index_of`
exists (probed: `error[E0236]: no method 'find_from' on
type 'String'`, likewise `index_of`) -- so searching
from a position means slicing first,
`s[end..].contains(suffix)`, which is also the Rust
idiom and reads fine. Two designed boundaries with
good errors, from the differential: `String + Str` is
rejected (`error[E0208]`, the message names the
`.to_string()` copy to take; `String` plus a literal
works), and passing `s` by reference alongside
`"*" + s` in one call is a slice-borrow conflict, so
the anchored patterns are built into locals first.
`s.bytes()` gives the zero-copy `Slice[u8]` view the
KMP and DP arms index, `b'*'` is the star literal,
`Vec.filled` builds the failure tables and DP rows,
`bool as i64` folds an answer into the checksum, and
the differential's `chars().rev().collect()` /
`chars().map(...)` helpers work as written.
`karac fmt --check` would collapse the harness's
shown-case list onto one line and expand the brute
arm's one-line `if`s, exactly as it would for the
neighbouring katas; both stay in the pattern's shape.

All three arms print the same 3 lines: the examples
above plus `"a"`/`"*"`, `"a"`/`"*a"`, `"a"`/`"a*"`,
`"ba"`/`"a*b"`, `"aa"`/`"a*a"`, `"ab"`/`"ab*ab"` (the
parts would have to overlap), `"abc"`/`"*d"`,
`"abc"`/`"d*"`, `"aaaa"`/`"aa*aa"`, `"aaa"`/`"aa*aa"`
(one letter short) and `"leetcode"`/`"l*e"`,
`"car"`/`"*r"` (`1 0 1 1 1 1 0 1 0 0 0 1 0 1 1`, with
`true` folded in as 1); a big case, 600 copies of `'a'`
against `"a*b"`, where the prefix sits at the very
start and the suffix never occurs, so every arm scans
the whole string (`big case: 0`); and 2000 random cases
from the LCG (`s` of 1..12 letters over `a..c`, pattern
parts of 0..3 letters over `a..c` -- the small alphabet
keeps matches and misses both common, and empty parts
occur often) (`2000 random cases: checksum 537667930`).
The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`substring_matching_pattern.py` mirrors the ★ arm, KMP
scans and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
naive occurrence-pair oracle: every position where the
prefix occurs literally (byte-by-byte comparison, the
empty part occurring at every gap) paired with every
position at or after that occurrence's end where the
suffix occurs literally. No arm enumerates occurrence
pairs: the star and solution arms commit to the
earliest prefix, and the brute never splits the
pattern. 1500 random cases from the same LCG generation
as the harness.

| | property |
|---|---|
| P1 | the three arms equal the occurrence-pair oracle |
| P2 | `"*"`, `"*" + s` and `s + "*"` always match |
| P3 | reversing both strings preserves the answer |
| P4 | padding `s` with a letter the pattern never uses preserves the answer |
| P5 | swapping `a` and `b` in both strings preserves the answer |
| P6 | a match survives growing `s` on either side |
| P7 | a part with a letter outside `s`'s alphabet never occurs: `"z*"` and `"*z"` are false |
| P8 | the parts concatenated match themselves with the star empty, and with a letter for it to eat |
| P9 | a match needs room for both parts: their total length never exceeds `s` when true |
| P10 | the arms agree |

All 27,000 checks pass: `1500 cases: checksum
368823653, 27000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 300 random cases from the
LCG (`s` of 8000..12000 letters over `a..d`, pattern
parts of 6..9 letters over `a..d` -- long enough that
the prefix often never occurs and the first KMP scan
runs the whole string), folding each case's answer into
the checksum as 1 or 0. Every implementation prints
`300 random cases: checksum 500151806`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for
every implementation: at ~3 million LCG steps per run
it is a large share of the compiled times, alongside
the KMP scans. The Go mirror is written but untested --
no Go toolchain on this machine.

BENCHTAB


Measured by hand under the build lock (load average
about 0.9 at the start and 1.3 at the end, so the
medians are soft), one warmup run then medians of 5
runs: Kara 30 ms, Rust 28 ms, C 38 ms, and Python 1.8 s (median of 3).
The Go mirror is written but untested -- no Go toolchain
on this machine.
