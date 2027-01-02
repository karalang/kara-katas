# 3735. Lexicographically Smallest String After Reverse II

Given a lowercase string `s` of length
`n`, pick an integer `k` with
`1 <= k <= n` and reverse either the
first `k` or the last `k` characters,
exactly once. Return the
lexicographically smallest string
reachable.

```
s = "dcab" -> "acdb"
s = "abba" -> "aabb"
s = "zxy"  -> "xzy"
```

This is a Hard (premium) problem; the
statement, examples and constraints
above were verified by web search
against a published statement mirror
(NeetCode's solution page, read
2027-01-02): reversing the first 3 of
`"dcab"` gives `"acdb"`, reversing the
last 3 of `"abba"` gives `"aabb"`, and
reversing the first 2 of `"zxy"` gives
`"xzy"`. Constraints: `1 <= n <= 10^5`,
`s` lowercase English letters. Each arm
takes `s: ref String` and returns
`String` (star and Python as
`lex_smallest`, Solution as
`Solution.lex_smallest`, brute as
`lex_smallest_brute`). Outside the
constraints the empty string answers
`""`.

The traps are forgetting the operation
is exactly once but `k = 1` changes
nothing, so `s` itself is always
reachable and the answer never exceeds
`s` (an already-smallest `"abcdef"`
stays itself, yet `"zxy"` must still
move to `"xzy"`); forgetting the
whole-string reversal, which is both
the first-`n` and last-`n` case
(`"cba"` answers `"abc"`, and
`"aaabaaa"` answers `"aaaaaab"` because
the full reversal leaves the `'b'` last
while every shorter prefix reversal
leaves it earlier); and building all
`2n` candidates to compare them, which
is `O(n^2)` at `n = 10^5`. With `t` the
reverse of `s`, every candidate is two
substrings -- reversing the first `k`
gives `t[n-k..] + s[k..]`, reversing
the last `k` (writing `p = n - k`)
gives `s[..p] + t[..n-p]` -- so the
work is comparing candidates without
building them.

## Approaches

The star arm scans all `2n` candidates
against the best so far, comparing two
candidates by binary search on their
longest common prefix, where a 64-bit
polynomial rolling hash (base 131,
wrapping `u64`) over `s` and over `t`
hashes any candidate prefix in `O(1)`;
the character at the first difference
is read straight from `s` or `t`, and
only the winning candidate is built.
The Solution arm prunes first: a prefix
reversal starts with `s[k-1]`, so the
optimum starts with the smallest letter
of `s`, and only prefix reversals
ending on that letter -- plus, when
`s[0]` is that letter, every suffix
reversal keeping at least one leading
character -- can win; those candidates
are compared in `O(1)` each through a
suffix array of `s + "#" + t` (doubling
with counting sort) with Kasai LCP and
a sparse table, so it needs no hash and
has no collision risk. The brute arm
transcribes the definition: for every
`k` it builds both reversed strings
character by character and keeps the
smaller under ordinary String
comparison; it is `O(n^2)`, so the
harness keeps it at structured cases,
big cases of length 60 and random cases
of length at most 12. The differential
oracle builds every candidate as a
`Vec[char]` by an index formula and
keeps the smallest under a hand-written
lexicographic comparison -- no rolling
hash, no pruning, no suffix array, no
String comparison.

| file | mechanism |
|---|---|
| `lexicographically_smallest_string_after_reverse_ii.kara` ★ | all 2n candidates as two substrings of s/t, compared by rolling-hash (wrapping u64, base 131) LCP binary search; `O(n log n)` |
| `lexicographically_smallest_string_after_reverse_ii_solution.kara` | smallest-letter candidate pruning, candidates compared via suffix array + Kasai LCP + sparse table over s + "#" + t; `O(n log n)` build, `O(1)` per comparison |
| `lexicographically_smallest_string_after_reverse_ii_brute.kara` | build both reversals for every k, keep the smaller string; `O(n^2)` |
| `differential.kara` | three arms against an index-formula oracle; structured cases, exhaustive strings of length <= 7 over 'a'..'c' and <= 10 over 'a'..'b', 200 big cases, 1000 random cases, length-20000 random (star/Solution), n = 100000/10000 scale cases |

