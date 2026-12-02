# 3175. Find The First Player to win K Games in a Row

A competition consists of `n` players numbered from `0` to `n - 1`. You
are given an integer array `skills` of size `n` and a positive integer
`k`, where `skills[i]` is the skill level of player `i`. All integers in
`skills` are unique. All players are standing in a queue in order from
player `0` to player `n - 1`. The first two players in the queue play a
game, and the player with the higher skill level wins. After the game,
the winner stays at the beginning of the queue, and the loser goes to
the end of it. The winner of the competition is the first player who
wins `k` games in a row. Return the initial index of the winning player.

```
skills = [4, 2, 6, 3, 9], k = 2  ->  2
skills = [2, 5, 4],       k = 3  ->  1
```

**Constraints:** `n == skills.length`, `2 <= n <= 10^5`,
`1 <= k <= 10^9`, `1 <= skills[i] <= 10^6`, all of `skills` unique.

## Approaches

The player in front only changes when a stronger one reaches it, so
only a player stronger than everyone before it ever leads, and it keeps
winning until the next stronger player arrives; the strongest, once in
front, never loses.

| file | mechanism |
|---|---|
| `winner.kara` ★ | one pass with the front player and its streak: each newcomer either takes the front, with one win, or adds a win; the first streak to reach `k` ends it, else the strongest wins. O(n) |
| `winner_queue.kara` | the games played out on a `VecDeque` of indices, the loser sent to the back; `k` capped at `n - 1`, which only the strongest can reach, so the games end within about `2 n`. O(n) |
| `winner_stack.kara` | each index's next stronger player from a monotonic stack; a record holder's streak is one for taking the front (none for player 0) plus the weaker players before the next stronger one. O(n) |
| `winner_records.kara` | the record holders collected with `scan` and `filter_map`, an end marker `n` pushed, and each neighbouring pair from `windows(2)` giving the first one's streak. O(n) |
| `winner_solution.kara` | a Rust solution as LeetCode's Rust users write it: the same one pass with `i` and `cnt`, breaking at `cnt == k`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[1, 5]` with `k = 1`, the stronger second player; `[3, 1, 2, 4]`
with `k = 2`, player 0 winning both games before the strongest is met;
ten players in rising order with `k = 10^9`, which only the last can
win); three arrays of 100000 skills, the constraints' longest, rising
with `k = 10^9`, falling with `k = 1`, and shuffled with `k = 40`; then
20000 random arrays of 2 to 40 distinct skills with `k` from 1 to 45,
folded into a checksum. `winner.py` mirrors the ★ arm, and its output is
byte-identical.

```
[2, 1, 1, 0, 9]
99999 0 104
20000 random arrays: index sum 156723, checksum 985648846
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the queue is a `Vec` of indices, the first two removed
and put back game by game, the winner in front and the loser at the end,
until a streak reaches `k`. It draws 2000 random arrays of 2 to 8
distinct skills with `k` from 1 to 10, all before any arm answers.

| | property |
|---|---|
| P1 | the index is the literal reading's |
| P2 | every skill `v` made `3 v + 1`, which keeps every game's winner: the same index |
| P3 | `k` made `n`, more than any but the strongest can win: the index of the strongest |
| P4 | `k` one more: a winner at least as strong |
| P5 | the winner is stronger than every player before it |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, index sum 3291: checksum
615287284, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same queue played
out with list slices, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M4 first sent the stronger newcomer to the
back while the weaker player kept the front with its streak restarted,
so when that player was not the strongest its streak could fall short
of k forever and the games never ended; it was swapped for a stronger
newcomer's streak not restarted.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a new front's streak started at none | P1 64, P6 64 |
| M2 | ★: the first player returned when no streak reaches k | P1 1018, P3 1481, P4 127, P6 1018 |
| M3 | queue: k capped at n - 2 | P1 282, P3 323, P6 282 |
| M4 | queue: a stronger newcomer's streak not restarted | P1 53, P6 53 |
| M5 | stack: no win counted for taking the front | P1 64, P6 64 |
| M6 | stack: the strongest needing k wins as well | P1 1381, P3 2000, P4 1580, P5 1381, P6 1381 |
| M7 | records: no end marker after the last record | P1 1808, P3 2000, P4 1902, P5 1808, P6 1808 |
| M8 | records: the next record counted as a win | P1 206, P6 206 |
| M9 | solution: a new front's count started at none | P1 64, P6 64 |
| M10 | solution: the weaker newcomer taking the front | P1 2000, P3 2000, P4 1481, P5 1425, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 20 arrays of the skills 1 to 100000, the
constraints' longest, shuffled, all drawn before any is answered, each
answered for `k = 1, 2, 4, ... 2^29`, the larger ones scanning the whole
array, in all five languages. Every implementation prints `20 arrays of
100000 skills, 30 values of k: index sum 13937402, checksum 749077907`.

BENCHTAB

## Verification

All five arms print the same output as `winner.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The records arm was first written as Rust would: `scan` returning
`Some(Some(i))` with `*best` updated through a reference, then
`.flatten()` over the `Option`s. Kāra's `scan` closure takes the state
by value and returns `Some((state, item))`, so it was rewritten that
way; `karac check` then refused `.flatten()` over `Option[i64]` items,
since `flatten` needs items that are themselves iterators, and `karac
fix` replaced it with `.filter_map(|v| v)`. Every other arm and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 11 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<i32>` and `Vec<i64>` became
`Vec[i32]` and `Vec[i64]`; in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&x|` lost its `&`, `Solution::` became `Solution.` and the
`as i64` on the result was dropped. The `i as i32`, `x as i32` and `k as
i32` casts were kept as written.
