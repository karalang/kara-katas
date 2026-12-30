# 3694. Distinct Points Reachable After Substring Removal

You are given a string `s` consisting of
the characters `U`, `D`, `L` and `R`,
representing moves up, down, left and right
on a grid, starting from the origin, and an
integer `k`. Remove exactly one contiguous
substring of length `k` from `s`, then follow
the remaining moves in order. Return the
number of distinct final coordinates
reachable over all choices of the substring
to remove.

```
s = "LUL", k = 1 -> 2
s = "UDLR", k = 4 -> 1
s = "UU", k = 1 -> 1
```

In the first example removing either `L`
leaves `UL` or `LU`, both ending at
`(-1, 1)`, and removing the `U` leaves `LL`,
ending at `(-2, 0)`, so there are 2 distinct
points. In the second the only length-4
substring is the whole string, so no moves
remain and the walk ends at the origin. In
the third either removal leaves a single
`U`, ending at `(0, 1)`.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`1 <= s.length <= 100000`, `s` consists only
of `U`, `D`, `L` and `R`, and
`1 <= k <= s.length`. Each arm is
`fn distinct_points(s: ref String, k: i64)
-> i64` (the solution arm as
`Solution.distinct_points`; the brute arm as
`distinct_points_brute`). Outside the
constraints the arms answer `k < 1` or
`k > s.length` with `0`, since no length-`k`
substring exists to remove, and a character
outside `UDLR` counts as no move, so they
still answer the literal question on any
input.

The final point is the total displacement of
`s` minus the displacement of the removed
window, so two removals end at the same
point exactly when their windows have the
same displacement. That is the whole problem:
the answer is not the number of windows,
`n - k + 1`, but the number of distinct
window displacements, and collisions are
common -- removing one character, the answer
is just the number of distinct characters in
`s`, and removing everything always answers
1, the origin. Exactly one substring of
length exactly `k` is removed, not at most
`k`. The answer lies between 1 and
`n - k + 1`, and every final point is within
Manhattan distance `n - k` of the origin
with matching parity, since `n - k` moves
remain.

## Approaches

The star arm slides the window displacement:
it sums the total displacement and the first
window once, inserts total minus window into
a `Set` of points, then steps the window one
character at a time, subtracting the
character that leaves and adding the one
that enters, inserting each new final point;
the set's length is the answer. The Solution
arm builds prefix sums -- `pref[i]` is the
point after the first `i` moves, as parallel
`x` and `y` vectors -- and answers each
start from two lookups, the window
displacement being `pref[start + k] -
pref[start]`, inserting total minus window
into the same kind of set. The brute arm
keeps no algebra at all: for each start it
walks the whole string from the origin,
skipping the removed substring, and inserts
where the walk ends. The differential checks
all three against an independent oracle that
simulates each removal literally and
collects the final points in a plain list,
deduplicated by linear scan -- no sliding
window, no prefix sums, and no `Set` in any
arm's place.

| file | mechanism |
|---|---|
| `distinct_points.kara` ★ | total displacement plus a sliding window displacement, inserting total minus window into a `Set[(i64, i64)]` at each step; expected `O(n)` time, `O(n)` space |
| `distinct_points_solution.kara` | the Solution template's arm: parallel `x`/`y` prefix sums, each window displacement from two lookups, final points into a `Set[(i64, i64)]`; expected `O(n)` time, `O(n)` space |
| `distinct_points_brute.kara` | for each start, simulate the remaining moves from the origin skipping the removed substring, insert the endpoint into a `Set[(i64, i64)]`; expected `O((n - k + 1) * n)` time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (literal simulation of each removal, final points collected in a list and deduplicated by linear scan -- no sliding window, no prefix sums, no `Set`), twenty-seven properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 100 big cases, and the 1000 random cases |

Idiomatic probing notes. A `match` on `char`
returning an `(i64, i64)` delta,
`Set[(i64, i64)]` with `insert` (returning
whether the point was new), `contains` and
`len`, `Set.from` and `Set.from_iter`,
`s.chars().collect()` into a `Vec[char]`,
`Vec[(String, i64)]` harness cases, and
`sort()` + `dedup()` on a `Vec[(i64, i64)]`
were all probed with `karac check` and runs
and work as written. Three gaps. Tuple
arithmetic does not exist: `(1, 2) + (3, 4)`
is error `E0208`, "(i64, i64) does not
implement trait Add", so coordinates are
added and subtracted componentwise in every
arm, and the Solution arm's prefixes are
parallel component vectors. `s.chars()
.windows(k)` is error `E0236`, "no method
'windows' on type 'StrChars'", with guidance
to collect into a `Vec` first, after which
`cs.windows(k)` does work -- but re-summing
each window slice would be `O(nk)`, which
the sliding displacement avoids. And there
is no unique/distinct iterator adapter:
`pts.iter().unique()` and `.distinct()` are
both error `E0236`, so deduplication is the
`Set`. One more probe: `chars().scan`
exists, but its closure must return
`Option[(state, output)]` -- returning a
plain next state is error `E0200` -- so a
scan-built prefix would spell
`Some((next, next))` at every step and
still need the origin prepended; the
explicit prefix vectors are clearer. All
four are stdlib surface, worked around as
described; no other gaps.

