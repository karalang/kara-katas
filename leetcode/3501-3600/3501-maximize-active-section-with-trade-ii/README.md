# 3501. Maximize Active Section with Trade II

Given a binary string `s` of length `n` (`'1'`
active, `'0'` inactive) and queries
`queries[i] = [li, ri]`, for each query
determine the maximum possible number of active
sections in the whole of `s` after at most one
trade on the substring `s[li...ri]`. In a trade,
a contiguous block of `'1'`s surrounded by
`'0'`s is converted to all `'0'`s, and afterward
a contiguous block of `'0'`s surrounded by
`'1'`s is converted to all `'1'`s. For each
query the substring is treated as augmented with
a `'1'` at both ends, `t = '1' + s[li...ri] +
'1'`; the augmented `'1'`s do not contribute to
the final count, and the queries are independent.

```
s = "01",      queries = [[0,1]]                    -> [1]
s = "0100",    queries = [[0,3],[0,2],[1,3],[2,3]]  -> [4,3,1,1]
s = "1000100", queries = [[1,5],[0,6],[0,4]]        -> [6,7,2]
s = "01010",   queries = [[0,3],[1,4],[1,3]]        -> [4,4,2]
```

**Constraints:** `1 <= n == s.length <= 10^5`;
`1 <= queries.length <= 10^5`; `s[i]` is `'0'`
or `'1'`; `0 <= li <= ri < n`. Each arm is
`fn max_active_sections(s: ref String, queries:
ref Vec[Vec[i64]]) -> Vec[i64]` (the solution
arm as `Solution.max_active_sections`; the brute
arm as `max_active_sections_brute`), keeping
LeetCode's own method name
(`maxActiveSectionsAfterTrade`) for the question.

## Approaches

A trade picks a block of `'1'`s between two
blocks of `'0'`s inside the query, turns it to
`'0'`s, then turns the merged `'0'` block to
`'1'`s. The `'1'` block itself ends active
either way, so the net gain over the untouched
string is exactly the two flanking zero-group
lengths, clipped to the query at the edges. Each
answer is therefore the total number of `'1'`s
in `s` plus the best adjacent zero-group pair
sum inside the query, or just the total when
fewer than two zero groups meet the query. The
three arms differ in how they find that best
pair.

| file | mechanism |
|---|---|
| `max_active_sections.kara` ★ | zero groups compressed once with a per-position group index (`gid`), adjacent pair sums in a sparse table; edge groups found in O(1) from `gid`, the two edge pairs scored with clipped lengths, interior pairs by O(1) sparse-table range-max; O(n log n + q) time, O(n log n) space |
| `max_active_sections_solution.kara` | the Solution template's arm: zero groups with starts/ends, edge groups found by binary search over ends/starts (no per-position index), interior pair maximum from an iterative bottom-up segment tree over the pair sums (no sparse table); O((n + q) log n) time, O(n) space |
| `max_active_sections_brute.kara` | no preprocessing: every query rescans its substring, collects the zero-run lengths as clipped by the query edges, and takes the best adjacent pair sum, with the total `'1'` count recounted from scratch; O(n + q · query length) time |
| `differential.kara` | the three arms against a literal trade-simulation oracle (build the augmented array, perform every surrounded-block trade on a copy, count the whole string), eleven more properties |

