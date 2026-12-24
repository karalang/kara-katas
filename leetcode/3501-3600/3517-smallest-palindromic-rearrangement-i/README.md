# 3517. Smallest Palindromic Rearrangement I

You are given a **palindromic** string `s`.
Return the **lexicographically smallest**
palindromic permutation of `s`.

```
s = "z"      -> "z"
s = "babab"  -> "abbba"
s = "daccad" -> "acddca"
```

**Constraints:** `1 <= s.length <= 10^5`;
`s` consists of lowercase English letters;
`s` is guaranteed to be palindromic. Each
arm is `fn smallest_palindrome(s: ref
String) -> String` (the solution arm as
`Solution.smallest_palindrome`; the brute
arm as `smallest_palindrome_brute`),
keeping LeetCode's own method name
(`smallestPalindrome`) for the question.
The arms also handle the out-of-constraint
empty string (answer `""`).

## Approaches

A palindromic rearrangement is fixed by its
left half: the right half is its mirror, and
an odd length's middle letter cannot move,
since every other letter is used in mirrored
pairs. The left half must hold half of each
letter's count -- exactly the multiset already
in the input's left half -- so the smallest
rearrangement is the one whose left half is
that multiset in ascending order. The two
fast arms differ in how they order the half:
counting sort over the 26 letters, or
comparison-sorting the input's left-half
characters directly. The brute arm uses
neither the half/mirror insight nor counting.

| file | mechanism |
|---|---|
| `smallest_palindrome.kara` ★ | counting sort: count the 26 letters, emit half of each count from `'a'` to `'z'` as the left half, then the odd-count letter if any, then the half reversed; O(n + 26) time, O(n) space for the answer |
| `smallest_palindrome_solution.kara` | the Solution template's arm: take the input's left-half characters, `sort()` them, then mirror them around the unchanged middle character; O(n log n) time, O(n) space |
| `smallest_palindrome_brute.kara` | the statement literally: walk every distinct permutation of the letters by next-permutation steps from the sorted string, keep the palindromes, answer the lexicographically smallest kept one; O(n! * n) worst-case time, O(n) space |
| `differential.kara` | the three arms against an independent oracle (insertion-sort the left half by hand, then mirror -- no counting table, no library sort, no permutation walk), fourteen more properties |

Idiomatic probing notes. Everything probed
worked exactly as written; no diagnostics
and no gaps were found. In particular
`s.bytes()` with `counts[*b - b'a']` indexing,
building the answer as a `Vec[u8]` and
converting with `String.from_utf8(out)
.unwrap()`, `Vec[u8].sort()` and
`Vec[char].sort()`, `s.chars().take(n / 2)
.collect()`, `.skip(n / 2).take(1)` for the
middle character, iterating `left.iter()
.rev()`, lexicographic `String` comparison
(`cand < best`, `want <= s`), `"a".repeat(n)`,
`push_str`, and `s.chars().rev().collect()`
all type-check and run as spelled. No silent
workaround is hidden anywhere.

All three arms print the same 3 lines: the
three examples above plus `"a"`, `"aa"`,
`"baab"`, `"abcba"`, `"cbaabc"`, `"zyz"`,
`"aaaa"`, `"dcbaabcd"`, `"racecar"`,
`"zzazz"` and `"bcaacb"`, in order (`z abbba
acddca a aa abba abcba abccba zyz aaaa
abcddcba acrerca zzazz abccba`); a big case,
a palindrome of length 9 (left half 4 letters
in `a..z` plus a middle letter) from the LCG
(seed 1234567), which answers `big case:
checksum 739574722`; and 1000 random cases
from the LCG (seed 3517: left-half length in
`0..=3` drawn first, then the middle flag in
`0..=1`, forced to 1 for an empty half, then
the half letters and any middle letter in
`a..d`) (`1000 random cases: checksum
412139156`). Small lengths in both lines keep
the brute arm's permutation walk feasible on
the identical generation. The checksum folds
in each answer string as `check = (check *
131 + length) % 1000000007`, then each letter
as `check = (check * 131 + (letter - 'a' +
1)) % 1000000007`, identically in every arm,
the differential and every bench mirror.
`smallest_palindrome.py` mirrors the ★ arm
(counting sort) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle: insertion-sort
the left half by hand, then mirror it around
the unchanged middle -- no counting table, no
library sort and no permutation walk. 1000
random cases from the LCG (seed 3517, the same
generation as the harness).

| | property |
|---|---|
| P1 | the three arms equal the insertion-sort oracle |
| P2 | the answer is a palindrome |
| P3 | the answer is a permutation of the input (same sorted letters) |
| P4 | the length is preserved |
| P5 | idempotent: the answer rearranges to itself |
| P6 | the answer is no larger than the input, itself a candidate |
| P7 | the left half is nondecreasing |
| P8 | an odd length keeps the input's middle letter in the middle |
| P9 | one letter gives itself; no letters give `""` |
| P10 | a constant string is already its smallest rearrangement |
| P11 | doubling: `s + s` answers the sorted letters of `s` mirrored |
| P12 | wrapping in `'a'`s puts the pair at both ends of the answer |
| P13 | wrapping in `'z'`s puts the pair innermost, flanking the middle |
| P14 | shifting every letter one step up (`a..d` to `b..e`) shifts the answer the same way |
| P15 | the arms agree |

All 19,000 checks pass: `1000 cases: checksum
412139156, 19000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 random
palindromes of length 100000 (the constraint
maximum) from the LCG (seed 3517): a left half
of 50000 letters in `a..z`, mirrored. Each
case counts 100000 letters, builds the
100000-letter answer and folds it into the
checksum. Every implementation prints `20
random cases: checksum 743821368`; that sink
was verified identical across the Kara, Rust,
C and Python mirrors, and `bench.sh` checks
the compiled Kara sink against the mirrors
before timing. Generation is inside the timed
region for every implementation; per case it
draws 50000 letters and mirrors them, against
the counting/build/fold passes over 100000
letters, so generation and the arm are the
same order of work. The Go mirror is written
but untested -- no Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (load about 1.5--1.6, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 25 ms, Rust 29 ms (28 ms overflow-checks), C 23 ms, Python 786 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
