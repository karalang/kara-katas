# 3518. Smallest Palindromic Rearrangement II

You are given a **palindromic** string `s`
and an integer `k`.

Return the **k-th lexicographically
smallest** palindromic permutation of `s`.
If there are fewer than `k` distinct
palindromic permutations, return an empty
string.

**Note:** Different rearrangements that
yield the same palindromic string are
considered identical and are counted once.

```
s = "abba", k = 2   -> "baab"
s = "aa", k = 2     -> ""
s = "bacab", k = 1  -> "abcba"
```

**Constraints:** `1 <= s.length <= 10^4`;
`s` consists of lowercase English letters;
`s` is guaranteed to be palindromic;
`1 <= k <= 10^6`. Each arm is
`fn smallest_palindrome(s: ref String,
k: i64) -> String` (the solution arm as
`Solution.smallest_palindrome`; the brute
arm as `smallest_palindrome_brute`),
keeping LeetCode's own method name
(`smallestPalindrome`) for the question.
The arms also handle the out-of-constraint
cases of more than one odd letter count
(answer `""`, since no palindromic
permutation exists) and `k < 1` (answer
`""`).

## Approaches

A palindromic permutation is fixed by its
first half: each letter count is halved,
the one odd letter (if any) sits in the
middle, and the second half is the first
reversed. So the question is the k-th
distinct permutation of the half multiset,
with half length at most 5000 but `k` at
most `10^6` -- far too many permutations
to list, and no need to: build the half
left to right, and at each position try
the remaining letters in order, counting
how many distinct permutations each choice
would leave. Keep the letter whose count
reaches the remaining rank; subtract the
counts of the letters skipped. Every count
is capped at `k + 1`, because a count is
only ever compared against a rank of at
most `k`, or subtracted from the rank when
it is below it (and then it is exact). The
two fast arms differ in where their
binomials come from; the brute arm does
no counting at all.

| file | mechanism |
|---|---|
| `smallest_palindrome.kara` ★ | rank walk over the half multiset; each remaining-permutation count is the multinomial product over letters of C(left, count), every binomial built multiplicatively step by step (each partial product an exact binomial) and abandoned as soon as it reaches the cap `k + 1`; O(n + 26^2 * half_len) time, O(n) space for the answer |
| `smallest_palindrome_solution.kara` | the Solution template's arm: the same rank walk, but every binomial comes from a Pascal table `(half_len + 1) x 21` built once, capped at `k + 1` -- width 20 suffices because a needed C(left, take) with take >= 21 and take <= left / 2 is at least C(42, 21), far above the cap; O(n + 20 * half_len + 26^2 * half_len) time, O(21 * half_len) space |
| `smallest_palindrome_brute.kara` | the statement literally: enumerate every distinct permutation of the half multiset by next-permutation stepping from the sorted half, mirror each around the middle letter, collect all the palindromes, sort them, answer the k-th or `""`; no counting, no rank arithmetic; factorial in the half length in the worst case |
| `differential.kara` | the three arms against an independent oracle (backtracking enumeration of the half counts, mirrored and sorted -- no next-permutation stepping, no counting), thirteen more properties |

Idiomatic probing notes. There is no
combinatorial helper to reach for: a probe
calling `comb(10, 3)` fails with
`error[E0100]: undefined name 'comb'`, so
both fast arms hand-roll their binomials --
the star arm multiplicatively with an
early cap exit, the solution arm by
Pascal's rule. That is the algorithm
itself rather than a workaround, and no
silent workaround is hidden anywhere else.
Everything else probed worked exactly as
written: `s.bytes()` with `b[i] as i64 - 97`
for letter indices, building answers with
`String.new()` and `push` of letters from
`"abc...z".chars().collect()`,
`char.try_from(...).unwrap()` for shifted
letters, `Vec[(String, i64)]` harness cases
read as `c.0` / `c.1`, `sort()` on a
`Vec[String]`, string `<` for the
lexicographic property, and the oracle's
recursion over `mut ref` count/cur/out
vectors. (One naming note: `gen` is a
reserved keyword -- `error[E_RESERVED_KEYWORD]`
-- so the oracle's enumerator is called
`enumerate_palindromes`.) The cap
arithmetic relies on the constraints:
with `cap = k + 1 <= 1000001` and
`left <= 5000`, no intermediate in the
star arm exceeds about `5 * 10^9`, well
inside `i64`, and the solution arm's
width-20 Pascal table is justified above.

