# 3414. Maximum Score of Non-overlapping Intervals

You are given intervals `intervals[i] = [l, r, weight]`,
starting at `l`, ending at `r`, with that weight. Choose
up to four pairwise non-overlapping intervals of maximum
total weight, and return their indices as the
lexicographically smallest such array. Two intervals are
non-overlapping only when they share no point: with both
ends inclusive, one must end strictly before the other
starts (`r1 < l2`), so intervals touching at an endpoint
overlap.

```
intervals = [[1,3,2],[4,5,2],[1,5,5],[6,9,3],[6,7,1],[8,9,1]]  ->  [2, 3]
intervals = [[5,8,1],[6,7,7],[4,7,3],[9,10,6],[7,8,2],[11,14,3],[3,5,5]]  ->  [1, 3, 5, 6]
```

The first takes weights `5 + 3 = 8`; the second
`7 + 6 + 3 + 5 = 21`, the indices sorted ascending even
though the intervals are not in positional order.

**Constraints:** `1 <= intervals.length <= 5 * 10^4`;
`1 <= l <= r <= 10^9`; `1 <= weight <= 10^9`. Each arm is
`fn maximum_weight(intervals: Vec[(i64, i64, i64)]) -> Vec[i64]`
(the solution arm as `Solution.maximum_weight`; the brute
arm as `maximum_weight_brute`). The arms also handle the
out-of-constraint empty list, returning `[]`.

The lexicographic tie-break is the load-bearing detail,
and it shapes the DP states: both fast arms store, for
*exactly* `k = 0..4` picks, the best score and the
lexicographically smallest sorted index list achieving
it, and only compare across `k` at the very end. Exactly
`k` matters because inserting the current interval's
index into a sub-list preserves the sub-lists'
lexicographic order when they have the same length,
whereas with at-most-`k` states a sub-list that is a
proper prefix of another wins locally (`[1] < [1, 2]`)
and can lose once a large index is inserted into both
(`[1, 5] > [1, 2, 5]`). Everything is i64 — four weights
of `10^9` sum to `4 * 10^9`, past i32 (the differential
checks that case on the fast arms). Infeasible exactly-`k`
states carry score `-1`, safe because weights are at
least 1, so no feasible score is negative.

## Approaches

| file | mechanism |
|---|---|
| `maximum_score_of_non_overlapping_intervals.kara` ★ | sort by start, suffix DP with a binary-searched jump: intervals tagged with their original index and sorted by `(l, r, index)`; `dp[i][k]` is the best (score, index list) using exactly `k` intervals from the suffix at `i`, transitioning by skipping interval `i` or taking it and jumping to the first interval starting after `r_i` (`partition_point` on the starts), its index inserted into the sub-list in sorted position. The answer is the best `dp[0][k]` over `k = 0..4`, score first, then lexicographic, so a shorter list wins a tie it prefixes. O(n log n) time, O(n) space |
| `maximum_score_of_non_overlapping_intervals_solution.kara` | the Solution template's arm: sort by end, the classic weighted-interval-scheduling DP over prefixes. Intervals tagged and sorted by `(r, l, index)`; `dp[i][k]` is the best using exactly `k` of the first `i`, transitioning by skipping interval `i - 1` or taking it on top of the best `k - 1` among its predecessors — the intervals ending strictly before it starts, counted by `partition_point` on the ends. Same exactly-`k` states and final comparison. O(n log n) time, O(n) space |
| `maximum_score_of_non_overlapping_intervals_brute.kara` | enumerate every subset of up to four intervals by nested loops over increasing original indices, so each candidate list is already sorted; a subset is scored only when every pair is non-overlapping, and a branch whose pair overlaps is not extended. Best kept by score, then lexicographic. O(n^4) subsets, so the random cases keep `n <= 12` and the big case `n = 120` |
| `differential.kara` | the three arms against a bitmask oracle (walk all `2^n` subsets, keep the valid ones of size at most four), ten more properties, and the i64 full-weight case on the fast arms |

Idiomatic probing notes. Intervals are tuples
`(l, r, weight)`, tagged by
`intervals.iter().enumerate().map(|(i, s)| (s.0, s.1, i, s.2)).collect()`,
and the natural spellings all work: `seg.sort()` orders
the 4-tuples lexicographically, which is sorting by `l`
then `r` then index for the star arm and by `r` then `l`
then index for the solution arm; `sort_by_key(|s| (s.1, s.0))`
with a tuple key and `sort_by(|a, b| a.0.cmp(b.0))` also
check (probed). The jumps are
`starts.partition_point(|s| s <= r)` and
`ends.partition_point(|e| e < l)` with the bound captured
by the closure; `binary_search` returns `Some(i)`/`None`
(probed) but `partition_point` is the direct spelling for
a bound. The lexicographic tie-break is spelled directly
on the lists: `cand_pick < best_pick` compares `Vec[i64]`
lexicographically, prefix shorter, exactly the problem's
order (probed: `[1, 3] < [1, 3, 5]` is true), as do
`a.cmp(b) == Ordering.Less` and `cands.iter().min()`.
Inserting an index into a sorted list is
`out.insert(out.partition_point(|y| y < x), x)`;
`(0..n).rev()` walks the suffix DP backwards;
`Vec.filled((n + 1) * 5, Vec.new())` builds the flat
state table without aliasing the rows (probed: pushing
into one row leaves the others empty); and an answer
list prints as `[2, 3]` under `f"{v}"`, which is the
shown-case encoding, joined with spaces. The gaps:
there is still no index-built vector constructor —
`Vec.filled_with` does not exist (probed:
`error[E0236]: no associated function 'filled_with' on type 'Vec'`),
so index-built vectors go through
`(0..n).map(...).collect()` (ledger row
B-2026-12-24-12); a list has no `min` method
of its own (probed: `error[E0236]: no method 'min' on a collection: 'min' is an iterator method, so write '.iter().min()'` —
with backticks around the quoted parts in the actual
diagnostic); the Rust turbofish spelling for a chained
collect is rejected (probed: `error[E0001]: '::<..>' after a method name is Rust's turbofish; Kāra has no call-site type arguments`),
so the harness binds `parts: Vec[String]` first and joins
that; `Ordering` has no `Display` (probed:
`error[E0232]: type 'Ordering' does not implement Display; cannot interpolate in f-string`),
so a `cmp` result is compared, not printed; and the
brute arm's `consider` helper must take its candidate by
value, `cand: own Vec[i64]`, because a bare parameter
borrows (probed: `error[E0200]: cannot give away parameter 'cand': a bare parameter borrows (core-semantics §4.1), and an owned 'Vec[i64]' is wanted here`).
`karac fmt --check` would collapse the harness's
shown-case list onto one line, drop the parentheses in
`cand > best or (cand == best and cand_pick < best_pick)`,
and join the `enumerate().map(...)` chain, exactly as it
would for the neighbouring katas; all stay in the
pattern's readable shape.

