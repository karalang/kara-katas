# 1429. First Unique Number

Design a class that, given a stream of integers, can report the
first integer that has occurred exactly once so far:

- `FirstUnique(nums)` initializes the object with the numbers in
  `nums`.
- `showFirstUnique()` returns the first unique integer in the
  stream, or -1 if there is none.
- `add(value)` appends `value` to the stream.

```
init [2,3,5], show -> 2, add 5, show -> 2, add 2, show -> 3,
add 3, show -> -1
```

**Constraints:** `1 <= nums.length <= 50000`, at most 50000 `add`
calls, `1 <= nums[i], value <= 10^8`. The harness draws past the
length constraint (100000 init values and 100000 adds) to probe at
scale.

Each arm is a struct with `new(nums: Vec[i64])`, `add(value: i64)`,
and `show_first_unique() -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `first_unique.kara` ★ | counts `Map` plus a `VecDeque` of values in first-seen order, lazily skipping queue heads whose count has passed 1. Amortized O(1) per operation |
| `first_unique_solution.kara` | counts `Map` plus the first-seen order in a `Vec`, scanned from the start on every query. O(distinct) per show |
| `first_unique_brute.kara` | keep the whole history and recount it from scratch on every query. O(history^2) per show |
| `differential.kara` | the three arms against the statement read literally, checked at every show |

The ★ and solution arms print the same 3 lines: LeetCode's example
sequence plus an empty start (`2 2 3 -1 -1 7`); 100000 init values
and 100000 adds from 0..30000, showing every 1000 adds (`100000
init, 100000 adds, show every 1000: checksum 771999251`); and 2000
random operation sequences over values 0..6 (`2000 random cases:
10020 shows, checksum 941370044`). The brute arm prints the same
first and third lines, but its big line runs the first 2000 init
values and adds, showing every 100 (`first 2000 init and adds of
100000, show every 100: checksum 701519177`). `first_unique.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: recount the whole history at every show. 1000 random
operation sequences over values 0..6; every show checks all three
arms, and each case ends by adding a fresh value twice.

| | property |
|---|---|
| P1 | the statement read literally, at every show |
| P2 | the answer is -1 or occurs exactly once in the history |
| P3 | a fresh value added twice never becomes the answer, arms still agree |

All 33,352 checks pass: `1000 cases, 7338 shows: checksum 667898020,
33352 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100000 init values and 100000 adds from
0..10000, showing every 10 adds. Every implementation prints
`100000 init, 100000 adds, show every 10: checksum 280114133`. The
Rust version uses a `HashMap` and `VecDeque`; C a counts array over
the bounded value range plus a queue array; Go a `map` plus a slice
queue; Python a dict and deque.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