Idiomatic probing notes. The gap: destructuring
a query pair, the natural spelling
`let [l, r] = q;` for `q: Vec[i64]`, is rejected
with `error[E0222]: refutable pattern in `let`
binding; use `let ... else { ... }`, `if let`,
or `match` for patterns that may not match` --
a `Vec` carries no static length, so the pattern
may not match -- and the arms index `q[0]` /
`q[1]` instead; no silent workaround is hidden
anywhere else. Everything else probed worked as
written: `Vec[Vec[i64]]` queries passed by `ref`
and built from nested literals `[[0, 3], ...]`,
`3.max(5)` / `(7).min(3)`, nested sparse-table
rows as `Vec[Vec[i64]]` with indexed assignment
`st[0][2] = 9` and `lens[lens.len() - 1] += 1`,
`Vec.filled(n, -1)`, `1 << k`, `while` loops,
`t.clone()` for the oracle's trade copies,
`s.chars().rev().collect()` for the reversal
property, `clone()` plus `push` / `push_str` for
the append/prepend properties,
`String.from_utf8(Vec.filled(n, b'1'))` for the
constant strings, string slicing `s[1..4]`, and
an if-expression inside the bench's generation
closure. (The Rust spelling
`.collect::<Vec[String]>()` is also rejected,
`error[E0001]: ... Kāra has no call-site type
arguments ...`, so the harness names the
collection type on the binding, as in 3498.)

All three arms print the same 3 lines: the four
examples above plus `"0"`, `"1"`, `"000"`,
`"111"`, `"010"`, `"00100"` (queries
`[0,4],[1,3],[0,2]`), `"10101"`, `"1001"`,
`"010010"` and `"00100100"` (queries
`[0,7],[2,5]`) (flattened: `1 4 3 1 1 6 7 2 4 4
2 0 1 0 3 3 5 3 1 5 2 5 6 2`); a big case, a
string of length 100000 (the constraint maximum)
with 100 random queries from the LCG (seed
1234567: bits first, then `l`/`r` per query),
which answers `big case: checksum 64462155`; and
1000 random cases from the LCG (seed 3501:
length in `1..=20` drawn first, then the bits,
then the query count in `1..=10`, then `l`/`r`
per query) (`1000 random cases: checksum
538462250`). The checksums fold in each answer
as `check = (check * 131 + got) % 1000000007`.
`max_active_sections.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: for each query it
builds the augmented array `1 + s[l..=r] + 1`,
and for every maximal block of `'1'`s surrounded
by `'0'`s it performs the trade on a copy --
block to `'0'`s, then the merged `'0'` block
around it to `'1'`s -- counting the whole
string as the `'1'`s outside the query plus the
traded substring, the two augmented `'1'`s
excluded. No zero-group pair arithmetic anywhere
in the oracle. 1000 random cases from the LCG
(seed 3501, the same generation as the harness).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle, per answer |
| P2 | bounds: between the untouched `'1'` count and `n` |
| P3 | fewer than two zero runs inside the query means no trade (answer is the untouched count); two or more means a strictly positive gain |
| P4 | widening the query to the whole string never lowers the answer |
| P5 | the full-range answer is the untouched count plus the best adjacent zero-group pair in all of `s`, computed directly |
| P6 | reversal symmetry: mirroring `s` and every query preserves each answer |
| P7 | appending a `'1'` (queries unchanged) adds exactly one |
| P8 | appending a `'0'` outside every query changes nothing |
| P9 | prepending a `'1'` and shifting every query by one adds exactly one |
| P10 | a single-position query admits no trade |
| P11 | all-`'1'` and all-`'0'` strings of length `n` answer `n` and `0` on the full query |
| P12 | the arms agree |

All 69,124 checks pass: `1000 cases: checksum
538462250, 69124 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 50 random cases of
length 10000 with 10000 random queries each,
from the LCG (seed 3501: bits first, then `l`/`r`
per query, stored as flat `l, r` pairs in every
mirror), folding every answer into the checksum
(the per-case checksum is itself folded in).
Every implementation prints `50 random cases:
checksum 762303467`; that sink was verified
identical across the Kara, Rust (including
overflow-checks), C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside
the timed region for every implementation; per
case it draws 10000 bits and 20000 query bounds
and then builds the sparse table and answers
10000 queries, so generation and the algorithm
are comparable shares. The Go mirror is written
but untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.8 falling to 2.6, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 30 ms, Rust 51 ms (53 ms overflow-checks), C 23 ms, Python 2.15 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
