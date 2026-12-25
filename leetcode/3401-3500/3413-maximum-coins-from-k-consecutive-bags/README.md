# 3413. Maximum Coins From K Consecutive Bags

There is a bag at every integer coordinate. You are
given non-overlapping segments `coins[i] = [l, r, c]`,
meaning every bag from `l` to `r` inclusive holds
exactly `c` coins; bags outside every segment hold
none. Return the maximum number of coins in any `k`
consecutive bags.

```
coins = [[8,10,1],[1,3,2],[5,6,4]], k = 4  ->  10
coins = [[1,10,3]], k = 2                   ->  6
```

Picking bags 3, 4, 5, 6 in the first example holds
`2 + 0 + 4 + 4 = 10`.

**Constraints:** `1 <= coins.length <= 10^5`;
`1 <= k <= 10^9`; `1 <= l <= r <= 10^9`;
`1 <= c <= 1000`; the segments are non-overlapping.
Each arm is
`fn maximum_coins(coins: Vec[(i64, i64, i64)], k: i64) -> i64`
(the solution arm as `Solution.maximum_coins`; the
brute arm as `maximum_coins_brute`). The arms also
handle the out-of-constraint empty segment list and
`k <= 0`, returning 0.

The coordinates and `k` are the load-bearing
constraints: the line itself cannot be materialised
in general, so the fast arms work with the segments
alone. Everything is i64 — a window can hold up to
`k * c = 10^12` coins, and a segment total
`(r - l + 1) * c` reaches the same order, far past
i32 (the differential checks the full-range case
`[(1, 10^9, 1000)]`, `k = 10^9` answering `10^12` on
the two fast arms).

## Approaches

| file | mechanism |
|---|---|
| `maximum_coins_from_k_consecutive_bags.kara` ★ | candidate window starts with prefix sums and binary search: an optimal window can be slid until its left edge sits on some segment's start `l` or its right edge sits on some segment's end `r`, so only the starts `l` and `r - k + 1` are scored. Segments sorted by `l`, `pref[i]` the coins in the first `i`; scoring a start is two `partition_point` searches (first `r >= s`, last `l <= s + k - 1`), a prefix difference, and trimming the end segments' parts outside the window. O(n log n) time, O(n) space |
| `maximum_coins_from_k_consecutive_bags_solution.kara` | the Solution template's arm: two-pointer sliding over the sorted segments, once per alignment. Windows starting at `seg[i].l`: a forward-only right pointer `j` and `cur` holding the full total of segments `i..j` ending inside the window, plus segment `j`'s covered part; segment `i` is dropped before the next start. Windows ending at `seg[i].r`: `cur` holds segments `p..=i` in full, `p` advances past segments ending before the window, and segment `p`'s left overhang is trimmed. O(n log n) for the sort, O(n) after it |
| `maximum_coins_from_k_consecutive_bags_brute.kara` | expand every position: materialise the bags from the smallest `l` to the largest `r` (0 in the gaps), pad with `k - 1` empty bags on each side so windows starting before or ending after the segments are scored too, and slide a width-`k` sum over the line. O(span + k) time and space, so the random cases keep the span small |
| `differential.kara` | the three arms against an exhaustive-start oracle (score every start from `lo - k + 1` to `hi` by summing segment overlaps), nine more properties, and the i64 full-range case on the fast arms |

