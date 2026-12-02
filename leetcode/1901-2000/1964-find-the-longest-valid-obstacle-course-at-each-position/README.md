# 1964. Find the Longest Valid Obstacle Course at Each Position

You want to build some obstacle courses. You are given a 0-indexed
integer array `obstacles` of length `n`, where `obstacles[i]` describes
the height of the `i`th obstacle. For every index `i` between `0` and
`n - 1` (inclusive), find the length of the longest obstacle course in
`obstacles` such that: you choose any number of obstacles between `0`
and `i` inclusive; you must include the `i`th obstacle in the course;
you must put the chosen obstacles in the same order as they appear in
`obstacles`; and every obstacle (except the first) is taller than or the
same height as the obstacle immediately before it. Return an array `ans`
of length `n`, where `ans[i]` is the length of the longest obstacle
course for index `i` as described above.

```
obstacles = [1,2,3,2]      ->  [1,2,3,3]
obstacles = [2,2,1]        ->  [1,2,1]
obstacles = [3,1,5,6,4,2]  ->  [1,1,2,3,2,2]
```

**Constraints:** `n == obstacles.length`; `1 <= n <= 10^5`; `1 <=
obstacles[i] <= 10^7`.

The arms are `fn longest_obstacle_course_at_each_position(obstacles:
Vec[i64]) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `longest_obstacle_course_at_each_position.kara` ★ | `tails[k]` the smallest last height of a course of `k + 1` obstacles so far; each obstacle goes after the courses whose last height is at most its own, found by a binary search written out for the first tail above it, which it replaces or which it adds. O(n log n) |
| `longest_obstacle_course_at_each_position_partition.kara` | the ★ arm's tails, each obstacle's place found by `partition_point(\|t\| t <= x)`. O(n log n) |
| `longest_obstacle_course_at_each_position_fenwick.kara` | the heights sorted and deduplicated and ranked by `partition_point`, and a Fenwick tree of the longest course ending at each rank, read as a prefix maximum with `i & -i`. O(n log n) |
| `longest_obstacle_course_at_each_position_segment.kara` | the heights ranked by `binary_search`, and a segment tree kept bottom-up in one list, of the longest course ending at each rank, read over the ranks up to an obstacle's own. O(n log n) |
| `longest_obstacle_course_at_each_position_solution.kara` | a Rust solution as LeetCode's Rust users write it (`partition_point` over the tails in `i32`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`[1, 2, 3,
3] [1, 2, 1] [1, 1, 2, 3, 2, 2]`); four edges, one obstacle, all the
same height, falling, and a repeat that extends a course (`[1] [1, 2, 3,
4] [1, 1, 1, 1] [1, 2, 2, 3]`); the constraints' most, 10^5 obstacles of
heights up to 10^7, rising, falling and random, each answer's last
length and its fold (`the most: 100000/743978544 1/461917944
597/959563083`); and 3000 random cases of 1 to 12 obstacles of heights 1
to 5 (`3000 random cases: longest 9, checksum 928937343`).
`longest_obstacle_course_at_each_position.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every choice of
earlier obstacles tried, agrees with it on 20000 random cases of up to
10 obstacles. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms check clean as first written, `i & -i`
on `i64` and `heights.binary_search(x).unwrap()` among them; the harness
took three machine fixes, a `.clone()` handed to a borrowing parameter
dropped each time (W0300). The Rust solution takes 16 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added; `Vec<i32>` to
`Vec[i32]`; `Vec::new()` and `Vec::with_capacity` to `Vec.new()` and
`Vec.with_capacity`; the patterns `&x` and `|&t|` to `x` and `|t|`; and
in the adapter, `Solution::` to `Solution.`. Its `(idx + 1) as i32`,
which narrows, stands as written. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: for each `i`, every choice of obstacles among the earlier
ones tried with the `i`th, in their order, and the most in a choice
whose heights never fall. It runs 2000 random cases of 1 to 8 obstacles
of heights 1 to 5. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the heights moved by an increasing map, `3h + 7`, give the same answer |
| P3 | the last obstacle dropped drops the last answer and keeps the rest |
| P4 | each answer is one more than the longest of the earlier obstacles no higher, or 1 |
| P5 | an obstacle above every other added at the end ends a course one longer than the longest, and keeps the rest |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 142423956,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. One first
edit survived as equivalent, and the table holds the second edit tried
in its place: the solution's replaced tail set to `tails[idx].min(x)`,
since the tail `partition_point` finds is always above `x`.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the search's first tail at or above the obstacle taken, not above it | P1 1277, P4 1277, P6 5108 |
| M2 | ★: each answer the number of tails, not the obstacle's place | P1 846, P4 846, P6 3384 |
| M3 | partition: the first tail at or above the obstacle taken | P1 1277, P4 1277, P6 1277 |
| M4 | partition: a tail never replaced, only added | P1 931, P4 931, P6 931 |
| M5 | fenwick: the obstacle's own rank left out of the read | P1 1277, P4 1277, P6 1277 |
| M6 | fenwick: a longer course at a rank overwritten by a shorter one | P1 244, P3 30, P4 244, P5 367, P6 244 |
| M7 | segment: the obstacle's own rank left out of the read | P1 1277, P4 1277, P6 1277 |
| M8 | segment: a parent given its left child only | P1 1028, P3 222, P4 1028, P5 1130, P6 1028 |
| M9 | solution: the first tail at or above the obstacle taken | P1 1277, P4 1277, P6 1277 |
| M10 | solution: a replaced tail set one above the obstacle | P1 693, P4 693, P6 693 |

## Benchmarks

The bench draws ten lists of 10^5 random heights of 1 to 10^7 once, and
makes 50 calls of the ★ arm, each on the list the checksum so far picks,
every length of the answer folded into the checksum. Kāra, Rust, Go and
Python grow the tails and the answer as lists; C writes them into arrays
allocated for each call. Every implementation prints `50 calls: checksum
741197879`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.29 s against Rust's 0.31 s (0.30 s with
overflow checks on), C's 0.33 s and Go's 0.52 s; Python takes 5.4 s.
