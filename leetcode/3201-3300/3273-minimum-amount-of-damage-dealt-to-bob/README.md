# 3273. Minimum Amount of Damage Dealt to Bob

You are given an integer `power` and two integer arrays `damage` and
`health`, both having length `n`. Bob has `n` enemies, where enemy `i`
will deal Bob `damage[i]` points of damage per second while they are
alive (i.e. `health[i] > 0`). Every second, after the enemies deal
damage to Bob, he chooses one of the enemies that is still alive and
deals `power` points of damage to them. Determine the minimum total
amount of damage points that will be dealt to Bob before all `n`
enemies are dead.

```
power = 4, damage = [1, 2, 3, 4], health = [4, 5, 6, 8]  ->  39
power = 1, damage = [1, 1, 1, 1], health = [1, 2, 3, 4]  ->  20
power = 8, damage = [40], health = [59]                  ->  320
```

**Constraints:** `1 <= power <= 10^4`, `1 <= n == damage.length ==
health.length <= 10^5`, `1 <= damage[i], health[i] <= 10^4`.

## Approaches

Enemy `i` needs `t_i = ceil(health_i / power)` seconds of Bob's attacks,
and switching targets before one falls only delays it, so Bob fights
them one at a time in some order. Of two enemies next to each other in
the order, `i` first costs `d_j t_i` more and `j` first `d_i t_j` more,
so `i` goes first when `d_i t_j > d_j t_i`: the largest damage per
second of Bob's attacks first. The total is each enemy's damage times
the seconds that pass before it falls, at most `10^5 * 10^4 * 10^9`,
within `i64`.

| file | mechanism |
|---|---|
| `damage.kara` ★ | the indices sorted with `sort_by` on the cross-multiplied comparison, so that no division rounds; then each enemy's damage times the time elapsed when it falls. O(n log n) |
| `damage_heap.kara` | an `Enemy` struct with its own `PartialEq`, `Eq`, `PartialOrd` and `Ord`, larger when its damage per second is larger, popped from a max-first `PriorityQueue`. O(n log n) |
| `damage_float.kara` | the ratio as an `f64` key, sorted with `partial_cmp`: two different ratios of numbers up to `10^4` differ by far more than an `f64` rounds, and equal ratios cost the same in either order. O(n log n) |
| `damage_merge.kara` | a merge sort of my own on the cross-multiplied comparison, and the total counted the other way round: each enemy's seconds charged the damage of every enemy still standing. O(n log n) |
| `damage_solution.kara` | a Rust solution as LeetCode's Rust users write it: `idx.sort_by(|&a, &b| ..)` with `as i64` casts, and the damage still standing charged per enemy; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (equal ratios in another order, and a power past every health),
on one line; then 100000 enemies, the constraints' most, with powers 1,
37 and `10^4`, on one line; then 3000 random fights of 1 to 12 enemies,
folded into a sum and a checksum. `damage.py` mirrors the ★ arm, and
its output is byte-identical.

```
[39, 20, 320, 100, 14]
53361942157423009 1450902911433701 14974833462005
3000 random fights: damage sum 4479959, checksum 261650116
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every order in which Bob could fight the enemies, each
simulated second by second (every enemy still standing deals its
damage, then Bob hits the first one in his order that still stands for
`power`), and the least total over all orders. It draws 2000 random
fights of 1 to 6 enemies, damage from 1 to 9, health from 1 to 12 and
power from 1 to 4, so that ties in damage per second are common, all
before any arm answers.

| | property |
|---|---|
| P1 | the total is the literal reading's |
| P2 | the total lies between the sum of each enemy's damage times its own seconds and the sum of the damage times the sum of the seconds |
| P3 | the enemies in reverse order: the same total |
| P4 | every damage times 3: the total times 3 |
| P5 | a power past every health: the damage sorted largest first, each charged its place in that order |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 fights, damage sum 241319: checksum 62326315, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same fights, simulating every
`itertools.permutations` order, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the smallest damage per second fought first | P1 1621, P5 1586, P6 1621 |
| M2 | ★: each enemy charged before its own seconds pass | P1 2000, P2 1403, P5 2000, P6 2000 |
| M3 | heap: enemies ordered by damage times seconds | P1 1320, P3 157, P6 1320 |
| M4 | heap: the seconds rounded up one too many on an exact division | P1 1555, P2 213, P5 497, P6 1555 |
| M5 | float: the smallest ratio first | P1 1621, P5 1586, P6 1621 |
| M6 | float: the key a difference, not a ratio | P1 584, P3 471, P4 637, P6 584 |
| M7 | merge: enemies ordered by damage times seconds | P1 1323, P3 208, P6 1323 |
| M8 | merge: a fallen enemy's damage still counted | P1 1636, P5 1636, P6 1636 |
| M9 | solution: half a fallen enemy's damage still counted | P1 1636, P3 135, P4 1356, P5 1636, P6 1636 |
| M10 | solution: the enemies sorted by damage alone | P1 1016, P3 699, P6 1016 |

## Benchmarks

The bench runs the ★ arm on 100000 enemies, the constraints' most, with
damage and health from 1 to `10^4`, fought with 12 powers from 1 to
`10^4`, all drawn before any is answered, in all five languages. Each
sorts an index array with a comparator: C `qsort`, Rust `sort_by`, Go
`sort.SliceStable` and Python `sorted` with `cmp_to_key`. Every
implementation prints `100000 enemies, 12 powers: damage sum mod p
6127326863, checksum 355686683`, the sum of each total taken mod `10^9
+ 7`.

BENCHTAB

## Verification

All five arms print the same output as `damage.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★, heap and float arms checked clean as written: `sort_by` with
`(damage[b] * time[a]).cmp(damage[a] * time[b])` over an index vector; a
struct ordered by its own four trait impls in a max-first
`PriorityQueue`, popped by `while let Some(enemy)`; and
`b.0.partial_cmp(a.0).unwrap()` on tuples with an `f64` first. The merge
arm had one Rust habit of mine, `let (mut i, mut j) = (0, 0);`, which
`karac fix` turned into `let mut (i, j) = (0, 0);` (3 fixes counted);
`items[..middle].to_vec()` and `left[i..].iter().cloned()` passed as
written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 32 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<usize>` became `Vec[i64]`; `|&h|`, `|&d|`, `|&a, &b|`
lost their `&`; `.cmp(&(..))` lost its `&`; the `as i64` on `damage[b]`,
`damage[a]` and `damage[i]` went, an `i32` widening to `i64` implicitly
where it meets an `i64`; `0i64` lost its suffix; `for &i in &idx` became
`for i in ref idx`; and in the glue `&Vec<i64>` became `ref Vec[i64]`,
`|&d|` and `|&h|` lost their `&` and `Solution::` became `Solution.`.
The `as i64` on `(h + power - 1) / power` and on `d` in the sum stayed,
as did the closure's `sort_by`.
