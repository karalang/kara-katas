# 3579. Minimum Steps to Convert String With Operations

You are given two strings `word1` and
`word2` of equal length. Partition
`word1` into contiguous substrings. For
each substring, you may replace a
character with any lowercase letter,
swap any two characters, or reverse the
whole substring, each costing one
operation, and each index may be used
at most once per operation type within
its substring (so a substring is
reversed at most once, since reversing
touches every index). Return the
minimum total number of operations to
make `word1` equal to `word2`.

```
word1 = "abcdf", word2 = "dacbe" -> 4
word1 = "abceded", word2 = "baecfef" -> 4
word1 = "abcdef", word2 = "fedabc" -> 2
```

In the first example the mismatches are
`a/d`, `b/a`, `d/b`, and `f/e`, with no
complementary pair among them, so four
replacements are needed and suffice. In
the second, one segment does it in four:
swap the `a`/`b` pair, swap the `c`/`e`
pair, and replace each `d` with `f`. In
the third, reversing the whole string
gives `fedcba`, and one swap of the `c`
and `a` gives `fedabc`: two operations.
Why nothing cheaper works in general is
the segment-cost argument below.

**Constraints:** `1 <= n <= 100`, both
words lowercase English letters. Each
arm is `fn min_operations(word1: ref
String, word2: ref String) -> i64` (the
solution arm as
`Solution.min_operations`; the brute arm
as `min_operations_brute`).

## Approaches

Fix one segment and decide the reverse
first: a swap or replace done before
reversing mirrors to the same operation
after reversing, so no order is lost.
The segment is then a string `cur`
against the target segment. A mismatch
of type `(a, b)` -- `cur` has `a`, the
target wants `b` -- paired with a
mismatch of type `(b, a)` is fixed by
one swap of the two positions. No swap
fixes more: a swap removes at most two
mismatches, and removing two needs
exactly such a complementary pair,
while a swap removing one mismatch
costs the same as replacing it. So a
segment costs mismatches minus the
number of complementary pairs, plus `1`
if reversed, whichever orientation is
cheaper, with the unpaired mismatches
replaced one by one. The arms differ in
how they search partitions and count
those pairs; the brute arm and the
differential oracle use no pair counting
at all.

| file | mechanism |
|---|---|
| `min_operations.kara` ★ | bottom-up partition DP: `dp[l]` is the answer for the first `l` characters, the segment end `r` expands from each `l` maintaining the normal orientation's mismatches and complementary pairs incrementally with a waiting table of unpaired mismatch types (a new `(a, b)` cancels a waiting `(b, a)`), the mirrored orientation is rescanned for the optional reverse plus `1` with an early stop once its partial cost cannot win, and `dp[r]` is relaxed; `O(n^3)` time |
| `min_operations_solution.kara` | the Solution template's arm: memoized recursion over the first unconverted position trying every segment end, each segment costed from scratch in both orientations by counting every mismatch type in a full 26x26 table and summing `min(count[a][b], count[b][a])` over `a < b`; only touched table cells are reset; no bottom-up table, no incremental expansion, no waiting counts; `O(n^3)` time |
| `min_operations_brute.kara` | the statement literally: every subset of the `n - 1` gaps is enumerated as a bitmask (a set bit is a cut), and each segment's cost is exhaustive search over the operation choices -- reverse or not, then every set of disjoint swaps as a matching on the segment's positions, after which still-mismatching positions are replaced; segment costs are computed once and reused across partitions; no DP table, no pair counting; exponential, small inputs only |
| `differential.kara` | the three arms against an independent oracle (recursion on the first segment, each segment costed by a memoized subset recursion over resolved positions: the first unresolved position is settled alone or swapped with a later one, paying for endpoints still mismatching after the swap, in both orientations; no mismatch types counted, no partition subsets enumerated), eighteen properties in all, and an exhaustive sweep of every pair of length-4 strings over `"abc"` plus the structured harness cases |