All three arms print the same 3 lines: the
three examples above plus `("a", 1)`,
`("a", 2)`, `("aa", 1)`, `("abba", 1)`,
`("abba", 3)`, `("bacab", 2)`,
`("aabbaa", 2)`, `("abcba", 2)`,
`("aaaa", 1)`, `("zyz", 1)`,
`("abccba", 6)`, `("abccba", 4)`,
`("racecar", 1)`, `("racecar", 6)` and
`("ab", 1)` (the last out of constraint:
two odd counts, answer `""`), in order,
each answer bracketed so the empty string
shows: `[baab] [] [abcba] [a] [] [aa]
[abba] [] [bacab] [abaaba] [bacab] [aaaa]
[zyz] [cbaabc] [bcaacb] [acrerca]
[rcaeacr] []`; a big case, a length-81
palindrome whose half is 38 a's with one
b and one c at LCG-drawn positions (seed
1234567, the c position redrawn while it
collides with the b), middle letter d,
`k = 1000` of the `40 * 39 = 1560` distinct
palindromes (`big case: checksum
201838713`) -- long `s`, but few distinct
palindromes, so the brute arm's enumeration
stays feasible on the identical generation;
and 1000 random cases from the LCG (seed
3518: half length in `0..=7` drawn first,
then that many half letters in `a..c`, then
a middle draw in `0..=3` where `3` means no
middle and an empty half forces one, then
`k` in `1..=12`) (`1000 random cases:
checksum 505043001`). The small half keeps
the brute arm feasible on the identical
generation. The checksums fold in each
answer as `check = (check * 131 + len + 1)
% 1000000007`, then each byte the same way.
`smallest_palindrome.py` mirrors the ★ arm
(multiplicative capped binomials) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
backtracking enumeration over the half
counts -- choose a letter with count left,
recurse -- collecting each mirrored
palindrome and sorting the list. No
next-permutation stepping (the brute arm)
and no counting (the fast arms). 1000
random cases from the LCG (seed 3518, the
same generation as the harness: half length
in `0..=7`, half letters in `a..c`, a
middle draw, `k` in `1..=12`).

| | property |
|---|---|
| P1 | the three arms equal the backtracking oracle |
| P2 | the answer is empty exactly when `k` exceeds the number of distinct palindromic permutations |
| P3 | a non-empty answer is a palindrome using exactly the letters of `s` |
| P4 | `k = 1` is the sorted-half palindrome |
| P5 | `k = total` is the reverse-sorted-half palindrome |
| P6 | one past the end (`k = total + 1`) is empty |
| P7 | only the letter counts matter: feeding the sorted letters changes nothing |
| P8 | shifting every letter up by one shifts the answer with the input |
| P9 | mirroring the alphabet inside `a..c` reverses the order: rank `k` becomes rank `total - k + 1` |
| P10 | removing the middle character leaves the same half problem: the answer loses its middle too |
| P11 | the answer fed back as input has the same k-th permutation |
| P12 | the next rank is the next oracle palindrome, strictly larger; at or past the end it is empty |
| P13 | a single repeated letter has exactly one palindromic permutation, at any length |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases:
checksum 505043001, 17000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on one
length-10000 palindrome -- 5000 half
letters in `a..z` from the LCG (seed 3518),
mirrored -- queried 300 times with `k` in
`1..=1000000` drawn from the same LCG
stream, folding the last 64 bytes of each
answer's first half into the checksum (that
is where the rank actually changes the
answer; the prefix is the sorted half until
the remaining permutations drop below `k`).
Every implementation prints `300 queries:
checksum 545809533`; that sink was verified
identical across the Kara, Rust (including
the overflow-checks twin), C and Python
mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before
timing. Generation is inside the timed
region for every implementation; it draws
5000 letters once against 300 queries that
each rescan the 10000 letters and walk
5000 half positions, so the queries
dominate. The Go mirror is written but
untested -- no Go toolchain run for it.

BENCHTAB

Measured by hand under the build lock (load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 43 ms, Rust 42 ms (46 ms overflow-checks), C 34 ms, Python 2.58 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
