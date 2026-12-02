# 1848. Minimum Distance to the Target Element

Given an integer array `nums` (0-indexed) and two integers `target` and
`start`, find an index `i` such that `nums[i] == target` and
`abs(i - start)` is minimized. Note that `abs(x)` is the absolute value
of `x`. Return `abs(i - start)`. It is guaranteed that `target` exists
in `nums`.

```
nums = [1,2,3,4,5], target = 5, start = 3                    ->  1
nums = [1], target = 1, start = 0                            ->  0
nums = [1,1,1,1,1,1,1,1,1,1], target = 1, start = 0          ->  0
```

**Constraints:** `1 <= nums.length <= 1000`, `1 <= nums[i] <= 10^4`, `0
<= start < nums.length`, `target` is in `nums`.

The arms are `fn get_min_distance(nums: Slice[i64], target: i64, start:
i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `get_min_distance.kara` ★ | the places at each distance from `start` looked at in turn, nearest first, one step either way, so the first place holding `target` is the answer. O(answer) |
| `get_min_distance_scan.kara` | one chain: every place `enumerate`d, those holding `target` kept by `filter`, each `map`ped to its distance from `start`, and the `min` taken. O(n) |
| `get_min_distance_search.kara` | the places holding `target` gathered in order, and `partition_point` finding the first at or after `start`, so the nearest is that one or the one before it. O(n) |
| `get_min_distance_sides.kara` | two walks out from `start`, one each way, each giving the nearest place holding `target` on its side as an `Option`, and a `match` on the pair taking the nearer. O(n) |
| `get_min_distance_solution.kara` | a Rust solution as LeetCode's Rust users write it (every place walked, the least distance kept from `i32::MAX`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 0 0`);
six edges, the target at the start, only at the far left and only at the
far right of a long list, once on each side with the left nearer and
with the right nearer, and the start at the last place (`0 5 5 2 2 3`);
the constraints' most, 1000 numbers up to 10^4 with the target once at
the far end, and 1000 numbers drawn from 1 to 10^4 with each start asked
in turn and the answers summed (`the most: 999 298640`); and 3000 random
cases of 1 to 20 numbers from 1 to 6 (`3000 random cases: checksum
441671430`). `get_min_distance.py` mirrors the ★ arm, and its output is
byte-identical. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 6 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<i32>` to `Vec[i32]`; `i32::MAX` to
`i32.MAX`; the pattern `(i, &n)` to `(i, n)`; and the harness's
`wide.clone()` to `wide`, since the parameter only borrows it. The
solution takes and gives `i32`s, so its harness narrows each list. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every place looked at, and of those holding the target, the
least distance from `start`. It runs 2000 random cases of 1 to 12
numbers from 1 to 4, the target one of them and the start any place.
Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a place that far from `start`, on one side or the other, holds the target |
| P3 | no place nearer than the answer holds the target |
| P4 | the list reversed, with the start at its mirrored place, gives the same answer |
| P5 | the target put after the last place gives the nearer of the answer and that new place |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 963698567, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The ★ arm
returns only when it finds the target, so an edit that makes it miss one
would loop for ever; its two edits change what it returns or what it
takes instead. Three first choices were replaced: the search arm's place
found with `<=` in place of `<` survived as an equivalent (a place at
`start` is then the one before, still at a distance of 0), the sides
arm's left walk starting one place left of `start` survived too (the
right walk still looks at `start`), and the search arm skipping a lone
place on the left overflowed `i64.MAX` in P5 rather than failing a
property.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a place on the left counted one step farther | P1 1524, P2 943, P3 1524, P4 997, P5 137, P6 6096 |
| M2 | ★: any number at least the target taken on the right | P1 598, P2 598, P4 63, P6 2392 |
| M3 | scan: the last place holding the target taken | P1 799, P3 799, P4 1265, P5 1736, P6 799 |
| M4 | scan: the farthest place taken | P1 1323, P3 1323, P5 1814, P6 1323 |
| M5 | search: the nearest place on the right counted one step farther | P1 1357, P2 842, P3 1357, P4 997, P5 127, P6 1357 |
| M6 | search: the farthest place on the left taken, not the nearest | P1 265, P3 265, P4 513, P6 265 |
| M7 | sides: the right side counted one step farther when the left has none | P1 360, P2 256, P3 360, P4 742, P6 360 |
| M8 | sides: the left side always taken when both have one | P1 116, P3 116, P4 255, P5 157, P6 116 |
| M9 | solution: any number at least the target taken | P1 630, P2 630, P6 630 |
| M10 | solution: the distance's sign kept | P1 1134, P2 1134, P4 1606, P6 1134 |

## Benchmarks

The bench builds one list of 1000 numbers from 1 to 100 once and makes
2 * 10^6 calls of the ★ arm, each call's target and start drawn from the
checksum so far. Each call is handed a view of the list, not a copy, in
every language. It checks clean as first written. Every implementation
prints `2000000 calls: checksum 340826379`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.20 s against Rust's 0.15 s (0.20 s with overflow checks
on), C's 0.14 s and Go's 0.15 s; Python takes 11.6 s.
