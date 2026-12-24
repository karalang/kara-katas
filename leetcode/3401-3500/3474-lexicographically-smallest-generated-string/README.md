# 3474. Lexicographically Smallest Generated String

Given two strings `str1` (length `n`, only `'T'` and
`'F'`) and `str2` (length `m`, lowercase letters), a
string `word` of length `n + m - 1` is **generated** by
them when, for every index `i`, the length-`m` substring
`word[i..i + m - 1]` equals `str2` if `str1[i] == 'T'`
and does not equal `str2` if `str1[i] == 'F'`. Return
the lexicographically smallest generated string, or
`""` if none can be generated.

```
str1 = "TFTF", str2 = "ab"   ->  "ababa"
str1 = "TFTF", str2 = "abc"  ->  ""
str1 = "F",    str2 = "d"    ->  "a"
```

**Constraints:** `1 <= n == str1.length <= 10^4`;
`1 <= m == str2.length <= 500`; `str1` consists only of
`'T'` or `'F'`; `str2` consists only of lowercase
English letters. Each arm is
`fn generate_string(str1: ref String, str2: ref String)
-> String` (the solution arm as
`Solution.generate_string`; the brute arm as
`generate_string_brute`), keeping LeetCode's own method
name (`generateString`) for the question.

## Approaches

