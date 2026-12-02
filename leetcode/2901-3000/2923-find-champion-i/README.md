# 2923. Find Champion I

There are `n` teams numbered from `0` to `n - 1` in a tournament.

Given a **0-indexed** 2D boolean matrix `grid` of size `n * n`. For all
`i, j` that `0 <= i, j <= n - 1` and `i != j` team `i` is **stronger**
than team `j` if `grid[i][j] == 1`, otherwise, team `j` is **stronger**
than team `i`.

Team `a` will be the **champion** of the tournament if there is no team
`b` that is stronger than team `a`.

Return *the team that will be the champion of the tournament.*

```
grid = [[0, 1], [0, 0]]                  ->  0
grid = [[0, 0, 1], [1, 0, 1], [0, 0, 0]] ->  1
```

**Constraints:** `n == grid.length == grid[i].length`; `2 <= n <= 100`;
`grid[i][j]` is either `0` or `1`; `grid[i][i] == 0`; for all `i != j`
exactly one of `grid[i][j]` and `grid[j][i]` is `1`; the input is
generated such that if team `a` is stronger than team `b` and team `b`
is stronger than team `c`, then team `a` is stronger than team `c`.

## Approaches

| file | mechanism |
|---|---|
| `champion.kara` ★ | in a transitive tournament the champion is the one team that beats every other: the row whose ones add up to `n - 1`. O(n²) |
| `champion_knockout.kara` | a knockout: the holder plays each team in turn and loses the title to any that beats it; transitivity makes the last holder the champion. O(n), one cell per team |
| `champion_ranked.kara` | each team paired with its number of wins, the pairs sorted with `sort_by_key`, and the last one's team taken with `last()`. O(n² + n log n) |
| `champion_bits.kara` | each row packed into an `Array[u64, 2]`, bit `j` set when the team beats team `j`, and the set bits counted with `count_ones`. O(n²) |
| `champion_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(0..grid.len()).find(..)` of the column that is all zeros by `iter().all(..)`, `unwrap()`ped and cast to `i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples, then the
total and a checksum of the champions of 20000 random transitive
tournaments of 2 to 100 teams, LeetCode's most, each drawn as a random
order of strengths. `champion.py` mirrors the ★ arm and its output is
byte-identical.

```
0 1
20000 random tournaments: champions total 497265, checksum 44598933
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each team asked, against every other, whether that one
is stronger, and the first team with no stronger one taken. It draws
1800 random transitive tournaments of 2 to 40 teams, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the teams numbered backwards (the grid reversed both ways): champion `n - 1 - c` |
| P3 | a team weaker than all appended: the same champion |
| P4 | a team stronger than all appended: that team, `n` |
| P5 | the champion's row holds `n - 1` ones and its column none |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 tournaments: checksum 89228546, 54000
checks over 5 arms: 0 failures` under every lane in Verification, and
a Python reading of the strongest team from the same draws gives the
same checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the runner-up's row matched | P1 1800, P4 1800, P5 1800, P6 1800 |
| M2 | ★: team 0 never looked at | P1 150, P2 295, P5 150, P6 150 |
| M3 | knockout: the title goes to the loser | P1 1800, P3 1800, P4 1800, P5 1800, P6 1800 |
| M4 | knockout: the last team never plays | P1 145, P2 295, P3 145, P4 1800, P5 145, P6 145 |
| M5 | ranked: the pairs sorted by team, not wins | P1 1655, P2 1800, P3 1800, P5 1655, P6 1655 |
| M6 | ranked: the fewest wins taken | P1 1800, P3 1800, P4 1800, P5 1800, P6 1800 |
| M7 | bits: the losses packed instead of the wins | P1 1800, P3 1800, P4 1800, P5 1800, P6 1800 |
| M8 | bits: only the high word counted | P1 1800, P2 1800, P4 1800, P5 1800, P6 1800 |
| M9 | solution: a column with any zero taken | P1 1650, P2 1800, P4 1800, P5 1650, P6 1650 |
| M10 | solution: the search starts at team 1 | killed under both: runtime error: called unwrap() on None |

## Benchmarks

The bench draws 2000 random transitive tournaments of 100 teams,
LeetCode's most, all first, then answers each 50 times by the ★ arm in
all five languages. Every implementation prints `2000 tournaments of
100, 50 rounds: checksum 122312815`.

BENCHTAB

## Verification

All five arms print the same output as `champion.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The bits arm was written with `(words[0].count_ones() +
words[1].count_ones()) as i64`, as Rust needs, `count_ones` giving a
`u32` there. The check flagged the cast as redundant: Kāra's
`count_ones` already gives an `i64`. Its fix removed the cast and left
the parentheses. The other arms checked clean as written.

LeetCode's Rust template took 11 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `|&j|` and `|&x|` lost their `&`; `Solution::` took
`.`, and the `as i64` widening the answer was dropped as lossless. The
`unwrap() as i32` stayed, a narrowing from the `i64` index.
