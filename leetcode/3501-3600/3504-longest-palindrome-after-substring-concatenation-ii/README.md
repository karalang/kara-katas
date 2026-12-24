# 3504. Longest Palindrome After Substring Concatenation II

You are given two strings `s` and `t`. You can
select a substring from `s` (possibly empty)
and a substring from `t` (possibly empty),
then concatenate them in order to create a new
string.

Return the length of the longest palindrome
that can be formed this way.

```
s = "a",     t = "a"     -> 2
s = "abc",   t = "def"   -> 1
s = "b",     t = "aaaa"  -> 4
s = "abcde", t = "ecdba" -> 5
```

**Constraints:** `1 <= s.length, t.length <=
1000`; `s` and `t` consist of lowercase English
letters. Each arm is `fn longest_palindrome(s:
ref String, t: ref String) -> i64` (the
solution arm as `Solution.longest_palindrome`;
the brute arm as `longest_palindrome_brute`),
keeping LeetCode's own method name
(`longestPalindrome`) for the question. The
arms also handle out-of-constraint empty
strings. (3503 is the same problem with lengths
capped at 30; this is the length-1000 version,
so the star arm must be polynomial with a small
constant, not an enumeration.)

## Approaches

Peel a formed palindrome `A + B` (`A` from `s`,
`B` from `t`) from the outside in: the matched
outer pairs take a prefix of `A` against a
reversed suffix of `B`, and the middle that
remains is a palindrome lying wholly in `s` or
wholly in `t` -- if it spanned both, its outer
characters would either match (one more peeled
pair) or break the palindrome. So with
`dp[i][j]` = the longest `k` such that
`s[i..i+k] == reverse(t[j-k..j])`, the answer
is the maximum over all `i`, `j` of `2k` plus
the longest palindrome starting at `i + k` in
`s` or ending at `j - k` in `t`; the `k = 0`
cells cover using one string alone. The brute
arm does not use the insight at all.

| file | mechanism |
|---|---|
| `longest_palindrome.kara` ★ | Manacher radii on `s` and on reversed `t`, turned into longest-palindrome-starting-at / ending-at tables in O(n + m) by bucketing centers by their maximal palindrome's left edge and sweeping with a running maximum center; then the matching DP in two rows, evaluating each cell's candidate as it is filled; O(n * m) time, O(n + m) space |
| `longest_palindrome_solution.kara` | the Solution template's arm: the start/end tables come from expanding around every center and recording every palindrome substring found (no Manacher radii), and the matching DP is a full (n + 1) x (m + 1) table scanned in a second pass; O(n^2 + m^2 + n * m) time, O(n * m) space |
| `longest_palindrome_brute.kara` | the statement literally: enumerate every substring of `s` and every substring of `t` (empty included), longest total length first, and check the concatenation reads the same backwards with two pointers over the concatenated byte sequence; pairs that cannot beat the best so far are skipped, which is what lets the length-1000 harness cases finish; no DP, no radii; O(n^2 * m^2 * (n + m)) worst-case time |
| `differential.kara` | the three arms against a literal oracle (enumerate every substring pair, build the concatenated byte vector outright, keep the longest equal to its own reverse), thirteen more properties |

Idiomatic probing notes. The gap: the natural
spelling for reaching into a string, indexing
it as `s[i]`, is rejected with
``error[E0268]: String does not support
indexing with []`` (``s[i] would hide an O(n)
scan -- Strings are UTF-8 encoded and
characters are variable-width``, with the help
``use s.char_at(i) for the i-th character
(O(n)) ... or s.bytes()[i] for raw byte access
(O(1))``) -- so every arm takes one
`s.bytes().iter().collect()` snapshot into a
`Vec[u8]` and indexes that; the alphabet is
lowercase ASCII, so byte equality is character
equality. A second, smaller one: concatenating
a substring view, `s[0..2] + "xy"`, is rejected
with ``error[E0208]: '+' on 'Str' needs an
owned 'String' on its left`` (the fix it names,
`.to_string()` first, works); the arms never
need it, building strings with `"a".repeat(n)`,
owned `clone() + "a"`, and
`String.from_utf8(...).unwrap()` instead.
Everything else probed worked as written:
`Vec[(String, String)]` case literals with
tuple destructuring in `for (s, t) in
cases.iter()`, `s[0..2]` slicing,
`p.chars().rev().collect()` into a `String`,
`Vec.filled(n, 0)` / `Vec.filled(n, -1)` tables
indexed and assigned in place, `i64` `.min` /
`.max`, `b'a' + (next_random(mut seed) % 3) as
u8` letter generation inside a `map` closure
capturing the mutable seed, whole-`Vec[u8]`
equality against its `iter().rev().collect()`
for the oracle, and `.any(...)` nested over two
strings' bytes for the common-letter property.

