# 3480. Maximize Subarrays After Removing One Conflicting Pair

You are given an integer `n`, which represents an
array `nums` containing the numbers from `1` to `n`
in order. Additionally, you are given a 2D array
`conflictingPairs`, where each element is a pair of
distinct numbers from `nums`. Remove exactly one
pair, then count the non-empty subarrays of `nums`
that do not contain both elements of any remaining
conflicting pair. Return the maximum count over the
choice of removed pair.

```
n = 4, conflictingPairs = [[2,3],[1,4]]          ->  9
n = 5, conflictingPairs = [[1,2],[2,5],[3,5]]    ->  12
```

**Constraints:** `2 <= n <= 10^5`;
`1 <= conflictingPairs.length <= 2 * n`; each pair
holds two distinct values in `1..n`. Each arm is
`fn max_subarrays(n: i64, conflicting_pairs:
Vec[Vec[i64]]) -> i64` (the solution arm as
`Solution.max_subarrays`; the brute arm as
`max_subarrays_brute`), keeping LeetCode's own
method name (`maxSubarrays`) for the question. The
answer can reach `n * (n + 1) / 2`, so it is an
`i64` throughout.

## Approaches

Normalise every pair to `a < b`. For a fixed left
end `l`, a subarray `[l, r]` is valid exactly when
`r` stays below the smallest `b` among pairs with
`a >= l`, so the count starting at `l` is
`min(b1, n + 1) - l` for that smallest `b1`. Removing
the pair that supplies `b1` -- and only that pair --
lifts the limit to the second-smallest `b2`, gaining
`min(b2, n + 1) - min(b1, n + 1)` at this `l` (zero
when another pair ties `b1`). Crediting each `l`'s
gain to the binding pair, the answer is the
all-pairs base count plus the largest credit.

| file | mechanism |
|---|---|
| `maximize_subarrays_after_removing_one_conflicting_pair.kara` ★ | one right-to-left sweep: bucket the normalised pairs by `a` as `(b, id)` tuples, insert the pairs starting at `l` as `l` descends while maintaining the smallest and second-smallest `b` and the id supplying the smallest, add `min(b1, n + 1) - l` to the base and credit `min(b2, n + 1) - min(b1, n + 1)` to that id in the same pass; answer is base plus `credit.iter().max()`; O(n + m) |
| `maximize_subarrays_after_removing_one_conflicting_pair_solution.kara` | the Solution template's arm, the same smallest/second-smallest sweep split in two: a first pass materialises three suffix tables indexed by `l` (smallest `b`, second-smallest `b`, owning pair id), and a separate forward pass reads the tables back to sum the base count and the per-pair credits; O(n + m) time and space, tables included |
| `maximize_subarrays_after_removing_one_conflicting_pair_brute.kara` | no buckets, no credits, no state carried between left ends: try removing each pair in turn, and for each left end `l` scan every remaining pair to find the smallest `b` among those with `a >= l`, counting `limit - l` subarrays starting at `l`; the largest total over all removals wins; O(m^2 * n) |
| `differential.kara` | the three arms against a literal oracle that enumerates every subarray and tests every remaining pair for both elements inside it, twelve more properties |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report beyond two
ownership corrections in the differential, both
fixed by rebuilding the pair elementwise
(`[pairs[0][0], pairs[0][1]]`) instead of moving
`pairs[0]` out of the collection: buckets of tuples
(`Vec[Vec[(i64, i64)]]` built by pushing `[]`,
`buckets[x.min(y)].push((x.max(y), id))`, destructured
back out with `for (b, id) in buckets[l].iter()`),
the descending range `(1..n + 1).rev()`,
`Vec.filled(m, 0)` credit and suffix tables indexed
and accumulated in place (`credit[id1] += ...`),
`credit.iter().max().unwrap_or(0)`,
`pairs.iter().rev().cloned().collect()` and
`pairs.iter().cloned().collect()` for the reversed
and duplicated pair lists, and the harness's
`shown.iter().map(|x| f"{x}").collect()` joined with
`" "`. No feature gap found; nothing here needs a
ledger row.