Idiomatic probing notes. Segments are tuples
`(l, r, c)`, and the natural spellings all work:
`seg.sort()` orders the tuples lexicographically,
which is sorting by `l` here; `sort_by(|a, b|
a.0.cmp(b.0))` and `sort_by_key(|seg| seg.0)` also
check (probed), as does sorting the nested
`Vec[Vec[i64]]` spelling of the input. The binary
searches are `ends.partition_point(|r| r < s)` and
`starts.partition_point(|l| l <= e)` with the bound
captured by the closure; `binary_search` returns
`Some(i)` (probed) but `partition_point` is the
direct spelling for a bound. Destructuring
`let (l, r, c) = seg[i]`, projecting with
`seg.iter().map(|s| s.0).collect()`, in-place
`segs.reverse()`, and building the big case with a
block closure `(0..5000).map(|i| { let j = 4999 - i;
... }).collect()` all check as written. The gaps:
there is still no index-built vector constructor —
`Vec.filled_with` does not exist (probed:
`error[E0236]: no associated function 'filled_with'
on type 'Vec'`), so index-built vectors go through
`(0..n).map(...).collect()` (ledger row
B-2026-12-24-12); and there is no
`Vec.reversed()` (probed: `error[E0236]: no method
'reversed' on type 'Vec', did you mean 'reverse'?`),
so reversal is the in-place `reverse()` on a copy
the harness owns (ledger row B-2026-12-24-10).
`windows(2)` exists but its
adaptors need an explicit `.into_iter()` first
(probed); the brute arm's sliding sum is a plain
loop instead. `karac fmt --check` would collapse the
harness's shown-case list and the `window_sum`
signature onto single lines, exactly as it would for
the neighbouring katas; both stay in the pattern's
one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `[]` with `k = 5`, `[(5,5,7)]` with
`k = 1` and `k = 10`, `[(1,3,2),(5,6,4)]` with
`k = 3`, `[(1,2,5),(4,5,5)]` with `k = 4` and
`k = 3`, `[(10,12,3),(1,2,9)]` with `k = 2`,
`[(1,5,1),(7,11,2)]` with `k = 6` and `k = 5`,
`[(3,3,9),(7,8,1)]` with `k = 6`,
`[(1,1,1),(3,3,100),(5,5,1)]` with `k = 3`,
`[(1,10,1),(12,13,50)]` with `k = 3`,
`[(2,4,3),(7,7,5),(10,12,1)]` with `k = 3`,
`[(1,4,2),(6,6,5),(7,7,7),(9,10,1)]` with `k = 5`,
`[(50,60,2)]` with `k = 100`, and
`[(1,3,4),(4,6,4)]` with `k = 6`
(`10 6 0 7 7 8 15 10 18 10 10 11 101 100 9 16 22 24`);
a big case of 5000 segments `[4j + 1, 4j + 2]` with
`c = j % 9 + 1`, handed over in reverse order so the
sort has work to do, with `k = 40` spanning ten
segments (`big case: 108`) — chosen so all three arms
can run it: the brute arm expands the 20000-position
span; and 2000 random cases from the LCG (1..8
segments built left to right, length 1..6, `c` 1..9,
gap 0..4, then reversed so the input is unsorted,
`k` in 1..14, small enough for the brute arm to
expand) (`2000 random cases: checksum 191543603`).
The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`maximum_coins_from_k_consecutive_bags.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and an exhaustive-start oracle: every window start
from `lo - k + 1` to `hi` is scored by summing each
segment's overlap with the window directly. No arm
scores every start: the star scores only the `2n`
aligned starts by prefix sums and binary search, the
solution arm slides two pointers over the segments,
and the brute expands positions and slides a sum
over bags. 1500 random cases from the LCG (1..6
segments, length 1..5, `c` 1..9, gap 0..3, reversed,
`k` in 1..12), plus the i64 full-range case
`[(1, 10^9, 1000)]`, `k = 10^9` on the two fast arms
before the loop.

| | property |
|---|---|
| P1 | the three arms equal the exhaustive-start oracle |
| P2 | bounds: at least the best single-segment window, at most the total coins and `k * max_c` |
| P3 | translation invariance: shifting every segment by 100 changes nothing |
| P4 | input order does not matter (reversed segments) |
| P5 | scaling every `c` by 3 scales the answer by 3 |
| P6 | `k = 1` answers the largest `c` |
| P7 | a window wider than the span answers the total coins |
| P8 | widening `k` by one never hurts and gains at most `max_c` |
| P9 | a far-away segment is its own island: the answer is the better of the old one and its best internal window |
| P10 | splitting every segment into single-bag segments changes nothing |
| P11 | the arms agree |

All 21,002 checks pass: `1500 cases: checksum
847117771, 21002 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10 queries from the LCG,
each of 100000 segments (the constraint maximum)
built left to right with length 1..1000, `c` 1..1000
and gap 0..999, then reversed so the sort has work
to do, with `k = 1000000`, folding each answer into
the checksum. Every implementation prints
`10 queries: checksum 310672741`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.4 at the start and 1.2 at the end, so the
medians are soft), one warmup run then medians of 5
runs: Kara 292 ms, Rust 239 ms, C 497 ms, and Python
5.06 s (median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
