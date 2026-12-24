# 3503. Longest Palindrome After Substring Concatenation I

You are given two strings, `s` and `t`. You
can create a new string by selecting a
substring from `s` (possibly empty) and a
substring from `t` (possibly empty), then
concatenating them in order.

Return the length of the **longest
palindrome** that can be formed this way.

```
s = "a",     t = "a"     -> 2
s = "abc",   t = "def"   -> 1
s = "b",     t = "aaaa"  -> 4
s = "abcde", t = "ecdba" -> 5
```

**Constraints:** `1 <= s.length, t.length <=
30`; `s` and `t` consist of lowercase English
letters. Each arm is `fn longest_palindrome(s:
ref String, t: ref String) -> i64` (the
solution arm as `Solution.longest_palindrome`;
the brute arm as `longest_palindrome_brute`),
keeping LeetCode's own method name
(`longestPalindrome`) for the question. The
arms also handle the out-of-constraint empty
string on either side: with one side empty
the answer is the longest palindromic
substring of the other, and with both empty
it is 0.

## Approaches

Write the chosen concatenation as `A + B`,
with `A` from `s` and `B` from `t`. If
`|A| <= |B|` then `B` must end with
`reverse(A)` and the part of `B` before it
must itself be a palindrome; if `|B| <= |A|`
then `A` must start with `reverse(B)` and the
part of `A` after it must itself be a
palindrome. The two efficient arms use that
split in different ways; the brute arm does
not use it at all.

| file | mechanism |
|---|---|
| `longest_palindrome.kara` ★ | palindrome bounds plus a match-run DP: expanding around every centre gives, per boundary of each string, the longest palindromic substring starting and ending there; `run[i][j]` is the length of the match between `s` read backwards from `i` and `t` read forwards from `j`, so the best `A` whose reverse starts at a boundary `q` of `t` is `max_i run[i][q]` and the best `B` whose reverse ends at a boundary `p` of `s` is `max_j run[p - 1][j]`; the answer is the best boundary total `(palindrome in t ending at q) + 2 * best A` or `(palindrome in s starting at p) + 2 * best B`; O(n * m + n^2 + m^2) time, O(n * m) space |
| `longest_palindrome_solution.kara` | the Solution template's arm: an outside-in DP over states `(i, j)` -- the outer characters chosen so far are a prefix of `A` ending just before `s[i]` and a suffix of `B` starting just after `t[j]`, matched in mirror pairs; the remaining middle is empty, a palindrome in `s` starting at `i`, a palindrome in `t` ending at `j`, or one more matched pair `s[i] == t[j]` around state `(i + 1, j - 1)`; palindrome bounds come from the interval DP table `pal[i][j]` by increasing length, and the answer is the best state over every starting `i` and ending `j`; O(n * m + n^2 + m^2) time and space |
| `longest_palindrome_brute.kara` | the statement literally: every substring of `s` (empty included) concatenated with every substring of `t` (empty included), each concatenation checked with two pointers walking in from both ends; substring lengths are tried longest first so pairs that cannot beat the best length found are skipped unbuilt; no split insight; O(n^2 * m^2 * (n + m)) time, O(n + m) space |
| `differential.kara` | the three arms against a length-descending oracle (try total lengths from `n + m` down, every split between the two substrings and every pair of starting positions, a concatenation counting when it equals its own reversal; no DP, no bounds tables), thirteen more properties |

Idiomatic probing notes. Two diagnostics.
First, the natural helper signature taking the
bytes as `ref Vec[i64]` is rejected:
`error[E0200]: expected 'Vec[i64]', found
'Slice[u8]'` -- `s.bytes()` is a `Slice[u8]`,
so the bounds helpers take `ref Slice[u8]` and
index it directly, as written above. Second,
building a shifted letter with the natural
cast is rejected: `error[E_INT_AS_CHAR]:
cannot cast 'i64' to 'char' directly because
not every integer is a valid Unicode scalar
(surrogate range, values above '0x10FFFF');
help: 'char.try_from(n)' returns 'Result[char,
_]'` -- so the differential's letter shift
uses `char.try_from(*x as i64 + 1).unwrap()`,
the minimal alternative the diagnostic itself
names; no silent workaround is hidden anywhere
else. Everything else probed worked as
written: `Vec[Vec[String]]` case literals with
empty strings, passing `pair[0]` / `pair[1]`
and string literals to `ref String`
parameters, tuple returns destructured as
`let (s_start, _s_end) = pal_bounds(sb)`,
`Vec.filled(n, Vec.filled(m, 0))` and
`Vec[Vec[bool]]` tables with nested indexed
assignment `run[i][j] = v` (no row aliasing),
`(0..n + 1).rev()` ranges, `s.chars().rev()
.collect()` for reversal, `chars().skip(1)` /
`take(m - 1)` for dropping a character,
`clone()` plus `push` / `push_str` for
appending and concatenating, whole-`Vec[u8]`
and whole-`String` equality, bool equality in
`(want == n + m) == (cat == reversed(cat))`,
`String.from_utf8(Vec.filled(n, b'a'))
.unwrap()` for the all-same-letter strings,
and `"abcd".chars().collect()` into a
`Vec[char]` indexed by the LCG draw for
generation.

