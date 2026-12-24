# 3458. Select K Disjoint Special Substrings

Given a string `s` of length `n` and an integer `k`,
determine whether it is possible to select `k` disjoint
special substrings. A special substring is a substring
where any character present inside the substring does not
appear outside it in the string, and the substring is not
the entire string `s`. The `k` substrings must be disjoint
(they cannot overlap). Return `true` if it is possible to
select `k` such disjoint special substrings, and `false`
otherwise.

```
s = "abcdbaefab", k = 2   ->  true    ("cd" and "ef")
s = "cdefdc", k = 3       ->  false   (at most "e" and "f")
s = "abeabe", k = 0       ->  true
```

**Constraints:** `2 <= n == s.length <= 5 * 10^4`;
`0 <= k <= 26`; `s` consists only of lowercase English
letters. Each arm is
`fn max_substring_length(s: String, k: i64) -> bool` (the
solution arm as `Solution.max_substring_length`; the brute
arm as `max_substring_length_brute`), keeping LeetCode's
own method name for the question.

## Approaches

| file | mechanism |
|---|---|
| `select_k_disjoint_special_substrings.kara` ★ | candidate intervals plus greedy scheduling: a special substring can be shrunk from either end while the end letter repeats inside it, so some optimal choice starts each substring at a first occurrence; for each letter's first occurrence the right end expands to cover the last occurrence of every letter met (rejecting the start if a met letter first occurs before it), giving the shortest special substring from that start, and sorting the at most 26 candidates by right end and greedily taking each that starts after the last taken end maximises the count |
| `select_k_disjoint_special_substrings_solution.kara` | the Solution template's arm: prefix dynamic programming, `dp[i]` the most disjoint special substrings in the first `i` letters, with transitions only at ends that are some letter's last occurrence from starts that are some letter's first occurrence (the same shrinking argument), each candidate `[j, i)` tested letter by letter against a flat prefix-count table -- a letter present in `[j, i)` must first occur at or after `j` and last occur before `i` -- and the whole string excluded |
| `select_k_disjoint_special_substrings_brute.kara` | every substring, then exhaustive search: for each start the end expands one letter at a time, stopping when a met letter first occurs before the start (that letter then appears outside every longer substring from that start too), recording `[i, j]` when every letter met last occurs at or before `j`; the most disjoint recorded substrings is found by plain take-or-skip recursion over the list, with no greedy or DP shortcut |
| `differential.kara` | the three arms against a literal suffix-DP oracle, nine more properties |

Idiomatic probing notes. Candidates stored as `(right,
left)` tuples so the plain `candidates.sort()` orders by
right end first, destructuring `for (r, i) in candidates`,
the brute arm's recursive `search(iv: ref Vec[(i64, i64)],
...)` (the `ref` mode is declared on the parameter only;
writing it at the call site is rejected with a diagnostic
saying so), the solution arm's flat `(n + 1) * 26`
prefix-count vector indexed `pref[i * 26 + c]`, the big
case's `"abcd".repeat(12499) + "zzzz"`, and the bench's
accumulating `s = s + ...` block builder all work as
written. No feature gap found; nothing here needs a ledger
row.

All three arms print the same 3 lines: the examples above
plus `"cdefdc"` at `k = 2`, `"abcdbaefab"` at `k = 3`
(the singletons `c`, `d`, `e`, `f` are each special, so
this is `true` even though the statement's own selection
uses only two), `"ab"` at `k = 1` and `2`, `"aa"` at
`k = 1` and `0`, `"abc"` at `k = 3`, `"abca"` at `k = 2`
and `3`, `"aaaa"` at `k = 1`, `"ababa"` at `k = 1`,
`"aabbaa"` at `k = 3` and `4` (only the `bb` block is
special -- each `aa` block's letter appears in the other),
and `"zyx"` at `k = 3`
(`true false true true true true true false true true true false false false false false true`);
a big case, `"abcd"` repeated 12499 times plus `"zzzz"`
(50000 letters, the constraint maximum) at `k = 2`, the
whole `"abcd"` stretch and the `"zzzz"` block being the
two disjoint special substrings (`big case: true`); and
2000 random cases from the LCG (2..60 letters over the
first 1..6 letters of the alphabet, `k` in `0..6`)
(`2000 random cases: checksum 666260069`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007` with `got` 1 for
`true` and 0 for `false`.
`select_k_disjoint_special_substrings.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal suffix-DP oracle: `best[i]` is the most disjoint
special substrings in the suffix `s[i..]`, trying every
substring `s[i..j]` and testing it against the statement
as written -- every letter inside it is scanned for in the
part of the string outside it. No first/last tables, no
candidate shrinking, no greedy choice. 1500 random cases
from the same LCG generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the literal suffix-DP oracle |
| P2 | reversing the string preserves the answer |
| P3 | shifting every letter up the alphabet preserves the answer |
| P4 | at `k = 0` every arm answers `true` |
| P5 | at `k = 27` the answer is `false` (disjoint special substrings use disjoint letter sets) |
| P6 | a `true` answer at `k` stays `true` at `k - 1` |
| P7 | doubling the string destroys every special substring, so `s + s` answers `true` exactly at `k = 0` |
| P8 | a constant string answers `true` exactly at `k = 0` |
| P9 | a string of `d` distinct letters answers `true` exactly when `k <= d` |
| P10 | the arms agree |

All 22,500 checks pass: `1500 cases: checksum 78248094,
22500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random block strings from
the LCG (4..8 blocks, each 800..1400 copies of one letter
drawn from `a`..`f`, `k` in `1..4` -- repeated block
letters are what make some blocks special and others not),
folding each case's answer into the checksum. Every
implementation prints
`2000 random cases: checksum 133458338`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation; the candidate expansions scan a large
fraction of each ~6600-letter string, so the scan work and
the block building are the same order of magnitude.

BENCHTAB

Measured by hand under the build lock (1-minute load
average about 1.5 at the start and 0.8 at the end, with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 whole-process runs:
Kara 110 ms, Rust 105 ms (104 ms with overflow checks on),
C 65 ms, and Python 8.8 s (median of 3). The Go mirror is
written but untested -- no Go toolchain on this machine.