All three arms print the same 3 lines: the examples
above plus `[1,2]` and the reversed `[2,1]` at
`n = 2` (removing the only pair leaves all 3
subarrays), `[1,2]`, `[1,3]` and `[2,3]` alone at
`n = 3`, `[[1,2],[3,4]]` and the nested
`[[1,4],[2,3]]` at `n = 4`, the duplicated
`[[1,2],[1,2]]` (one copy always survives),
`[[1,3],[2,3]]` sharing an endpoint, `[1,5]` alone
at `n = 5`, the adjacent chain at `n = 5`, the
nested `[[1,6],[2,5],[3,4]]` and a duplicated
innermost pair beside `[1,6]` at `n = 6`, five
nested pairs at `n = 10`, three pairs sharing the
right end `7` (listed both ways) at `n = 7`, a
single middle pair `[4,5]` at `n = 8`, and
`[[1,2],[1,3],[1,4],[1,5]]` sharing the left end,
space-joined (`9 12 3 3 6 6 6 7 9 7 8 15 6 17 12
39 26 26 36 30`); a big case, `n = 600` with 300
formula pairs `a = 1 + (i * 197) % 600`,
`b = 1 + (i * 389 + 17) % 600` (nudged off `a` when
they collide), sized so the brute arm's
removal-by-removal scan still finishes while the
star and solution arms are linear at the
`n = 10^5` constraint maximum, which answers
`17506`; and 2000 random cases from the LCG
(`n` in `2..20`, `m` in `1..2n` pairs, each pair two
distinct values in `1..n` -- `a` drawn first, then
`b` in `1..n-1` shifted past `a` -- drawn in that
order, within the constraints) (`2000 random cases:
checksum 30330139`). The checksum folds in each
answer as `check = (check * 131 + got) %
1000000007`.
`maximize_subarrays_after_removing_one_conflicting_pair.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: for each choice of removed
pair, enumerate every non-empty subarray `[l, r]`
and test every remaining pair for both of its
elements lying inside it, exactly as the statement
reads -- no normalisation, no per-left-end limit, no
credits -- and keep the best count. 1500 random
cases from the LCG (`n` in `2..10`, `m` in `1..2n`
pairs drawn as in the harness, so duplicate pairs,
tied smallest ends and shared endpoints are all
common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer never exceeds `n * (n + 1) / 2` |
| P3 | removing a pair never hurts: the answer is at least the literal count with nothing removed |
| P4 | the answer is at least `n` (every singleton is valid) |
| P5 | some single removal achieves the answer, recomputed removal by removal |
| P6 | mirroring every position `x` to `n + 1 - x` preserves the answer |
| P7 | reversing the order the pairs are listed in preserves the answer |
| P8 | duplicating the first pair cannot raise the answer |
| P9 | a single pair alone answers `n * (n + 1) / 2` |
| P10 | the adjacent chain `(1,2), (2,3), ...` answers `n + 1` |
| P11 | the answer beats removing the first or the last pair specifically |
| P12 | one pair answers the full count; two or more answer at most one less (the whole array never counts) |
| P13 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum
686240590, 24000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 50 random instances of
`n = 30000` with `m = 60000 = 2n` pairs from the LCG
(each pair two distinct values in `1..n`: `a` drawn
first, then `b` in `1..n-1` shifted past `a`),
folding each answer into the checksum. Every
implementation prints `50 random cases: checksum
790402746`; that sink was verified identical across
the Rust, C and Python mirrors, and `bench.sh`
checks the compiled Kara sink against the mirrors
before timing. Generation is inside the timed region
for every implementation; per case it builds 60,000
two-element pair vectors (flat static arrays in the
C mirror, where the other mirrors allocate a vector
per pair and per bucket), so generation and the
linear sweep are the same order of magnitude. The Go
mirror is written but untested -- no Go toolchain on
this machine.

BENCHTAB

Measured by hand under the build lock (load about 1.6 at the start and 1.1 at the end, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 306 ms, Rust 329 ms (327 ms overflow-checks), C 94 ms, Python 8.03 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
