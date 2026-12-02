# 3028. Ant on the Boundary

An ant is on a boundary. It sometimes goes **left** and sometimes
**right**.

You are given an array of **non-zero** integers `nums`. The ant starts
reading `nums` from the first element of it to its end. At each step,
it moves according to the value of the current element:

- If `nums[i] < 0`, it moves **left** by `-nums[i]` units.
- If `nums[i] > 0`, it moves **right** by `nums[i]` units.

Return *the number of times the ant **returns** to the boundary.*

**Notes:**

- There is an infinite space on both sides of the boundary.
- We check whether the ant is on the boundary only after it has moved
  `|nums[i]|` units. In other words, if the ant crosses the boundary
  during its movement, it does not count.

```
nums = [2, 3, -5]      ->  1
nums = [3, 2, -3, -4]  ->  0
```

**Constraints:** `1 <= nums.length <= 100`; `-10 <= nums[i] <= 10`;
`nums[i] != 0`.

## Approaches

| file | mechanism |
|---|---|
| `ant.kara` ★ | the ant's place kept as a running sum, and a return counted whenever a whole move ends on the boundary; a move that only passes over it ends elsewhere and is not counted. O(n) |
| `ant_scan.kara` | the walk as an iterator: `scan` carries the place and yields it after each move, and `filter` with `count` keeps the moves that end on the boundary. O(n) |
| `ant_prefix.kara` | the prefix sums written out first, one place per move after the start, then the zeros among `places[1..]` counted. O(n) |
| `ant_visits.kara` | every place a move ends on tallied in a `Map`, written through `visits[place] = ..`, and the answer is the boundary's tally, 0 when the ant never ends a move there. O(n) |
| `ant_solution.kara` | a Rust solution as LeetCode's Rust users write it: one `fold` over `nums.iter()` carrying the place and the count as a tuple, `|(s, c), &x|`, and `.1` taken at the end, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100 steps,
LeetCode's most, back and forth by 10, then 50 out and 50 back; then
the returns counted and a checksum over 20000 random walks of 1 to 100
steps, each 1 to 1, 3 or 10 long, either way. `ant.py` mirrors the ★
arm and its output is byte-identical.

```
1 0
50 1
20000 random walks: 47705 returns, checksum 876591122
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the ant walked one unit at a time, `|nums[i]|` units in
the sign's direction for each move, and the boundary checked only once
the whole move is made. It draws 2000 random walks of 1 to 12 steps,
each 1 to 1, 2 or 4 long, either way, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every step turned the other way: the same answer |
| P3 | every step doubled: the same answer |
| P4 | the walk followed by its way back, its steps reversed and turned: twice the answer, less one if the walk ended on the boundary, plus one for the end of the way back |
| P5 | 0 <= the answer <= n / 2, as a return takes two moves at least |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 walks, 1449 returns: checksum 720693777,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same walks gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a move that passes over the boundary counted too | P1 392, P5 27, P6 392 |
| M2 | ★: the boundary checked before each move, not after | P1 1814, P4 1814, P5 251, P6 1814 |
| M3 | scan: the place before each move yielded | P1 1814, P4 1814, P5 251, P6 1814 |
| M4 | scan: any place left of the boundary counted | P1 1394, P2 1893, P4 898, P5 1057, P6 1394 |
| M5 | prefix: the start counted as a return | P1 2000, P4 2000, P5 343, P6 2000 |
| M6 | prefix: each place taken as the move alone | P1 936, P4 1814, P6 936 |
| M7 | visits: a place's tally set to 1, not raised | P1 363, P4 936, P6 363 |
| M8 | visits: a boundary never reached read as one return | P1 1064, P4 1064, P5 174, P6 1064 |
| M9 | solution: the place before the move compared | P1 1814, P4 1814, P5 251, P6 1814 |
| M10 | solution: the count started at 1 | P1 2000, P4 2000, P5 343, P6 2000 |

## Benchmarks

The bench draws 100000 walks of 100 steps, LeetCode's most, each 1 to
3 long either way, all first, then answers each 20 times by the ★ arm
in all five languages, every answer folded into the checksum. Every
implementation prints `100000 walks of 100 steps, 20 rounds: checksum
513414201`.

BENCHTAB

## Verification

All five arms print the same output as `ant.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `scan` with a
closure returning `Some((state, item))`, `places[1..].iter()`, and
`visits[place] = visits.get(place).cloned().unwrap_or(0) + 1`, a write
through the index that inserts a missing key. The differential first
asked whether a walk ends home with Rust's `nums.iter().sum::<i64>()`,
written with Kāra's brackets as `sum::[i64]()`; the check refused the
turbofish (E0001), and `karac fix` took it off, leaving
`nums.iter().sum() == 0`, which checks clean.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`, the `&Vec<i64>` parameter `ref Vec[i64]`, the `&x` in
the fold's closure and the wrapper's `|&x|` lost their `&`,
`Solution::` took `.` and the final `as i64` went. The `fold` over a
tuple destructured in the closure's parameter, with `.1` read off the
result, passed as written.