All three arms print the same 3 lines: the
four examples above plus `("", "")`,
`("a", "")`, `("", "z")`, `("a", "b")`,
`("aa", "bb")`, `("ab", "ba")` (the whole
`abba`), `("ab", "a")` (`aba`), `("ba", "ab")`
(`baab`), `("abc", "cba")` (`abccba`),
`("abca", "acba")` (`abcaacba`),
`("aaaa", "aaaa")`, `("ab", "cd")`,
`("race", "car")` (`racecar`) and
`("ab", "bc")` (just `bb`), flattened in order
(`2 1 4 5 0 1 1 1 2 4 3 4 6 8 8 1 7 2`); a big
case, both strings at the constraint maximum
length 30 with letters in `a..d` from the LCG
(seed 1234567, `s` drawn first), which answers
`big case: answer 11`; and 1000 random cases
from the LCG (seed 3503: each length in
`1..=10` drawn before its string, letters in
`a..c`) (`1000 random cases: checksum
906766030`). The checksum folds in each answer
as `check = (check * 131 + got) % 1000000007`.
`longest_palindrome.py` mirrors the ★ arm
(centre expansion plus the match-run DP) and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a length-descending oracle: it tries
total lengths from `n + m` down, every split
of the total between a substring of `s` and a
substring of `t`, and every pair of starting
positions, counting a concatenation when it
equals its own reversal; the first total that
counts is the answer. 1000 random cases from
the LCG (seed 3503, the same generation as the
harness: each length in `1..=10` drawn before
its string, letters in `a..c`).

| | property |
|---|---|
| P1 | the three arms equal the length-descending oracle |
| P2 | bounds: `1 <= answer <= n + m` |
| P3 | reversing both strings and swapping their order keeps the answer |
| P4 | appending a character to either string never lowers the answer |
| P5 | with one side empty, the answer is the longest palindromic substring of the other |
| P6 | single characters: `("a", "b")` gives 1, `("a", "a")` gives 2 |
| P7 | all the same letter on both sides reaches `n + m` |
| P8 | shifting every letter of both strings up by one keeps the answer |
| P9 | at least the longest palindromic substring of either string alone |
| P10 | the full length `n + m` is reached exactly when `s + t` is itself a palindrome |
| P11 | dropping a character from either string never raises the answer |
| P12 | pairing a string with its own reversal reaches the full length: `(s, reverse(s))` gives `2n`, `(reverse(t), t)` gives `2m` |
| P13 | at least the longest palindromic substring of `s + t` (each is a valid concatenation) |
| P14 | the arms agree |

All 22,000 checks pass: `1000 cases: checksum
906766030, 22000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 10000 random
string pairs of length 30 (the constraint
maximum) over `a..d` from the LCG (seed 3503,
`s` drawn first), folding every answer into
the checksum. Every implementation prints
`10000 random cases: checksum 478222269`; that
sink was verified identical across the Kara,
Rust (including overflow-checks), C and
Python mirrors, and `bench.sh` checks the
compiled Kara sink against the mirrors before
timing. Generation is inside the timed region
for every implementation; per case it draws 60
letters and then runs the bounds expansion and
the 30x30 match-run DP over them, so the DP
dominates. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock
(load about 1.5--1.7, sibling work on
the same VM, so medians are soft), one warmup
then medians of 5 whole-process runs (Python
3): Kara 78 ms, Rust 124 ms
(101 ms overflow-checks), C 55 ms, Python
3.09 s. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