| file | mechanism |
|---|---|
| `lexicographically_smallest_generated_string.kara` ★ | fix the T windows, then repair the F windows: the answer starts as all `'a'`; each `'T'` writes `str2` over its window and marks those bytes fixed, a fixed byte disagreeing with a later T window meaning impossible; then each `'F'` window that still equals `str2` is broken at its rightmost unfixed byte, turned `'a'` to `'b'` -- the least lexicographic disturbance, and one that never re-breaks an earlier F window -- while an F window with no unfixed byte is impossible; O(n·m) |
| `lexicographically_smallest_generated_string_solution.kara` | build left to right, always taking the smallest letter that keeps completion possible: the T windows first force the bytes they cover (a disagreement, or an F window already forced to equal `str2`, is impossible); each F window carries counters of its still-undetermined bytes and its determined bytes already matching `str2`, and a window is doomed exactly when its last undetermined byte would complete the match, so at an unforced position `'a'`..`'z'` are tried in order and the first letter dooming no covering window is written, updating the counters; O(n·m) |
| `lexicographically_smallest_generated_string_brute.kara` | depth-first search over the answer's positions, left to right, trying candidate letters in increasing order and backtracking on the first violated window, so the first complete string reached is the smallest generated one; the candidates are `'a'`, `'b'` and the letters of `str2` (forced positions take a `str2` letter, an unforced position of a smallest string can be taken as `'a'`, or `'b'` where `'a'` would complete an F window), a letter being rejected at once when a covering T window dictates a different byte or it completes an F window equal to `str2`; exponential in the answer length in the worst case |
| `differential.kara` | the three arms against a literal oracle, thirteen more properties |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report once one
unnecessary `as i64` cast (flagged by a
`lossless_cast` warning) was dropped: the star arm's
`Vec.filled(n + m - 1, b'a')` byte answer with a
parallel `Vec[bool]` fixed array and
`String.from_utf8(ans).unwrap()`; the solution arm's
`Vec[i64]` forced array with a `-1` sentinel beside the
per-window counters, the `'a'`..`'z'` trial loop as
`b'a' + k as u8` over `0..26`, and the covering-window
range `max(0, pos - m + 1)..min(n, pos + 1)`; the brute
arm's candidate `Vec[u8]` built with `contains`/`push`
and `sort()`, slice equality `ans[i..pos] ==
t[0..m - 1]` for the completing F window, and recursion
to depth `n + m - 1 = 10499` on the big case; the
harness's `shown.iter().map(...)` with an
empty-to-`"<empty>"` closure joined with `" | "`,
`"T" + "F".repeat(9999)` for the big input, and the
`flags`/`letters` char tables indexed by the LCG; and
the differential's string-slice equality
`word[i..i + m] == str2`, `str1.contains("T")`,
`str2.bytes().contains(byte)`, slice comparison
`extended[0..n + m - 1].to_string() >= want`, and
`"a".repeat(m - 1) + "b"` at `m = 1`. No feature gap
found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `"T"`/`"a"`, `"F"`/`"a"` (the one position
must differ from `'a'`, so `"b"`), `"T"`/`"z"`,
`"FF"`/`"aa"` and `"FFF"`/`"aa"` (flips alternating
through the answer), `"TT"`/`"aa"`, `"TT"`/`"ab"` (the
second T window disagrees with the first), `"TTT"`/
`"aaa"`, `"TFT"`/`"aaa"` (the F window is fully fixed
and equal), `"FT"`/`"aa"` (the repair lands on the one
unfixed byte before the T window), `"TF"`/`"aa"`,
`"FF"`/`"b"`, `"F"`/`"aa"`, `"F"`/`"ba"`, `"T"`/`"ba"`,
`"FFFF"`/`"a"`, `"TTTT"`/`"abab"`, `"TFT"`/`"aba"`,
`"FTF"`/`"aba"`, `"FF"`/`"aaa"`, `"F"`/`"aaa"` and
`"TFTF"`/`"ba"`, joined with `" | "` and empty answers
shown as `<empty>` (`ababa | <empty> | a | a | b | z |
aba | abab | aaa | <empty> | aaaaa | <empty> | baa |
aab | aa | ab | aa | ba | bbbb | <empty> | ababa |
aabaa | aaba | aab | babaa`); a big case at both
constraint maxima, `n = 10000` and `m = 500`, with
`str1` a `'T'` then all `'F'` and `str2` all `'a'`
(the first window fixed to `'a'`s, every 500th byte
after it flipping to `'b'`), answering length `10499`
with checksum `967793310`; and 2000 random cases from
the LCG (`n` in `1..8`, `m` in `1..4`, `str1` over
T/F, `str2` over a..c, drawn in that order, within the
constraints) (`2000 random cases: checksum
962118871`). The checksum folds in each answer's
length, then its bytes, as `c = (c * 131 + byte) %
1000000007`, so the empty answer folds apart from
every nonempty one.
`lexicographically_smallest_generated_string.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle: depth-first over the answer's
positions trying `'a'`, `'b'`, `'c'` in order,
rejecting a letter only when a covering T window
dictates a different byte or it completes an F window
equal to `str2`, so the first complete string reached
is the smallest generated one. Three letters suffice
because the differential draws `str2` over a..b:
lowering every letter past `'c'` of a generated string
to `'c'` leaves T windows untouched (their letters
come from `str2`) and keeps F windows unequal, so a
smallest string over `'a'`..`'z'` is found over
`'a'`..`'c'` -- no fixed array, no counters, no
restriction to `str2`'s letters. 1500 random cases from
the LCG (`n` in `1..7`, `m` in `1..4`, `str1` over
T/F, `str2` over a..b, so T conflicts, F repairs and
empty answers are all common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is empty or has length `n + m - 1` |
| P3 | a nonempty answer is generated, window by window off the statement |
| P4 | every T window of a nonempty answer equals `str2` |
| P5 | no F window of a nonempty answer equals `str2` |
| P6 | the star arm only writes `'a'`, `'b'` or a letter of `str2` |
| P7 | all-F with `str2` not all `'a'` answers the all-`'a'` string |
| P8 | all-T answers the forced string itself, or empty on disagreement |
| P9 | local minimality: lowering any unforced `'b'` to `'a'` breaks generation |
| P10 | emptiness is exactly a T disagreement or an F window forced to equal `str2` |
| P11 | appending an `'F'` to `str1` never makes the answer's prefix smaller |
| P12 | at `m = 1`, `str2 = "a"`, each position is `'a'` under T and `'b'` under F |
| P13 | at `n = 1`, T gives `str2` and F gives all-`'a'`, last byte flipped when that equals `str2` |
| P14 | the arms agree |

All 25,500 checks pass: `1500 cases: checksum
116034415, 25500 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer's length and
bytes, as in the harness.

## Benchmarks

The bench runs the ★ arm on 12 cases of `n = 10000`,
`m = 200`, cycling three shapes so every branch does
real work: all-F against all-`'a'` (every F window
matches `str2` until a flip breaks it, so the window
scans run long), alternating T/F against `"ab"`
repeated (T windows written, F windows mismatching at
their first byte), and all-T against all-`'a'` (every
window written). The checksum folds in each answer's
length and bytes. Every implementation prints `12
cases: checksum 37218071`; that sink was verified
identical across the Rust, C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against the
mirrors before timing. Generation of the two input
strings is inside the timed region for every
implementation; it is linear in `n + m` against the
algorithm's `n·m` window work, so it is a small share
of each case. The Go mirror is written but untested --
no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.7 at the start and 1.8 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 35 ms, Rust 20 ms, C 17 ms, Python 2.71 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
