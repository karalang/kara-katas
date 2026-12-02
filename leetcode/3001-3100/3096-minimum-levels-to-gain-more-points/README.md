# 3096. Minimum Levels to Gain More Points

You are given a binary array `possible` of length `n`.

Alice and Bob are playing a game that consists of `n` levels. Some of
the levels in the game are **impossible** to clear while others can
**always** be cleared. In particular, if `possible[i] == 0`, then the
`i`th level is **impossible** to clear for **both** the players. A
player gains `1` point on clearing a level and loses `1` point if the
player fails to clear it.

At the start of the game, Alice will play some levels in the **given
order** starting from the `0`th level, after which Bob will play the
rest of the levels.

Alice wants to know the **minimum** number of levels she should play to
gain more points than Bob, if both players play optimally to
**maximize** their points.

Return *the **minimum** number of levels Alice should play to gain more
points*. *If this is **not** possible, return* `-1`.

**Note** that each player must play at least `1` level.

```
possible = [1,0,1,0]    ->  1
possible = [1,1,1,1,1]  ->  3
possible = [0,0]        ->  -1
```

**Constraints:** `2 <= n == possible.length <= 10^5`; `possible[i]` is
either `0` or `1`.

## Approaches

Playing optimally changes nothing: a possible level is always cleared
and an impossible one always failed, so each level is worth +1 or -1
whoever plays it. Bob's score is the run's total minus Alice's, and
Alice wins after i levels exactly when her running score is more than
half the total.

| file | mechanism |
|---|---|
| `levels.kara` ★ | the total of `2 p - 1` first, then Alice's running score, the first i below n where it beats the total minus it. O(n) |
| `levels_brute.kara` | for each count Alice plays, both slices' points summed from scratch. O(n^2) |
| `levels_suffix.kara` | a prefix array and a suffix array of points, then `(1..n).find(..)` for the first split where the prefix beats the suffix. O(n) |
| `levels_scan.kara` | Alice's running scores as a `scan` over all but the last level, `position` of the first more than half the total. O(n) |
| `levels_solution.kara` | a Rust solution as LeetCode's Rust users write it: the total as an `i32` from `map(\|&x\| ..)`, then an index loop with a running `cur` against `total - cur`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 4000
levels, the first 1000 impossible and the rest possible, and the same
reversed; then 20000 random runs of 2 to 40 levels, each possible with
chance 1/4, 1/2 or 3/4, the answers summed and a checksum.
`levels.py` mirrors the ★ arm, and its output is byte-identical.

```
1 3 -1
3001 1001
20000 random runs: answer sum 104310, checksum 243487343
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each count Alice plays, from 1 while Bob keeps at
least one level, each player's cleared and failed levels counted and
the points taken as cleared minus failed, the first count where Alice
has more. It draws 2000 random runs of 2 to 12 levels, possible with
chance 1/4, 1/2 or 3/4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | -1, or between 1 and n - 1 |
| P3 | an impossible level added at the end: no later answer (unless -1) |
| P4 | at the answer Alice beats Bob, and one level earlier she does not |
| P5 | every level possible: n / 2 + 1 when that is below n, else -1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 runs, answer sum 3895: checksum
385098859, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same runs, both slices
counted for every split, gives the same sum and checksum. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M3, M8 and M10 first stopped the differential's
own index checks with a crash (an answer of 0); they were replaced
by the three listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie counted as Alice ahead | P1 598, P4 598, P5 1064, P6 598 |
| M2 | ★: Alice allowed every level, Bob none | P1 128, P2 128, P5 171, P6 128 |
| M3 | brute: Bob made to keep two levels | P1 198, P5 377, P6 198 |
| M4 | brute: Bob's first level not counted | P1 763, P4 501, P5 1064, P6 763 |
| M5 | suffix: a failed level costing Bob nothing | P1 1216, P4 404, P6 1216 |
| M6 | suffix: a tie counted as Alice ahead | P1 598, P4 598, P5 1064, P6 598 |
| M7 | scan: half the total enough | P1 598, P4 598, P5 1064, P6 598 |
| M8 | scan: Alice allowed every level | P1 128, P2 128, P5 171, P6 128 |
| M9 | solution: Alice against the whole total | P1 897, P4 389, P5 1829, P6 897 |
| M10 | solution: a failed level costing Alice nothing | P1 686, P4 686, P6 686 |

## Benchmarks

The statement stops at 10^5 levels; the bench builds 20 runs of
1000000 levels, run r possible with chance 40 + 2r in 100, all first,
then answers each with the ★ arm, in all five languages, every answer
folded into the checksum. Every implementation prints `20 runs of
1000000 levels: checksum 949519665`.

BENCHTAB

## Verification

All five arms print the same output as `levels.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The scan arm was first written as Rust writes `scan`, the state lent
and written in place with `*score += 2 * p - 1` and `Some(*score)`
returned. `karac check` refused it with E0200, naming Kāra's form (the
state taken by value, `Some((next_state, item))` returned), and `karac
fix` rewrote the closure to `|score, p| { let score = score + (2 * p -
1); Some((score, score)) }`, laid out over several lines afterwards.
The other three arms of my own checked clean as written. The
harness's first long case was far too slow for the brute arm, which
sums both slices at every split; it became 4000 levels, with the answer
placed late (3001) and early (1001).

The differential's helper was first written `fn points(levels: ref
[i64])`; `karac check` refused it with E0001, naming `Slice[i64]` as
the view type, with no machine fix, and it was written `levels:
Slice[i64]` by hand.

LeetCode's Rust template took these `karac fix` edits, the glue
included: `struct Solution {}` was added; `Vec<i32>` became `Vec[i32]`
twice; the closures' `|&x|` became `|x|` twice; `&Vec<i64>` became
`ref Vec[i64]`, `Solution::` became `Solution.` and the `as i64` on the
`i32` answer was dropped.
