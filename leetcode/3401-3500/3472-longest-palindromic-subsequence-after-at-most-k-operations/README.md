# 3472. Longest Palindromic Subsequence After at Most K Operations

Given a string `s` and an integer `k`, in one
operation you can replace the character at any
position with the next or previous letter in the
alphabet, wrapping around so that `'a'` is after
`'z'` (`'a'` becomes `'b'` or `'z'`; `'z'` becomes
`'a'` or `'y'`). Return the length of the longest
palindromic subsequence of `s` that can be obtained
after performing at most `k` operations. Pairing two
positions in the palindrome therefore costs their
circular alphabet distance `min(d, 26 - d)`, at most
13, and a centre character costs nothing.

```
s = "abced",  k = 2  ->  3
s = "aaazzz", k = 4  ->  6
```

**Constraints:** `1 <= s.length <= 200`;
`1 <= k <= 200`; `s` consists of only lowercase
English letters. Each arm is
`fn longest_palindromic_subsequence(s: String,
k: i64) -> i64` (the solution arm as
`Solution.longest_palindromic_subsequence`; the
brute arm as
`longest_palindromic_subsequence_brute`), keeping
LeetCode's own method name
(`longestPalindromicSubsequence`) for the question.

## Approaches

| file | mechanism |
|---|---|
| `longest_palindromic_subsequence_after_at_most_k_operations.kara` ★ | invert the budget dimension: `k >= 13 * (n / 2)` makes the whole string a palindrome outright; otherwise compute, bottom-up by interval length with three rolling flat layers, the minimum operations needed for every palindromic-subsequence length `l` in every interval (skip either end, or pair the ends for their circular distance plus the inner interval's cost for `l - 2`; lengths 0 and 1 cost 0), and answer the largest `l` whose minimum cost for the whole string is at most `k`; O(n^3) time, O(n^2) space |
| `longest_palindromic_subsequence_after_at_most_k_operations_solution.kara` | the Solution template's arm, memoized search over `(i, j, remaining budget)`: drop either end, or pair the ends for their circular distance and recurse inside with the budget reduced, the budget capped at `13 * (n / 2)` and the memo table flat with `-1` for uncomputed; O(n^2 · k) states |
| `longest_palindromic_subsequence_after_at_most_k_operations_brute.kara` | no budget or length dimension in the table at all: every interval keeps its whole Pareto frontier of `(operations, length)` trade-offs (sorted by cost, strictly increasing length, dominated and over-`k` points dropped), merged bottom-up from drop-left, drop-right and pair-the-ends (the inner frontier shifted by the circular distance and by 2); the answer is the largest length on the whole string's frontier; O(n^2 · f) time and space for frontier size `f` |
| `differential.kara` | the three arms against a literal bitmask-subsequence oracle, fourteen more properties |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report: the star
arm's `s.bytes().iter().map(|b| (*b - b'a') as i64)
.collect()` letter codes, `Vec.filled(n * width,
inf)` flat rolling layers reassigned layer to layer
(`prev2 = prev1; prev1 = cur;`), and
`(codes[i] - codes[j]).abs()` with `d.min(26 - d)`;
the solution arm's recursion threading `codes: ref
Vec[i64]` and `memo: mut ref Vec[i64]` through
`dfs`; the brute arm's `Vec[Vec[(i64, i64)]]` of
frontiers with `.clone()` of the inner frontier,
passing frontier elements as `ref Vec[(i64, i64)]`
arguments to the merge, and the closing
`.iter().filter(...).map(...).max().unwrap_or(0)`
chain; the harness's
`String.from_utf8((0..200).map(...).collect())
.unwrap()` big string, byte-vector building with
`b'a' + (next_random(mut seed) % 26) as u8`, and
`shown.iter().map(|x| f"{x}").collect()` joined with
`" "`; and the differential's bitmask oracle
(`0..1 << n`, `mask & (1 << i)`), reversed / cyclically
shifted / reflected strings built with
`String.from_utf8(...).unwrap()`, `.skip(1)` for the
suffix, `f"{s}q"` for the appended string, and
`Vec.filled(26, 0)` letter frequencies. No feature
gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `"a"` and `"z"` at `k = 1`, `"az"` at
`k = 1` (the wrap-around pair costs 1), `"an"` at
`k = 1` and `k = 13` (the most expensive pair),
`"ab"` at `k = 1`, `"abc"` at `k = 1` and `k = 2`,
`"abca"` and `"aaaa"` at `k = 1`, `"abcd"` at
`k = 1`, `k = 3` and `k = 6`, `"zyx"` at `k = 1` and
`k = 2`, `"racecar"` at `k = 1`, `"abccbx"` at
`k = 1` and `k = 2`, and `"azby"` at `k = 2` and
`k = 4`, space-joined (`3 6 1 1 2 1 2 2 2 3 4 4 2 3
4 2 3 7 4 5 3 4`); a big case, `n = 200` (the
constraint maximum) with `s[i] = 'a' + (i * 7 + 3) %
26` at `k = 100`, which answers `108`; and 300
random cases from the LCG (`n` in `1..40`, `k` in
`1..40`, letters in `a..z`, drawn in that order,
within the constraints) (`300 random cases:
checksum 715481766`). The checksum folds in each
answer as `check = (check * 131 + got) %
1000000007`.
`longest_palindromic_subsequence_after_at_most_k_operations.py`
mirrors the ★ arm (its rolling layers are lists of
rows where the Kara arm stores each layer flat) and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: enumerate every subsequence
by bitmask, price it as the sum over its mirrored
pairs of the circular alphabet distance (a centre
character is free), and keep the longest
subsequence whose price is at most `k` -- no
interval table, no memo, no frontier. 1000 random
cases from the LCG (`n` in `1..12`, `k` in `1..20`,
letters in `a..m`, so pair costs run up to 12 and
budgets both bind and saturate).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between 1 and `n` |
| P3 | a larger budget never shortens the answer |
| P4 | reversing the string preserves the answer |
| P5 | shifting every letter five steps around the cycle preserves the answer |
| P6 | reflecting the alphabet (`a <-> z`, ...) preserves the answer |
| P7 | at `k = 13 * (n / 2)` the answer is `n` |
| P8 | an all-same-letter string answers `n` at `k = 1` |
| P9 | a single character answers 1 |
| P10 | dropping the first character cannot lengthen the answer |
| P11 | appending a character cannot shorten the answer |
| P12 | the answer is `n` exactly when the whole string's mirrored pair costs sum to at most `k` |
| P13 | the answer reaches 2 exactly when some pair can be made equal within `k` |
| P14 | the answer is at least the most frequent letter's count |
| P15 | the arms agree |

All 18,000 checks pass: `1000 cases: checksum
866771611, 18000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in the
harness.

## Benchmarks

The bench runs the ★ arm on 16 random strings of
`n = 200` (the constraint maximum) from the LCG,
letters in `a..z`, at `k = 100` -- below the
`13 * 100 = 1300` saturation point, so no call takes
the whole-string shortcut and every call sweeps the
full interval-by-length table -- folding each answer
into the checksum. Every implementation prints `16
random cases: checksum 845955183`; that sink was
verified identical across the Kara, C and Python
mirrors, and `bench.sh` checks the compiled Kara
sink against the mirrors before timing. Generation
is inside the timed region for every implementation;
per case the generation loop writes 200 letters
against the table sweep's roughly `n^3 / 6` inner
steps, so generation is negligible beside the
algorithm. The Python mirror stores its rolling
layers as lists of rows where the other mirrors
store each layer flat; the Rust and Go mirrors are
written but untested -- no Rust or Go toolchain on
this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.7 at the start and 1.8 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 76 ms, Rust 82 ms, C 76 ms, Python 2.53 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