All three arms print the same 3 lines: the examples
above plus `[]`, `[(5,5,7)]`,
`[(1,3,5),(3,5,5),(4,6,5)]` (touching at 3 overlaps, so
`[0, 2]`), `[(1,3,5),(4,6,5)]`,
`[(1,10,5),(2,3,5),(4,5,5)]`,
`[(1,2,5),(1,2,5),(3,4,5)]` (lexicographic tie),
`[(1,100,100),(1,2,1),(3,4,1),(5,6,1),(7,8,1)]` (one
heavy interval beats four light ones),
six disjoint points of weights 1..6 (the four-cap),
`[(1,4,10),(1,2,5),(3,4,5)]` and its mirror
`[(1,2,5),(3,4,5),(1,4,10)]` (a size tie broken
lexicographically both ways),
`[(1,10,3),(2,9,7),(3,8,7)]`,
`[(10,11,5),(1,2,5),(5,6,5)]`,
`[(1,3,4),(2,5,6),(4,6,4)]` (greedy by weight fails),
five disjoint intervals of weight `10^9`,
`[(1,100,50),(2,3,20),(4,5,20),(6,7,20)]`,
three identical intervals, a chain overlapping its
neighbours, and `[(2,2,1),(1,1,100),(3,3,1),(4,4,1),(5,5,1)]`
(`[2, 3] [1, 3, 5, 6] [] [0] [0, 2] [0, 1] [1, 2] [0, 2] [0] [2, 3, 4, 5] [0] [0, 1] [1] [0, 1, 2] [0, 2] [0, 1, 2, 3] [1, 2, 3] [0] [0, 2] [0, 1, 2, 3]`);
a big case of 120 intervals `[3j + 1, 3j + 7]` with
weight `(37j mod 89) + 1`, handed over in reverse order
so the sort has work to do, each interval overlapping
its next two neighbours so picks space at least three
apart (`big case: [6, 18, 95, 107]`) — sized so all
three arms can run it: the brute arm enumerates its
`C(120, 4) ~ 8.2M` four-subsets; and 2000 random cases
from the LCG (1..12 intervals, `l` in 1..12, length
0..6, weight 1..9, so overlaps and score ties are both
common) (`2000 random cases: checksum 478354505`). The
checksum folds each answer list in as
`check = (check * 131 + len + 1) % 1000000007`, then
`check = (check * 131 + index + 1) % 1000000007` per
index. `maximum_score_of_non_overlapping_intervals.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
bitmask oracle: every subset is walked by mask, the ones
with at most four intervals, pairwise non-overlapping,
are scored, and the best by score then lexicographic
list wins. No arm enumerates masks: the star jumps over
suffixes of the start order, the solution arm over
prefixes of the end order, and the brute nests loops
over increasing indices. 1500 random cases from the LCG
(1..10 intervals, `l` in 1..10, length 0..5, weight
1..6), plus the i64 case of five disjoint intervals of
weight `10^9` on the two fast arms before the loop.

| | property |
|---|---|
| P1 | the three arms equal the bitmask oracle |
| P2 | the answer is valid: at most four indices, strictly increasing, in range, pairwise non-overlapping |
| P3 | bounds: at least the heaviest single interval, at most the four heaviest weights |
| P4 | translation invariance: shifting every interval by 1000 changes nothing |
| P5 | scaling every weight by 3 changes nothing |
| P6 | relabelling preserves the score (reversed input order; the lexicographic winner may change) |
| P7 | a far-away interval heavier than everything is taken, leaving a choice of up to three from the originals |
| P8 | raising interval 0's weight by 100 raises the maximum score by at most 100, exactly 100 when it was already chosen |
| P9 | dropping the last interval never helps |
| P10 | duplicating every interval preserves the maximum score |
| P11 | the arms agree |

All 24,858 checks pass: `1500 cases: checksum
232599489, 24858 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 6 queries from the LCG, each
of 50000 intervals (the constraint maximum) whose starts
advance 1..1000 at a time, with length 1..100000 — so
each interval overlaps roughly its next two hundred
neighbours — and weight 1..1000000, then reversed so the
sort has work to do, folding each answer list into the
checksum. Every implementation prints
`6 queries: checksum 315332185`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation. The Go mirror is written but untested —
no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load average about 1.1-1.5, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 216 ms, Rust 284 ms, C 113 ms, Python 2.54 s. The Go mirror is written but untested -- no Go toolchain on this machine.
