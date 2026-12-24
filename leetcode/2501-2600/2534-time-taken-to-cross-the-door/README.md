# 2534. Time Taken to Cross the Door

There are `n` persons numbered `0` to `n - 1` and a door.
Each person crosses once, taking one second; only one
person crosses per second. `arrival[i]` is when person
`i` reaches the door (non-decreasing in `i`) and
`state[i]` is `0` if they want to enter, `1` if they want
to exit. When two or more want the door in the same
second: if the door was unused in the previous second,
exiters go first; if it was used for entering, enterers
go first; if for exiting, exiters go first; within one
direction the smallest index goes first. A person may
arrive and wait. Return `answer[i]`, the second person
`i` crosses.
Constraints: `n == arrival.length == state.length`,
`1 <= n <= 10^5`, `0 <= arrival[i] <= n`, `arrival`
non-decreasing, `state[i]` is `0` or `1`.

```
arrival = [0,1,1,2,4], state = [0,1,0,0,1]  ->  [0,3,1,2,4]
arrival = [0,0,0],     state = [1,0,1]      ->  [0,2,1]
```

In the first, person 0 enters at `t = 0`; at `t = 1`
person 1 wants to exit and person 2 to enter, and since
the door was used for entering the previous second,
person 2 enters, and likewise person 3 at `t = 2`, so
person 1 only exits at `t = 3` and person 4 at `t = 4`.
In the second, the door was idle before `t = 0`, so the
exiters go first -- person 0, then person 2 (the door
having just been used for exiting) -- and person 1
enters last at `t = 2`. The two rules that do the work
are that the preferred direction is sticky while the
door stays busy, and that an idle second resets the
preference to exit. An empty input, outside the stated
constraints, answers an empty array in all arms so the
harnesses can exercise it.

Each arm is `fn time_taken(arrival: Vec[i64],
state: Vec[i64]) -> Vec[i64]` (the solution arm as
`Solution.time_taken`; the brute arm as
`time_taken_brute`).

## Approaches

| file | mechanism |
|---|---|
| `time_taken.kara` ★ | event-driven two-queue simulation: waiting enterers/exiters in their own Vec queues read through head indices (front pop O(1), nothing shifts), `pref` the favoured direction (previous second's, or exit after idle); when both queues are empty the clock jumps straight to the next arrival and `pref` resets to exit, so the loop body runs once per person. O(n) |
| `time_taken_solution.kara` | the Solution template's arm: second-by-second simulation with two `VecDeque` queues indexed by direction, `q[state[i]]` on enqueue and `q[st]` on dequeue, `st` resetting to exit on idle seconds, which it ticks through one at a time. O(n + max arrival), and `arrival[i] <= n` keeps that O(n) |
| `time_taken_brute.kara` | the rules literally, no queues: `ans` starts at -1, and every second rescans the whole array for the smallest-index waiter in the preferred direction (exit when the previous second was idle or exiting), else the other direction, else the second is idle. O(n * (n + max arrival)), harness keeps n <= 12 |
| `differential.kara` | the three arms against a single waiting-list oracle (arrivals appended, first preferred waiter picked, list rebuilt without them), seven more properties |

Probing notes: everything idiomatic works as written,
no feature gap found. `Vec[VecDeque[i64]]` queues index
directly by direction -- `q[state[i]].push_back(i)` and
`q[st].pop_front().unwrap()` check and run, as do
`q[0].is_empty()`. `Vec.filled(n, 0)` builds the answer
(the `[0; n]` literal is an `Array`, and the checker's
`error[E0200]` says so and names `Vec.filled` as the
fix). `break` leaves the brute arm's rescan at the first
match, a tuple return `(Vec[i64], Vec[i64])` carries the
harness's random case, `arrival[i].max(clock + 1)` and
the harness's `map`/`collect`/`join` shown line work as
in the template kata.

The three arms print the same 3 lines: the examples
above, a lone enterer, a lone exiter arriving at the
constraint extreme `arrival = n = 1`, the empty input,
all-enter and all-exit bursts, an idle gap resetting
the preference to exit (`[0,2,2]`/`[0,0,1]` ->
`0,3,2`), an exiter jumping the queue on the idle
preference, everyone arriving at `arrival = n = 3`,
one person per second, an enter chain behind an
initial exiter, an idle reset mid-stream, a late pair,
and a burst after an idle second (`0,3,1,2,4 |
0,2,1 | 0 | 1 |  | 0,1,2 | 0,1,2 | 0,3,2 | 1,0,2 |
4,3,5 | 0,1,2,3 | 1,0,2,3 | 0,3,2,4 | 3,2 |
0,1,4,3`); every case of 1..7 persons with arrivals
non-decreasing over `{0, 1, 2}` at every state pattern
(`big sweep: 7422 combos, 146154 time in all, checksum
246615876`); and 2000 random cases from the LCG (1..12
persons, arrival steps of 0..2 seconds so contention
and idle resets both occur, state a coin flip) (`2000
random cases: 58627 time in all, checksum 687901325`).
Every checksum folds in each crossing time via
`(check * 131 + got) % 1000000007`. `time_taken.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
the waiting-list oracle. 1500 random cases from the
harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the waiting-list oracle |
| P2 | nobody crosses before arriving, and no two persons share a second |
| P3 | shifting every arrival by 7 shifts every crossing by 7 |
| P4 | all-enter: index order, each crossing the later of arrival and previous crossing + 1 |
| P5 | all arrive at 0: exiters first in index order, then enterers in index order |
| P6 | appending a person arriving long after everyone crossed changes nothing for the rest, and they cross on arrival |
| P7 | first crossing at the earliest arrival; last at most last arrival + n - 1 |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum
107320374, 16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 random cases from the
LCG (1..32768 persons each, 697780 persons in all,
1085..31086 as drawn, arrivals advancing one second
about every fourth person so queues build up and both
preferences run in long stretches, state a coin flip
from the same draw). Every implementation prints `50
random cases: checksum 391517475`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for
every implementation, so the numbers are as much about
building the workload from the LCG as about the
simulation itself. BENCHTAB

Measured by hand under the build lock (load average
about 1.5-1.8; mins in parentheses), medians of 5 runs
after warmup, Python 3: Kara 30.1 ms (25.1), Rust
31.1 ms (30.6), C 21.8 ms (21.1), Python 706 ms --
the head-index queue simulation is on par with Rust.
The Go mirror is written but untested -- no Go
toolchain on this machine.
