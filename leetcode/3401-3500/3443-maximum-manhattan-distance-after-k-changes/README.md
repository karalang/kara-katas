# 3443. Maximum Manhattan Distance After K Changes

You are given a string `s` of steps `N`, `S`, `E`
and `W` taken from the origin, and an integer
`k`. You may change at most `k` characters of `s`
to any direction. Return the maximum Manhattan
distance from the origin achievable at any time
while walking the changed string -- that is, over
all prefixes, not just at the end.

```
s = "NWSE",   k = 1 -> 3
s = "NSWWEW", k = 3 -> 6
```

In the first example changing the `S` to `N`
gives `NWNE`, whose prefixes reach distance 3.
In the second, changing the `N`, `S` and `E` to
`W` gives `WWWWWW`, distance 6 at the end.

**Constraints:** `1 <= s.length <= 10^5`;
`s` consists only of `N`, `S`, `E` and `W`;
`0 <= k <= s.length`. Each arm is
`fn maximum_manhattan_distance_after_k_changes(
s: String, k: i64) -> i64` (the solution arm as
`Solution.maximum_manhattan_distance_after_k_changes`;
the brute arm as
`maximum_manhattan_distance_after_k_changes_brute`).
The empty string (outside the constraints) is
still answered sensibly on all three arms: no
steps, distance 0.

The key observation is that a prefix can be
scored on its own: all `k` changes may be spent
inside the prefix, since later steps do not
affect the distance at that time. For a prefix
with counts `N`, `S`, `E`, `W` the unchanged
distance is `|N - S| + |E - W|`. A step in the
minority direction of its axis (an `S` when
`N >= S`, say), changed to the majority
direction, raises the distance by exactly 2, and
no single change can raise it by more, so with
`minorities = min(N, S) + min(E, W)` the best
distance at that prefix is
`dist + 2 * min(k, minorities)`. The answer is
the maximum of that over all prefixes. The three
arms are three ways of getting there: score
prefixes from their counts, project the walk
onto the four diagonals, or literally try every
set of changes.

## Approaches

| file | mechanism |
|---|---|
| `maximum_manhattan_distance_after_k_changes.kara` ★ | prefix counts: one pass maintains the four counts `N`/`S`/`E`/`W` and scores every prefix as `dist + 2 * min(k, minorities)` with `dist = \|N - S\| + \|E - W\|` and `minorities = min(N, S) + min(E, W)`. `O(n)` time, `O(1)` extra space |
| `maximum_manhattan_distance_after_k_changes_solution.kara` | the Solution template's arm: four diagonal quadrant greedy passes. For signs `(sx, sy)`, a step towards that quadrant contributes `+1` to the projection and a step away `-1`; changing an away step to a towards step raises the projection by exactly 2, so each prefix scores `score + 2 * min(k, bad)` with `bad` the away steps. A projection never overstates the Manhattan distance, and the quadrant matching the signs of the prefix's displacement has `score = dist` and `bad = minorities`, so it attains the optimum. `O(n)` time, `O(1)` extra space |
| `maximum_manhattan_distance_after_k_changes_brute.kara` | literal recursion over the positions: at each position try keeping the step and changing it to each other direction (the loop over all four directions charges 0 for the original, 1 for a change), prune branches spending more than `k` changes, and record the distance at every node, which is the distance at that prefix time. Every string reachable with at most `k` changes is walked. `sum_{i <= k} C(n, i) * 3^i` leaves, so small `n` (or small `k`) only |
| `differential.kara` | the three arms against a literal subset oracle (below), nine more properties, and fixed example / single / empty / cancelling / closed-loop cases |

