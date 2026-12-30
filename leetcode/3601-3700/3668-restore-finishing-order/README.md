# 3668. Restore Finishing Order

You are given an integer array `order` of
length `n` and an integer array `friends`.
`order` contains every integer from 1 to
`n` exactly once, the IDs of the
participants of a race in their finishing
order. `friends` contains the IDs of your
friends in the race, sorted in strictly
increasing order, and each of them appears
in `order`. Return your friends' IDs in
their finishing order.

```
order = [3, 1, 2, 5, 4], friends = [1, 3, 4] -> [3, 1, 4]
order = [1, 4, 5, 3, 2], friends = [2, 5] -> [5, 2]
```

In the first example the finishing order
is 3, 1, 2, 5, 4, so among the friends 1,
3 and 4 the finishing order is 3, then 1,
then 4. In the second, 5 finishes third
and 2 finishes last, so the answer is [5,
2] -- the friends list is sorted by ID,
which says nothing about who finished
first.

This is an Easy problem; the statement,
examples and constraints above are as
reported by secondary sources that mirror
it, and are flagged as such rather than
verified against LeetCode itself. The
reported constraints are `1 <= n ==
order.length <= 100`, `order` contains
every integer from 1 to `n` exactly once,
`1 <= friends.length <= min(8, n)`, `1 <=
friends[i] <= n`, and `friends` is
strictly increasing. Each arm is `fn
recover_order(order: ref Vec[i64],
friends: ref Vec[i64]) -> Vec[i64]` (the
solution arm as `Solution.recover_order`;
the brute arm as `recover_order_brute`).
The arms also answer empty `friends`, and
empty `order` with empty `friends` -- both
outside the constraints -- with the empty
array.

The finishing order already lives in
`order`; the answer is `order` with
everyone who is not a friend crossed out,
or equivalently the friends re-sorted by
where they finished. What makes it worth
three arms is that the membership question
"is this finisher a friend?" can be
answered by a hash set, sidestepped
entirely by recording finishing places and
sorting, or answered literally by scanning
the friends list -- and the reported
bounds (at most 100 participants, at most
8 friends) keep even the literal scan to
at most eight comparisons per finisher.
The one guarantee the arms lean on
differently is the sortedness of
`friends`: none of the three arms needs
it, which is exactly what lets the
differential oracle spend it on binary
search instead.

## Approaches

The star arm crosses out non-friends
directly: `friends` is collected into a
`Set`, and `order` is filtered down to its
members, keeping scan order, so the output
is in finishing order by construction. The
Solution arm never scans the race for
friends at all: it records every
participant's finishing place in a table
indexed by ID -- IDs run 1..n, so the
table has n + 1 slots -- and sorts
`friends` by that place. That arm leans on
the ID bound the star arm ignores; an ID
outside 1..n would index outside the
table, which the constraints exclude. The
brute arm is the statement literally: walk
the race from first place to last, scan
the whole friends list for each finisher,
and append on a match, with no set, table
or sort. The differential checks all three
against an independent oracle that spends
the sortedness guarantee: binary search in
`friends` for each finisher.

| file | mechanism |
|---|---|
| `recover_order.kara` ★ | collect `friends` into a `Set[i64]`, `order.iter().filter(\|x\| friend_set.contains(*x)).map(\|x\| *x).collect()`; `O(n + m)` time for `m` friends, `O(m)` space besides the output |
| `recover_order_solution.kara` | the Solution template's arm: finishing-place table `pos[order[i]] = i` in a `Vec.filled(n + 1, 0)`, then `friends.sorted_by_key(\|f\| pos[f])`; `O(n + m log m)` time, `O(n)` space |
| `recover_order_brute.kara` | literal definition: nested scan, each finisher checked against every friend, append on match and break; `O(n * m)` time, `O(1)` space besides the output |
| `differential.kara` | the three arms against an independent oracle (binary search in the strictly increasing `friends` -- no set, no place table, no linear friends scan), twenty-three properties in all, plus the structured harness cases, degenerate and ceiling inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. Collecting
`friends.iter().map(|x| *x).collect()`
into a `Set[i64]` and filtering with
`order.iter().filter(|x|
friend_set.contains(*x)).map(|x|
*x).collect()` in the star arm;
`Vec.filled(order.len() + 1, 0)`, indexed
assignment `pos[order[i]] = i`, and
`friends.sorted_by_key(|f| pos[f])` with
the closure capturing `pos` in the
Solution arm; nested index loops with a
`break` on the match in the brute arm; and
`friends.binary_search(*x).is_some()`,
`friends.contains(id)`, tuple cases
`Vec[(Vec[i64], Vec[i64])]` with `c.0` /
`c.1`, `(Vec[i64], Vec[i64])` returns with
destructuring, and `v.swap(i, j)` in the
harness and differential were all probed
with `karac check` and runs and work as
written. The filter closure parameter
arrives as a `ref i64`, so `*x` is the
spelling and `**x` is rejected with a
diagnostic saying a copied `i64` needs no
second deref; `.copied()` on an iterator
is rejected naming `.cloned()`, and
`.filter(...)` directly on a `Vec` is
rejected naming `.iter().filter(...)` --
guided rejections, not gaps
(classification: none). `Set.new()` with
`insert`, `Set.from(friends.clone())`, and
a `Map[i64, i64]` place table read back
with `pos.get(f) ?? 0` were likewise
probed and work.

