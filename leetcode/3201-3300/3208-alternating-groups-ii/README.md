# 3208. Alternating Groups II

There is a circle of red and blue tiles. You are given an array of
integers `colors` and an integer `k`. The color of tile `i` is
represented by `colors[i]`: `colors[i] == 0` means that tile `i` is
**red**, and `colors[i] == 1` means that tile `i` is **blue**. An
**alternating** group is every `k` contiguous tiles in the circle with
**alternating** colors (each tile in the group except the first and
last one has a different color from its **left** and **right** tiles).
Return the number of **alternating** groups. **Note** that since
`colors` represents a **circle**, the **first** and the **last** tiles
are considered to be next to each other.

```
colors = [0, 1, 0, 1, 0],        k = 3  ->  3
colors = [0, 1, 0, 0, 1, 0, 1],  k = 6  ->  2
colors = [1, 1, 0, 1],           k = 4  ->  0
```

**Constraints:** `3 <= colors.length <= 10^5`, `0 <= colors[i] <= 1`,
`3 <= k <= colors.length`.

## Approaches

A group of `k` tiles alternates when its `k - 1` inner edges all join
tiles of different colours. The arms differ in how they count the
starting tiles whose next `k - 1` edges are all of that kind.

| file | mechanism |
|---|---|
| `groups.kara` ★ | the circle walked once and `k - 2` tiles more, keeping the length of the alternating run ending at each tile; a run of at least `k` ending past the first `k - 1` tiles closes one group. O(n + k) |
| `groups_prefix.kara` | the edges twice round the circle marked 1 where the colours differ and summed into prefix sums; the group at tile `i` alternates when its `k - 1` edges sum to `k - 1`, counted with `filter`. O(n) |
| `groups_window.kara` | a window of `k` tiles slid round the circle keeping the count of clashing edges inside it, one edge in and one out per step through a `same` closure. O(n + k) |
| `groups_breaks.kara` | the clashing edges cut the circle into alternating stretches; a stretch of `L` tiles holds `L - k + 1` groups when `L >= k`, and a circle with no cut gives every tile a group. O(n) |
| `groups_solution.kara` | a Rust solution as LeetCode's Rust users write it: `for i in 0..n * 2` with a running count `cnt` reset on a clash, a group counted once `i >= n`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (an alternating circle with `k = n`, and an odd alternating circle
whose ends clash); 100000 tiles, the constraints' most (alternating
with `k` of 100000, a clash 1 in 50 with `k` of 20, and a clash 1 in 4
with `k` of 3); then 3000 random circles of 3 to 60 tiles, a clash 1 in
2 to 9, with `k` of 3 to `n`, folded into a checksum. `groups.py`
mirrors the ★ arm, and its output is byte-identical.

```
[3, 2, 0, 4, 1]
[100000, 67866, 56420]
3000 random circles: group sum 10000, checksum 163401731
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every tile starts a run of `k` contiguous tiles copied
out around the circle, and the run counts when every tile in it
differs from each neighbour it has inside the run. It draws 2000 random
circles of 3 to 12 tiles with `k` of 3 to `n`, all before any arm
answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the circle turned by one tile: the same count |
| P3 | every colour flipped: the same count |
| P4 | `k` one larger, when `k < n`: no more groups |
| P5 | at most `n`, and `n` exactly when every two neighbours differ |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 circles, group sum 4144: checksum
890564451, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same circles gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first group never counted | P1 740, P2 410, P5 216, P6 740 |
| M2 | ★: a clash restarting the run at nothing | P1 687, P2 562, P6 687 |
| M3 | prefix: one clash allowed inside a group | P1 1498, P5 708, P6 1498 |
| M4 | prefix: tiles two apart compared as an edge | P1 1184, P5 250, P6 1184 |
| M5 | window: the entering edge one too far on | P1 1103, P2 583, P4 133, P5 166, P6 1103 |
| M6 | window: the first window never counted | P1 740, P2 410, P5 216, P6 740 |
| M7 | breaks: a single cut leaving no stretch | P1 587, P6 587 |
| M8 | breaks: a stretch holding one group fewer | P1 1066, P6 1066 |
| M9 | solution: the window ending at the first tile never counted | P1 462, P2 237, P5 216, P6 462 |
| M10 | solution: the last pass stopping a tile short | P1 786, P2 552, P5 216, P6 786 |

## Benchmarks

The bench runs the ★ arm on 10 circles of 100000 tiles, the
constraints' most, a clash 1 in 20, with `k` from 3 to 100000, all
drawn before any is answered, each answered 30 rounds over, in all five
languages. Every implementation prints `10 circles of 100000 tiles, 30
rounds: group sum 7306710, checksum 646828544`.

BENCHTAB

## Verification

All five arms print the same output as `groups.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: indices taken mod
`n`, prefix sums pushed onto a `Vec` seeded with `[0]`, the window
arm's closure `same` returning an `if` expression, and
`(tiles - k + 1).max(0)`.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 11 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; the two `&&`
became `and`; and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&c|`
lost its `&`, `Solution::` became `Solution.` and the `as i64` on the
result was dropped. `let k = k as usize;`, compared with the running
count, and the `as i32` casts passed as written.
