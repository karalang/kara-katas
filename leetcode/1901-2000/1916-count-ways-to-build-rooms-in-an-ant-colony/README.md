# 1916. Count Ways to Build Rooms in an Ant Colony

You are an ant tasked with adding `n` new rooms numbered `0` to `n - 1`
to your colony. You are given the expansion plan as a 0-indexed integer
array of length `n`, `prevRoom`, where `prevRoom[i]` indicates that you
must build room `prevRoom[i]` before building room `i`, and these two
rooms must be connected directly. Room `0` is already built, so
`prevRoom[0] = -1`. The plan is such that once all the rooms are built,
every room will be reachable from room `0`. You can only build one room
at a time, and you can travel freely between rooms you have already
built only if they are connected. You can choose to build any room as
long as its previous room is already built. Return the number of
different orders you can build all the rooms in, modulo `10^9 + 7`.

```
prevRoom = [-1,0,1]        ->  1     0 -> 1 -> 2
prevRoom = [-1,0,0,1,2]    ->  6     0 -> 1 -> 3 -> 2 -> 4, and five more
```

**Constraints:** `n == prevRoom.length`, `2 <= n <= 10^5`, `prevRoom[0]
== -1`, `0 <= prevRoom[i] < n` for all `1 <= i < n`, and every room is
reachable from room `0` once all the rooms are built.

The arms are `fn ways_to_build_rooms(prev_room: Vec[i64]) -> i64`. The
plan is a tree rooted at room `0`, and an order is a labelling of it in
which each room comes after its parent.

## Approaches

| file | mechanism |
|---|---|
| `ways_to_build_rooms.kara` ★ | of the `n!` orders of the rooms, a room comes first within its own subtree in one of every `size` of them, independently of the others, so the count is `n!` over the product of the subtree sizes; the sizes summed in reverse breadth-first order and the product inverted by Fermat's little theorem. O(n) |
| `ways_to_build_rooms_combine.kara` | each subtree's orders from its children's by a recursive walk: the room first, then its children's orders interleaved, `(size - 1)!` over the product of the children's sizes' factorials ways, from tables of factorials and their inverses. O(n) |
| `ways_to_build_rooms_linear.kara` | `n!` times the inverse of each size, the inverses of 1 to n by the recurrence `inv[i] = -(MOD / i) * inv[MOD % i]` and the sizes by a walk with a stack of its own. O(n) |
| `ways_to_build_rooms_leaves.kara` | no lists of children: each room's children only counted, the leaves taken first and a room taken once its last child is, its size then added to its parent's. O(n) |
| `ways_to_build_rooms_solution.kara` | a Rust solution as LeetCode's Rust users write it (factorials, a `pow` declared inside the method, sizes by a stack walk), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`1 6`); six
edges, one room, four rooms off the first, a chain of five, a chain of
five whose rooms come in falling order, two chains of three off the
first, and a full binary tree of seven (`1 24 1 1 20 80`); the
constraints' most, 10^5 rooms as a tree at random, a chain whose rooms
come in falling order, every room off the first, and a full binary tree
(`the most: 566131573 1 867184586 216475141`); and 3000 random trees of
1 to 10 rooms (`3000 random cases: 851 with one order, checksum
684711532`). A tree at random puts the rooms other than `0` in a random
order, and builds each off a room at random placed before it, so a
room's previous room may have a larger number. `ways_to_build_rooms.py`
mirrors the ★ arm, and its output is byte-identical; Python's count of
every build order agrees with it on 5000 more random trees of 1 to 8
rooms. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`; the combine arm's walk
recurses 10^5 deep on the chain, under each.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 32 fixes by `karac fix`'s count, and its diff
is: the `fn pow(mut b: i64, mut e: i64, m: i64)` declared inside the
method moved above it, as Kāra has no nested items, with `let mut b = b;
let mut e = e;` at its start, as a parameter's mode is written in its
type; `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`;
`vec![vec![]; n]` to `Vec.filled(n, Vec.new())`, `vec![1i64; n + 1]` to
`Vec.filled(n + 1, 1)` and `vec![0usize]` to `[0]`;
`Vec::with_capacity(n)` to `Vec.with_capacity(n)`; `prev_room[i] as
usize` to `prev_room[i]` and `i as i64` to `i`, as an index is an `i64`;
`for &v in &children[u]` to `for v in ref children[u]`, and the same for
`order` and `size`; `1i64` to `1`; and in the harness, `Vec<i64>` to
`Vec[i64]`, `|&x|` to `|x|`, `Solution::` to `Solution.`, and the
answer's `as i64` dropped. The solution takes `i32`s, so its harness
narrows the list. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every build order tried room by room, a room built next when
it is not built and its previous room is. It runs 2000 random trees of 1
to 8 rooms. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the rooms other than `0` renumbered at random have as many orders |
| P3 | a new room off room `0` goes in any of `n` places after it, so the count is `n` times as large |
| P4 | a new first room, with the old room `0` its only room off it, changes nothing |
| P5 | at least one order and at most `(n - 1)!`, every room off the first |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 113977574, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: (n - 1)! in place of n! | P1 1743, P3 2000, P4 2000, P5 1599, P6 6972 |
| M2 | ★: each room adding one to its parent's size, not its whole subtree | P1 1310, P3 1310, P4 1743, P5 255, P6 5240 |
| M3 | combine: the children's orders not interleaved, only multiplied | P1 1310, P3 10, P4 1743, P5 888, P6 1310 |
| M4 | combine: each child's size taken one smaller in the interleaving | P1 1310, P4 1743, P6 1310 |
| M5 | linear: the inverses' recurrence without its minus sign | P1 959, P3 2000, P4 1005, P5 959, P6 959 |
| M6 | linear: the walk entering every other child | P1 1324, P2 518, P3 1743, P4 1324, P5 541, P6 1324 |
| M7 | leaves: each child taking two off its parent's count | P1 1743, P2 70, P3 2000, P4 2000, P5 1646, P6 1743 |
| M8 | leaves: (n - 1)! in place of n! | P1 1743, P3 2000, P4 2000, P5 1599, P6 1743 |
| M9 | solution: each room adding one to its parent's size | P1 1310, P3 1310, P4 1743, P5 255, P6 1310 |
| M10 | solution: each size taken one larger | P1 2000, P3 2000, P4 2000, P5 1989, P6 2000 |

## Benchmarks

The bench builds 20 trees of 10^5 rooms at random, the constraints'
most, once, and makes 200 calls of the ★ arm, each call's tree drawn
from the checksum so far. Each call is handed the list itself, not a
copy, and builds its lists of children; C, which has no growable list,
keeps each room's children as a run of one array, found by counting them
first. It checks clean as first written. Every implementation prints
`200 calls: checksum 436573718`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 1.3 s against Rust's 1.1 s (1.1 s with overflow checks on),
C's 0.62 s and Go's 2.2 s; Python takes 24.6 s.