All three arms print the same 3 lines. The
first line is the three examples plus extras,
each answer as `[result]`, space-separated:
the examples `("LUL", 1)`, `("UDLR", 4)` and
`("UU", 1)`; the empty string with `k = 1`, a
lone `U` with `k = 1`, and `k = 0` and
`k = 2` on a lone `U`, answering `0` where
no length-`k` substring exists; `"UD"`,
`"LR"` and `"UL"` with `k = 1`, and `"UD"`
with `k = 2`; `"UUU"` with `k = 1` and
`k = 2`; `"UDU"` with `k = 1`; `"UDUD"` with
`k = 2`, every window cancelling; `"URDL"`
with `k = 2` and `k = 1`; `"RRUU"` with
`k = 2`; `"RRLL"` with `k = 1` and `k = 2`;
`"UDLRUDLR"` with `k = 4`, every window
cancelling; `"UUUDDD"` with `k = 3`; `"LUL"`
with `k = 2` and `k = 3`; `"RURU"` with
`k = 2`, both windows `"RU"`, and `k = 1`;
`"DDDD"` with `k = 2`; `"ULDR"` with
`k = 2`; `"UXR"` with `k = 1`, the `X`
counting as no move; `"URD"` with `k = 2`;
and `"UUUR"` with `k = 3`:
`[2] [1] [1] [0] [1] [0] [0] [2] [1] [2] [2]
[1] [1] [2] [1] [3] [4] [3] [2] [3] [1] [4]
[1] [1] [1] [2] [1] [3] [3] [2] [2]`; a big
case of 100 strings of length 1000 over
`UDLR` from the LCG (seed `3694`), each
followed by one more draw giving `k` uniform
in `1..1000` -- scaled down from the 100000
ceiling so the brute arm's literal
re-simulation stays feasible in the same
harness, answers running 4..321, about 161
on average (`big case: checksum
420481824`); and 1000 random cases from the
LCG (seed `3694`, fresh: length uniform in
`1..20`, letters uniform in `UDLR`, then `k`
uniform in `1..n`, so 224 cases answer 1,
353 have every window ending at a different
point and 647 have a collision, 190 have
`k = 1`, 177 have `k = n` and 692 have
`1 < k < n`, 59 are singletons, 41 have zero
total displacement, and 603 answer at least
3) (`1000 random cases: checksum
988091772`). Every checksum folds a result
as `fold(check, result)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. `distinct_points.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
is literal: for each start it simulates the
remaining moves from the origin, skipping
the removed substring, and collects the
final point in a plain list, deduplicated by
a linear scan -- so no sliding-window
displacement as in the star arm, no prefix
sums as in the Solution arm, and no `Set` as
in any arm, the brute arm included (the
brute arm shares the literal simulation, but
deduplicates with a `Set`; the properties
cross-check the algebra of the other two
arms against the literal points). Cases are
1000 random cases from the LCG (seed `3694`,
the same generation as the harness), the 100
big cases, the structured harness cases, and
degenerate and out-of-constraint inputs (the
empty string, `k = 0`, negative `k`, `k > n`,
characters outside `UDLR`, 2000 copies of
`U`, 1000 copies of `"UD"`, and 250 copies
of `"URDL"`, the long cases scaled so the
literal oracle and brute arm stay feasible).
The checksum folds each oracle answer as in
the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the answer is between 1 and the number of windows, `n - k + 1` |
| P7 | every final point is within Manhattan distance `n - k` of the origin, with matching parity |
| P8 | the oracle points are pairwise distinct, and there are exactly `ans` of them |
| P9 | distinct final points are in bijection with distinct window displacements |
| P10 | every oracle point is the total minus some window displacement |
| P11 | with `k = 1`, the answer is the distinct character count of `s` |
| P12 | with `k = n`, the answer is 1 and the only point is the origin |
| P13 | with `k = n - 1` (`n > 1`), the answer is 1 if the first and last moves agree, else 2 |
| P14 | a single repeated move answers 1 |
| P15 | reversing the input changes nothing |
| P16 | rotating every direction by 90 degrees changes nothing |
| P17 | reflecting `U` and `D` changes nothing |
| P18 | swapping the axes changes nothing |
| P19 | the origin is reachable exactly when some window displacement is the total |
| P20 | the unremoved total point is reachable exactly when some window cancels out |
| P21 | the star arm is deterministic |
| P22 | each generated case is in the valid domain |
| P23 | the structured harness cases, all arms against the oracle |
| P24 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P25 | the 100 big cases, all arms against the oracle, folding to the harness big checksum |
| P26 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P27 | answer-1, all-windows-distinct, collision, `k = 1`, `k = n`, `1 < k < n`, singleton, zero-total and answer-at-least-3 inputs all actually occur among the random cases (224, 353, 647, 190, 177, 692, 59, 41 and 603) |

All 21,444 checks pass: `1000 cases:
checksum 988091772, 21444 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 200 cases
generated in the loop. The LCG seeded `3694`
(`state = (state * 1103515245 + 12345) %
2147483648`, `draw = state / 65536`)
continues across cases, and each case is a
string of 10000 moves, each letter
`"UDLR"[draw % 4]` after one LCG step,
followed by one more draw giving `k` uniform
in `1..10000`, so about 5000 windows slide
per case and the distinct final points run
from 19 to 2467, about 1279 on average. Each
case sums the total displacement and the
first window, then slides the window,
inserting total minus window into a set of
points; generation is inside the timed
region for every implementation. The sink
folds each result as `fold(check, result)`,
where `fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`200 cases: checksum 556311671`; that sink
was verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust
mirror (`rustc -O`, with and without overflow
checks, the same sliding window and a
`HashSet` of points), the C mirror (`clang
-O3`, the same sliding window over a byte
buffer with its own open-addressing hash set
of points) and the Python mirror. The Kara
bench binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.2-1.7, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 108 ms |
| Rust (`rustc -O`) | 125 ms |
| Rust (`rustc -O`, overflow-checks) | 128 ms |
| C (`clang -O3`) | 25 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.68 s |