All three arms print the same 3 lines: the four
examples above plus `("a","b")`, `("ab","ba")`,
`("ab","ab")`, `("aa","aa")`, `("abc","cba")`,
`("abcd","dcba")`, `("xyz","abc")`,
`("aab","baa")`, `("aaaa","b")`,
`("race","car")`, `("ab","a")`, `("ba","ab")`,
`("","")`, `("","aa")` and `("ab","")`, answers
in order (`2 1 4 5 1 4 3 4 6 8 1 6 4 7 3 4 0 2
1`); big cases at the constraint maximum, both
strings of length 1000 and structured so the
brute arm's longest-first pruning settles them
at once -- `"a" * 1000` against `"a" * 999 +
"b"` answers 1999 (the `b` can never join) and
`"ab" * 500` against `"ba" * 500` concatenates
whole into a palindrome of length 2000 --
folded as `big case: checksum 263869`; and 1000
random cases from the LCG (seed 3504: lengths
in `1..=9` drawn first, `s` then `t`, then the
letters of `s`, then of `t`, each in `'a'..'c'`
so palindromes actually occur; small enough for
the brute arm) (`1000 random cases: checksum
922148999`). The checksums fold in each answer
as `check = (check * 131 + got) % 1000000007`.
`longest_palindrome.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: for every substring
pair it builds the concatenated byte vector
outright and keeps the longest that equals its
own reverse, with no DP, no radii and no
two-pointer walk. 1000 random cases from the
LCG (seed 3504, the same generation as the
harness: lengths in `1..=9`, letters in
`'a'..'c'`).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: at least 1, at most `n + m` |
| P3 | at least the longest palindromic substring of `s` alone, and of `t` alone |
| P4 | appending a letter to either string never lowers the answer |
| P5 | reversal symmetry: `f(s, t) == f(reverse(t), reverse(s))` |
| P6 | shifting both alphabets by one changes nothing |
| P7 | one repeated letter: `"a" * n` against `"a" * m` answers `n + m` |
| P8 | disjoint alphabets (`t` shifted into `'d'..'f'`): the answer is the better single string |
| P9 | dropping the last letter of either string never raises the answer |
| P10 | a string against its own reverse answers `2n`, both ways round |
| P11 | empty strings: `f("", "") == 0`, one side empty leaves that side's longest palindrome |
| P12 | the answer is `n + m` exactly when `s + t` whole is a palindrome |
| P13 | a letter occurring in both strings gives an answer of at least 2 |
| P14 | the arms agree |

All 23,000 checks pass: `1000 cases: checksum
922148999, 23000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 150 random string
pairs of length 300 over `'a'..'d'` from the
LCG (seed 3504: the 300 letters of `s`, then
the 300 of `t`, per case), folding every answer
into the checksum. Every implementation prints
`150 random cases: checksum 573157205`; that
sink was verified identical across the Kara,
Rust (including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per case it draws 600 letters
and then runs the 300 x 300 matching DP, so the
DP dominates. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load
about 1.7--2.7, sibling work on the same VM, so
medians are soft -- Kara's five runs alone
spread 131--222 ms), one warmup then medians of
5 whole-process runs (Python 3): Kara 191 ms,
Rust 94 ms (73 ms overflow-checks), C 66 ms,
Python 3.74 s. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
