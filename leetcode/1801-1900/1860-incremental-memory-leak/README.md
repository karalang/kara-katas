# 1860. Incremental Memory Leak

You are given two integers `memory1` and `memory2` representing the
available memory in bits on two memory sticks. There is currently a
faulty program running that consumes an increasing amount of memory
every second. At the `i`th second (starting from 1), `i` bits of memory
are allocated to the stick with more available memory (or from the first
memory stick if both have the same available memory). If neither stick
has at least `i` bits of available memory, the program crashes. Return
an array containing `[crashTime, memory1crash, memory2crash]`, where
`crashTime` is the time (in seconds) when the program crashed and
`memory1crash` and `memory2crash` are the available bits of memory in
the first and second sticks respectively.

```
memory1 = 2, memory2 = 2     ->  [3,1,0]
memory1 = 8, memory2 = 11    ->  [6,0,4]
```

**Constraints:** `0 <= memory1, memory2 <= 2^31 - 1`.

The arms are `fn mem_leak(memory1: i64, memory2: i64) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `mem_leak.kara` ★ | the leak followed second by second, `i` bits taken each second from the stick with more free, the first on a tie, until even that one has fewer than `i`. O(sqrt(m)) for `m` the bits on both |
| `mem_leak_turns.kara` | two phases, each counted rather than followed: while the gap is at least the next `i`, the larger stick takes every step, the most `k` with `k(k + 1) / 2` within the gap; then the sticks take turns, the larger, or the first on a tie, taking `k + 1, k + 3, ..` and the other `k + 2, k + 4, ..`, and the turns each can afford are found by halving over a cost passed as an `Fn`. O(log m) |
| `mem_leak_skip.kara` | the first phase jumped over at once by an `f64` square root set right by a step either way, then the rest followed second by second. O(sqrt(m)) at worst |
| `mem_leak_ordered.kara` | the sticks kept as a struct of the one with more free, the one with less, and which of them is the first, put back in order after each step. O(sqrt(m)) |
| `mem_leak_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm's loop as `while i <= m1.max(m2)` over `i32`s), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[3,1,0]
[6,0,4]`); six edges, both sticks empty, one bit on either side, equal
sticks of 3, a gap the first phase exactly closes, and the second stick
far larger (`[1,0,0] [2,0,0] [2,0,0] [3,2,1] [4,0,0] [45,5,10]`); the
constraints' most, 2^31 - 1 bits on both, on the first alone and on the
second alone (`the most: [92681,88047,41707] [65536,32767,0]
[65536,0,32767]`); and 3000 random cases, every third with both sticks
from 0 to 50 and the rest with both up to 2^31 - 1 (`3000 random cases:
checksum 280025277`). `mem_leak.py` mirrors the ★ arm, and its output is
byte-identical. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, skip and ordered arms and the harness check clean
as first written. The turns arm was first written with Rust's `let (mut
lead, mut other) = ..`, which `karac check` refuses (E0001), and `karac
fix` made it Kāra's `let mut (lead, other) = ..`. Its first draft also
left a tie after the first phase with the larger stick, which the Python
oracle caught before it was compiled. The Rust solution takes 8 fixes by
`karac fix`'s count, and its diff is: `struct Solution {}` added;
`Vec<i32>` to `Vec[i32]`; `let (mut m1, mut m2)` to `let mut (m1, m2)`;
`vec![i, m1, m2]` to `[i, m1, m2]`; and in the harness, `Solution::` to
`Solution.`. The solution takes and gives `i32`s, so its harness narrows
each stick and widens the answer. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: at second `i` the program crashes if neither stick has `i`
bits free, and otherwise `i` bits go to the stick with more free, the
first on a tie. It runs 2000 random cases, every other one with both
sticks from 0 to 60 and the rest with both up to 10^7. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the sticks swapped crash at the same second with the same two amounts left, in either order |
| P3 | what was taken is 1 + 2 + .. up to the second before the crash |
| P4 | at the crash, neither stick has as many bits as the crash second, and neither is below 0 |
| P5 | one more bit on either stick never crashes sooner |
| P6 | the ★ arm's answer |

P2 was first written as the amounts left swapped too, which failed on
every arm in 820 checks: a tie part way through hands the next step to
the first stick, which is the other stick once they are swapped. Over
sticks from 0 to 299, the crash second and the two amounts are the same
either way, so P2 asks only that. `karac check` passes the differential
as first written. All 60,000 checks pass on every arm: `2000 cases:
checksum 313787158, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a tie handed to the second stick | P1 188, P6 752 |
| M2 | ★: the first stick taken as short when it has exactly `i` | P1 82, P2 155, P4 82, P5 34, P6 328 |
| M3 | turns: a tie after the first phase left with the larger stick | P1 86, P6 86 |
| M4 | turns: the larger stick's last turn not counted when the other runs short | P1 912, P3 912, P4 818, P6 912 |
| M5 | skip: the step after the first phase taken from `k`, not `k + 1` | P1 1976, P3 1976, P6 1976 |
| M6 | skip: the steps stopped when the larger stick has exactly `i` | P1 184, P4 184, P5 5, P6 184 |
| M7 | ordered: a tie put the second stick in front | P1 164, P6 164 |
| M8 | ordered: the steps stopped when the stick in front has exactly `i` | P1 189, P4 189, P6 189 |
| M9 | solution: a tie handed to the second stick | P1 188, P6 188 |
| M10 | solution: the steps stopped when the smaller stick runs short | P1 1849, P4 1849, P6 1849 |

## Benchmarks

The bench builds 1000 pairs of sticks of up to 2^31 - 1 bits once and
makes 6000 calls of the ★ arm, each call's pair drawn from the checksum
so far. Each call follows up to about 92,000 seconds. It checks clean as
first written. Every implementation prints `6000 calls: checksum
388469459`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.19 s against Rust's 0.18 s (0.26 s with overflow checks
on), C's 0.16 s and Go's 0.18 s; Python takes 16.7 s.