All three arms print the same 3 lines. The
first line is the two examples plus
extras, each case space-separated with
cases separated by ` | ` (the empty case
as `[]`): the examples `[3, 1, 2, 5, 4]` /
`[1, 3, 4]` and `[1, 4, 5, 3, 2]` / `[2,
5]`; a lone participant who is a friend;
two participants with the friend finishing
last, then first; everyone a friend, in ID
order and in reverse finishing order; the
even IDs among five in reverse; odd and
even friends in a six-race split
evens-then-odds; no friends and nobody at
all; the odd IDs among ten in reverse; all
eight permitted friends in a shuffled
eight-race; a lone friend finishing first
and last among six; friends `[2, 4]`
finishing 4 before 2; and friends `[4, 5,
6]` finishing 5, 4, 6: `3 1 4 | 5 2 | 1 |
1 | 2 | 1 2 3 4 | 4 3 2 1 | 4 2 | 1 3 5 |
2 4 6 | [] | [] | 9 7 5 3 1 | 8 1 7 2 6 3
5 4 | 6 | 1 | 4 2 | 5 4 6`; a big case of
200 deterministic cases, case `t` with `n
= 1 + t % 100` participants (reaching the
length ceiling) and `m = min(1 + t % 8,
n)` friends (reaching the friends
ceiling), the finishing order the identity
1..n shuffled by Fisher-Yates swaps `j =
(37 * t + 53 * i) % (i + 1)` for `i` from
`n - 1` down to 1 and the friends the
first `m` of the identity shuffled with
`(91 * t + 29 * i) % (i + 1)`, sorted
(`big case: checksum 834919906`); and 1000
random cases from the LCG (seed `3668`:
`n` uniform in `1..20`, the finishing
order a Fisher-Yates shuffle driven by the
LCG, `m` uniform in `1..min(8, n)`, the
friends the first `m` of a second LCG
shuffle, sorted -- 673 cases where the
finishing order differs from the sorted
friends list, 327 where it already
matches, 204 single-friend cases, 72 with
all eight friends, 134 where everyone is a
friend, 457 where a friend wins the race
and 480 where a friend finishes last)
(`1000 random cases: checksum 313072907`).
Every checksum folds each output element
`x` in order as `check = (check * 131 + x)
% 1000000007`. `recover_order.py` mirrors
the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it builds no `Set` as in the star arm,
records no finishing places and sorts
nothing as in the Solution arm, and scans
no friends list linearly as in the brute
arm. Instead it spends the one guarantee
the arms ignore -- `friends` is strictly
increasing -- and answers "is this
finisher a friend?" by binary search in
`friends`, appending each finisher the
search finds. Cases are 1000 random cases
from the LCG (seed `3668`, the same
generation as the harness), the 200
deterministic big cases, the structured
harness cases, and degenerate and ceiling
inputs (empty `friends`, empty `order`, a
lone participant, and `n = 100` races --
reverse, identity and step-37 orders --
with eight friends). The checksum folds
each oracle output element as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the output length equals the number of friends |
| P7 | sorting the output gives back the friends list exactly |
| P8 | the output is a subsequence of the finishing order |
| P9 | finishing places strictly increase along the output |
| P10 | the first output friend finished before every other friend, the last after them |
| P11 | reversing the race reverses the friends' finishing order |
| P12 | relabeling every ID `x` to `n + 1 - x` relabels the answer the same way |
| P13 | a new non-friend winning the race changes nothing |
| P14 | dropping the smallest-ID friend drops exactly that ID from the answer |
| P15 | a race of just the friends, in their finishing order, answers itself |
| P16 | the star arm is deterministic |
| P17 | each generated case is in the valid domain |
| P18 | every output element is a friend, with no repeats |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate and ceiling inputs, all arms against the oracle |
| P21 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | changed and unchanged orders, single and eight friends, all-friend races, and a friend winning or finishing last all actually occur among the random cases (673, 327, 204, 72, 134, 457 and 480) |

All 17,691 checks pass: `1000 cases:
checksum 313072907, 17691 checks over 3
arms: 0 failures`. The checksum folds each
oracle output element as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded
`3668` (`state = (state * 1103515245 +
12345) % 2147483648`) steps once per case
and continues across cases. Each case is a
race of 100 participants -- the constraint
ceiling -- with finishing order `order[i]
= (i * 37 + offset) % 100 + 1`, where
`offset = state % 100` (37 is coprime to
100, so this is a permutation of 1..100),
and eight friends -- the friends ceiling
-- `start, start + 11, ..., start + 77`
with `start = 1 + (state / 100) % 20`,
strictly increasing as required. Each case
collects the friends into a set and
filters the finishing order down to its
members; generation is inside the timed
region for every implementation. The sink
folds every output element `x` as `check =
(check * 131 + x) % 1000000007`. Every
implementation prints `20000 cases:
checksum 164342810`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`, a boolean table indexed by
ID as the set representation) and the
Python mirror. The Kara bench binary is
built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3, relative only; sink `20000 cases: checksum 164342810` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 33 ms |
| Rust (`rustc -O`) | 51 ms |
| Rust (`rustc -O`, overflow-checks) | 52 ms |
| C (`clang -O3`) | 9 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.34 s |