Idiomatic probing notes. `s.bytes()` is a
`Slice[u8]`, not a `Vec[u8]`: passing it to a
`Vec[u8]` parameter is error E0200 (probed, the
compiler suggests `.to_vec()`), while a
`Slice[u8]` parameter takes it directly, which
is how the brute arm's recursion carries the
bytes. Iterating the slice yields references, so
the arms match on `*b` against byte literals
`b'N'` and friends; `karac fmt` expands match
arms that assign (`b'N' => north += 1`) into
block form. `(north - south).abs()` and
`north.min(south)` both work on `i64` as written
(probed), as do indexing a byte-literal array
`[b'N', b'S', b'E', b'W']` by an `i64`, iterating
an array of sign pairs `[(1, 1), (1, -1), ...]`
with bare destructured names, and destructuring
the differential's fixed `Vec[(String, i64, i64)]`
cases the same way, passing `s`, `k` and `want`
directly. The oracle's bit tricks `1 << n` and
`(mask >> i) & 1` typecheck, and `fmt` drops the
parentheses around the shift. `String.from_utf8`
over a collected `map` of the bytes builds the
mirrored and rotated walks, and `"NNNSEW".repeat(50)`
and `s + "NS"` work as written. `karac fmt` is
applied to all five `.kara` files.

All three arms print the same 3 lines: the two
examples above plus a single step with no change
to spend (`"N"`, `k = 0`) and with one (`"N"`,
`k = 1`, still 1 -- a change cannot beat the
prefix length), the empty string, a cancelling
pair with `k` below the minority count (`"NS"`,
`k = 0`, answer 1 from the first prefix) and at
it (`"NS"`, `k = 1`, answer 2), a closed loop
with `k = 0` (`"NSEW"`, answer 1) and `k = 2`
(answer 4), a straight run (`"SSSS"`, `k = 2`,
answer 4), a walk whose best prefix is not its
last (`"NENS"`, `k = 1`, answer 4) and two
straight runs at right angles (`"WWWWNNNN"`,
`k = 4`, answer 8, already attained unchanged);
a big case of `"NNNSEW"` repeated 50 times (300
steps) with `k = 1`, long enough to dwarf the
random cases while keeping the brute arm's
recursion tractable on the same harness; and
2000 random cases from the LCG (1..12 steps over
`N`/`S`/`E`/`W`, `k` in 0..3 capped at `n`, so
`k` below, at and above the number of minority
steps all occur while the brute recursion stays
small). The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.

```
3 6 1 1 0 1 2 1 4 4 4 8
big case: length 300, k 1, answer 103
2000 random cases: checksum 655121569
```

`maximum_manhattan_distance_after_k_changes.py`
mirrors the ★ arm (prefix counts) and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: it enumerates every
subset of positions of size at most `k` (a
bitmask over the positions), every assignment of
replacement directions to the subset (a base-3
counter over the three directions different from
the original at each chosen position), builds
the changed walk step by step and records the
largest prefix distance. No arm enumerates
subsets this way: the star scores prefixes from
counts, the solution projects onto four
quadrants, and the brute recurses position by
position. 1500 random cases from the LCG (1..8
steps, `k` in 0..3 capped at `n`, the harness
generation at a smaller size), plus the fixed
cases above on all three arms and the oracle
before the loop.

| | property |
|---|---|
| P1 | the three arms equal the subset oracle |
| P2 | bounds: at most `n`, at least the unchanged answer, at most that plus `2k` |
| P3 | one more change cannot hurt, and helps by at most 2 |
| P4 | `k = n` answers `n` |
| P5 | mirroring (`N`/`S` swapped) or rotating every step changes nothing |
| P6 | appending a cancelling pair `NS` cannot hurt, and helps by at most 2 |
| P7 | a straight run of length `n` answers `n` |
| P8 | an alternating walk answers at least `min(n, 2k + 1)` |
| P9 | dropping the last step cannot raise the answer, and lowers it by at most 1 |
| P10 | the arms agree |

All 28,548 checks pass: `1500 cases: checksum
47567769, 28548 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in
the harness.

## Benchmarks

The bench runs the ★ arm on 500 walks from the
LCG, each 8000..12000 steps over `N`/`S`/`E`/`W`
with `k` in `0..n`, folding each answer into the
checksum. Every implementation prints
`500 queries: checksum 785110479`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 1.1-1.7 with sibling katas running,
so the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
81 ms, Rust 102 ms, C 78 ms, Python 6.29 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