Idiomatic probing notes. A struct
holding `Vec[u64]` prefix hashes and
powers, `wrapping_mul` / `wrapping_add`
/ `wrapping_sub` on `u64`, char codes
via `c as u64 - 96`, a six-tuple segment
descriptor read as `seg.0` .. `seg.5`,
struct `Solution {}` with `impl
Solution`, a struct holding `Vec[i64]`
ranks and a `Vec[Vec[i64]]` sparse table
indexed `st[j][i]`, `Vec.filled`
counting-sort buckets, `rank.clone()`,
`s.chars()` collected into a `Vec[char]`,
`String.new()` with `push`, String
comparison `cand < best`,
`shown.join("|")` and `"b".repeat(99999)`
scale strings were probed with `karac
check` and runs and work as written; the
kata needed no workaround
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in this karac (kara-
wt-kata, checked `--help` 2027-01-02);
the mend loop here is `karac check
--output=json` plus `karac fix` on
copies of the star arm in `/tmp` with
likely user mistakes introduced. Three
mistakes were introduced. (1) Plain
`u64` multiplication for the hash
powers, `pow.push(pow[pow.len() - 1] *
131)` instead of `wrapping_mul(131)`:
this checks clean (`diagnostics: []`),
`karac fix` reports `(no fixable
diagnostics ...)`, and the run dies
with `runtime error: integer overflow`
at that line, with no hint that
`wrapping_mul` is the spelling a
rolling hash wants (fix: fail). Unfiled
actionable gap candidate (no duplicate
found in the unfiled-gaps file or the
3731-3734 ledger rows, checked
2027-01-02): an integer-overflow panic
on `u64` arithmetic should hint at the
`wrapping_*` methods. (2) Python-style
negative indexing for the reversed
copy, `tc.push(sc[-1 - back])`: this
also checks clean, `karac fix` reports
no fixable diagnostics, and the run
dies with `runtime error: index out of
bounds` at that line, with no hint that
Kara indices do not wrap from the end
or that `sc[sc.len() - 1 - back]` is the
spelling (fix: fail). Unfiled
actionable gap candidate (same check):
a literal negative index expression
should be diagnosed at check time,
ideally with a rewrite to the
`len() - 1 - ...` form. (3) Rust-style
iterator reversal, `let tc: Vec[char] =
sc.iter().rev().collect();` in place of
the manual reversed-copy loop: this
checks clean with no diagnostics, runs
byte-identical as written, and `karac
fix` reports no fixable diagnostics --
the spelling is simply accepted. Gaps
filed: none by this kata; duplicate:
none found; unfiled: (1) and (2) above.

All three arms print the same 3 lines:
the structured cases `acdb|aabb|xzy|a|z|
ab|ab|abc|aab|aab|acb|abc|aaabb|aacb|
abnana|acecarr|abcdef|abcdef|aaaaaab|
vwxyz|aazz|azaz|imssissippi|` (joined
by `|` so the empty answer stays
visible), a big case of 200 strings of
length 60 over `'a'..'c'` (LCG seed
3735) (`big case: checksum
215539785`), and 1000 random cases
(length 1..12 over `'a'..'d'`, seed
fresh) (`1000 random cases: checksum
611779097`).
`lexicographically_smallest_string_after_reverse_ii.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer has length n and exactly the letters of s |
| P6 | the answer is at most s and at most reverse(s) |
| P7 | the LeetCode examples and structured cases: "acdb", "aabb", "xzy", "a", "z", "ab", "ab", "abc", "aab", "aab", "acb", "abc", "aaabb", "aacb", "abnana", "acecarr", "abcdef", "abcdef", "aaaaaab", "vwxyz", "aazz", "azaz", "imssissippi", "" |
| P8 | exhaustive strings of length <= 7 over 'a'..'c' |
| P9 | exhaustive strings of length <= 10 over 'a'..'b' |
| P10 | the 200 big cases fold to 215539785 |
| P11-P12 | the 1000 random cases fold to 611779097, star deterministic |
| P13 | a random string of length 20000 over 'a'..'c': star and Solution agree, answer is a permutation of s and at most s |
| P14 | n = 100000 (star): "b"*99999 + "a" answers "a" + "b"*99999 and "a"*100000 answers itself; n = 10000 (Solution): "b"*9999 + "a" answers "a" + "b"*9999; "ba" repeated 5000 times agrees between star and Solution |

All 46,889 checks pass: `1000 cases:
checksum 611779097, 46889 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 cases
generated in the loop, each a string of
length 1000 over `'a'..'z'` from the
LCG seeded 3735 continuing across
cases; generation is inside the timed
region. Every implementation prints
`200 cases: checksum 367250268`,
verified on Kara, Rust (with and
without overflow checks), C and
Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested,
no Go toolchain here.

BENCHTAB

Measured whole-process medians (kara-build.sh lock, KARAC_AUTO_PAR=0, warmup + median of 5, Python median of 3, load ~1.0; relative only, sinks identical kara/rust/rust-overflow/c/python; Go untested, no Go toolchain):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 42 ms |
| Rust (`rustc -O`) | 41 ms |
| Rust (`rustc -O`, overflow-checks) | 21 ms |
| C (`clang -O3`) | 14 ms |
| Go (seq) | untested |
| Python 3 | 4.42 s |
