# 3206. Alternating Groups I

There is a circle of red and blue tiles. You are given an array of
integers `colors`. The color of tile `i` is represented by
`colors[i]`: `colors[i] == 0` means that tile `i` is **red**, and
`colors[i] == 1` means that tile `i` is **blue**. Every 3 contiguous
tiles in the circle with **alternating** colors (the middle tile has a
different color from its **left** and **right** tiles) is called an
**alternating** group. Return the number of **alternating** groups.
**Note** that since `colors` represents a **circle**, the **first** and
the **last** tiles are considered to be next to each other.

```
colors = [1, 1, 1]        ->  0
colors = [0, 1, 0, 0, 1]  ->  3
```

**Constraints:** `3 <= colors.length <= 100`, `0 <= colors[i] <= 1`.

## Approaches

Each tile is the middle of exactly one group of three, so the count is
the tiles that differ from both neighbours. The arms differ in how they
reach round the circle.

| file | mechanism |
|---|---|
| `groups.kara` ★ | every tile with its neighbours found by indices taken mod n, counted when it differs from both. O(n) |
| `groups_windows.kara` | the circle unrolled by appending its first two tiles, so every group is one of `windows(3)`, counted with `filter`. O(n) |
| `groups_zip.kara` | the circle read three times, shifted by none, one and two with `cycle().skip(..)`, zipped and cut to n steps with `take`. O(n) |
| `groups_edges.kara` | each edge around the circle marked when its two tiles differ, and a group counted for each marked edge whose next edge is marked too. O(n) |
| `groups_solution.kara` | a Rust solution as LeetCode's Rust users write it: the mod-n neighbours of each `colors[i]` compared with `&&`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (three alternating tiles that wrap into a clash, an even
alternating circle, and one colour); circles of 100 tiles, the
constraints' most (alternating, in pairs, and at random); then 3000
random circles of 3 to 100 tiles, each tile changing colour from the
one before with a chance of 1 in 2 to 5, folded into a checksum.
`groups.py` mirrors the ★ arm, and its output is byte-identical.

```
[0, 3, 1, 6, 0]
[100, 0, 27]
3000 random circles: group sum 70125, checksum 610344542
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every ordered triple of distinct tiles is tried, kept
when the three are contiguous around the circle in that order, and
counted when the middle tile differs from both the others. It draws
2000 random circles of 3 to 12 tiles, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the circle turned by one tile: the same count |
| P3 | every colour flipped: the same count |
| P4 | the circle read backwards: the same count |
| P5 | at most n, and n exactly when every two neighbours differ |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 circles, group sum 6548: checksum
988205276, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same circles gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the left neighbour taken two back | P1 1586, P5 150, P6 1586 |
| M2 | ★: a middle differing from either neighbour counted | P1 1803, P5 868, P6 1803 |
| M3 | windows: only one tile carried round the circle | P1 666, P2 687, P4 434, P5 150, P6 666 |
| M4 | windows: the ends compared, not the middle with the right | P1 1307, P5 150, P6 1307 |
| M5 | zip: the last group never read | P1 666, P2 687, P4 434, P5 150, P6 666 |
| M6 | zip: the right neighbour three on | P1 1586, P5 150, P6 1586 |
| M7 | edges: one differing edge enough | P1 1803, P5 868, P6 1803 |
| M8 | edges: tiles two apart compared as an edge | P1 1654, P5 195, P6 1654 |
| M9 | solution: the first tile never a middle | P1 666, P2 687, P4 434, P5 150, P6 666 |
| M10 | solution: the count stopping at the first group | P1 1381, P5 150, P6 1381 |

## Benchmarks

The bench runs the ★ arm on 10000 circles of 100 random tiles, the
constraints' most, all drawn before any is answered, each answered 40
rounds over, in all five languages. Every implementation prints `10000
circles of 100 tiles, 40 rounds: group sum 9999960, checksum
994612250`.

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

Three arms checked clean as written, the zip arm's
`colors.iter().zip(middles).zip(rights).take(n)` with the nested
pattern `|((a, b), c)|` among them. The windows arm was first written
`unrolled.windows(3).filter(..)`; the check refused it (E0236:
`windows` gives a `Vec`, and iterator adaptors need an explicit
`.into_iter()`), and `karac fix` inserted `.into_iter()` (1 fix).

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 10 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; `&&` became
`and`; and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&c|` lost
its `&`, `Solution::` became `Solution.` and the `as i64` on the result
was dropped. The `as i32` cast and the index arithmetic `(i + n - 1) %
n` passed as written.