Idiomatic probing notes. The natural
string spellings mostly work as written:
`ref String` parameters, `s.len()`,
`s.chars()`, `c as i64 - 97` for letter
codes, `String.new()` with
`push(char.try_from(97 + v).unwrap())`
to build words, `s.chars().rev()
.collect()` for a reversed word, string
equality and `clone`, and
`Vec[(String, String)]` case lists with
tuple access all probed working. Two
natural spellings do not work. Indexing
a string, `s[0]`, fails with
`error[E0268]: String does not support
indexing with []`, whose help offers
`s.char_at(i)` (an `Option[char]`, and
`O(n)` per access) or `s.bytes()[i]`;
the arms instead convert each word once
through `chars()` into a `Vec[i64]` of
letter codes and index that. And an
empty-table literal, `let v: Vec[i64] =
[0; 676];`, fails with `error[E0200]: a
'[v; n]' literal builds an 'Array', not
a 'Vec'`, pointing at `Vec.filled(676,
0)` -- the form used for the mismatch
tables, whose touched cells are reset
and cleared with `Vec.clear`, also
probed working. `s.reversed()` fails
with `error[E0236]: no method 'reversed'
on type 'String'`; the differential
uses the `chars().rev().collect()`
spelling above. Recursion carrying
`mut ref` memo and table arguments,
associated calls such as
`Solution.segment_cost`, the range
spelling `l + 1..n + 1`, and the bit
operations in the brute arm and oracle
all worked as written. No silent
workarounds were needed.

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (`4`, `4`, `2`)
plus extras, in order: `"a"/"a"`
(already equal); `"a"/"b"` (one
replace); `"ab"/"ba"` (one swap, or the
reverse); `"ab"/"cd"` (no complementary
pair, two replaces); `"aa"/"bb"`
(swapping or reversing equal letters
gains nothing); `"abc"/"cba"` (the
reverse alone); `"abc"/"bca"` (reverse,
then a complementary swap);
`"abcd"/"dcba"` (the reverse alone);
`"abcd"/"badc"` (two disjoint swaps,
beating reverse-plus-swaps);
`"aaaa"/"bbbb"` (every position
replaced); `"abcabc"/"cbacba"` (the
whole reverse); `"ab"/"aa"` and
`"ba"/"aa"` (one mismatch each);
`"abc"/"acb"` (one swap);
`"azby"/"ybza"` (the reverse alone, at
the alphabet's ends);
`"abcdef"/"cbafed"` (partitioning into
two reversed halves beats any single
segment); `"zyx"/"xyz"` (the reverse
alone); `"aab"/"baa"` (one swap of the
ends, or the reverse); and
`"abcd"/"abce"` (one replace): `4 4 2 0
1 1 2 2 1 2 1 2 4 1 1 1 1 1 2 1 1 1`; a
big case folding the answer for every
pair of length-4 strings over `"abc"`
(81 by 81 pairs) and every pair of
length-5 strings over `"ab"` (32 by 32
pairs), strings built from
base-alphabet digits, least significant
digit first (`big case: checksum
930646770`); and 1000 random cases from
the LCG (seed `3579`: length uniform in
`1..7`, an alphabet size in `{2, 3, 5,
26}` over a random base letter, both
words drawn from that alphabet, small
enough for the brute arm's matching
enumeration) (`1000 random cases:
checksum 697060812`). Every checksum
folds each answer as `check = (check *
131 + got % 1000000007) % 1000000007`.
`min_operations.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with the
star or Solution arms and no table with
either: it recurses on the first segment
instead of relaxing `dp` over starts or
memoizing over positions, and a
segment's cost is a memoized subset
recursion over the set of resolved
positions -- the first unresolved
position is either settled alone
(replaced if it mismatches) or swapped
with a later unresolved position, paying
for whichever of the two endpoints still
mismatches after the swap -- tried in
both orientations, the reversed one for
one extra operation. No mismatch types
are counted and no partition subsets are
enumerated. Cases are 1000 random cases
from the LCG (seed `3579`, the same
generation as the harness), plus an
exhaustive sweep of every pair of
length-4 strings over `"abc"`, the
structured harness cases, and closed
forms for singletons, pairs, and long
structured words, each checked on all
three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `4`, `4`, and `2`, on the star arm |
| P6 | bounds: the answer is at least `0` and at most the number of mismatching positions (replacing every mismatching singleton always works) |
| P7 | swapping `word1` and `word2` preserves the answer |
| P8 | reversing both words preserves the answer |
| P9 | relabeling every letter by the same shift (`+7` modulo 26) preserves the answer |
| P10 | a word against itself answers `0` |
| P11 | all-`a` against all-`b` answers `n` for `n` in `{1, 2, 5, 100}`; a length-100 alphabet cycle against itself answers `0` and against its reverse answers `1`; the alphabet against its reverse answers `1` |
| P12 | concatenating the case with itself at most doubles the answer (partition at the join) |
| P13 | appending the same letter to both words never raises the answer (a free singleton segment) and lowers it by at most one |
| P14 | no arm mutates the caller's words |
| P15 | each generated case is in the valid domain: equal lengths in `1..7`, letters in `a..z` |
| P16 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P17 | every pair of length-4 strings over `"abc"`, plus the structured cases, all arms against the oracle |
| P18 | singletons over `{a, b, z}` answer `0` or `1` by equality; every length-2 pair over `"abc"` matches its closed form (`0` if equal, `1` if one mismatch or the pair is a swap/reverse of itself, else `2`) |

All 32,850 checks pass: `1000 cases:
checksum 697060812, 32850 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 40 cases of
`n = 100` (the constraint ceiling)
generated in the loop from the LCG (seed
`3579`, continuing across cases): each
word is 100 letters drawn uniform over
`a-z`, `word1` first, then `word2`.
Generation is inside the timed region
for every implementation. The sink folds
every answer as `check = (check * 131 +
got % 1000000007) % 1000000007`. Every
implementation prints `40 cases:
checksum 960661885`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`) and
the Python mirror. The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.4-1.7, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 55 ms, Rust 54 ms (65 ms overflow-
checks), C 41 ms, Python 2723 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
