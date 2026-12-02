# 3158. Find the XOR of Numbers Which Appear Twice

You are given an array `nums`, where each number in the array appears
either once or twice. Return the bitwise XOR of all the numbers that
appear twice in the array, or 0 if no number appears twice.

```
nums = [1, 2, 1, 3]  ->  1
nums = [1, 2, 3]     ->  0
nums = [1, 2, 2, 1]  ->  3
```

**Constraints:** `1 <= nums.length <= 50`, `1 <= nums[i] <= 50`, and
each number in `nums` appears either once or twice.

## Approaches

A value's second appearance is the only thing to find; with values of 1
to 50 a table of 51 counts or a 64-bit mask holds everything seen.

| file | mechanism |
|---|---|
| `twice.kara` ★ | a count for each value from 1 to 50, and every value counted twice folded into the xor once the counting is done. O(n + 50) |
| `twice_set.kara` | the values seen so far kept in a `Set`; an `insert` that finds the value already there is its second appearance, xor-ed in on the spot. O(n) |
| `twice_sorted.kara` | a sorted copy puts both copies of a value side by side, and every equal pair from `windows(2)` is one value seen twice. O(n log n) |
| `twice_cancel.kara` | the xor of the whole array keeps the values seen once and cancels those seen twice, the xor of the distinct values (`sort` and `dedup`) keeps them all, and the two xor-ed leave the values seen twice. O(n log n) |
| `twice_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `u64` mask of the values seen, tested with `mask >> x & 1` and set with `mask \|= 1 << x`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples and three
more (every value of 1 to 25 twice; one value; 1 to 50 once each); then
20000 random arrays, their values drawn from 1 to 1, 5, 20 or 50, each
present none, one or two times within 50 values and shuffled, folded
into a checksum. `twice.py` mirrors the ★ arm, and its output is
byte-identical.

```
[1, 0, 3, 1, 0, 0]
20000 random arrays: xor sum 252581, checksum 293956132
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every value from 1 to 50 is counted by a scan of the
whole array, and those counted exactly twice are xor-ed together, 0
when there are none. It draws 2000 random arrays of up to 46 values (so
that P4 stays within 50) from 1 to 1, 5, 20 or 50, each value present
none, one or two times, all before any arm answers.

| | property |
|---|---|
| P1 | the xor is the literal reading's |
| P2 | the array reversed: the same xor |
| P3 | the array rotated by one: the same xor |
| P4 | two copies of the least value not present added at the end: the xor with that value |
| P5 | the distinct values alone, each once: 0 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, xor sum 25554: checksum 319682741,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same arrays, every value counted with
`list.count`, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every value present taken, once or twice | P1 1749, P5 1920, P6 1749 |
| M2 | ★: the value 50 never looked at | P1 33, P6 33 |
| M3 | set: the first appearance taken instead of the second | P1 1749, P5 1920, P6 1749 |
| M4 | set: the values or-ed | P1 1124, P4 1284, P6 1124 |
| M5 | sorted: the unequal neighbours taken | P1 1550, P4 640, P5 1390, P6 1550 |
| M6 | sorted: the copy left unsorted | P1 1277, P3 186, P6 1277 |
| M7 | cancel: the distinct values not made distinct | P1 1547, P4 2000, P6 1547 |
| M8 | cancel: the whole array's xor alone | P1 1920, P4 2000, P5 1920, P6 1920 |
| M9 | solution: the second appearances added | P1 1166, P4 845, P6 1166 |
| M10 | solution: each value marked one bit low | P1 1544, P2 1245, P3 899, P4 2000, P6 1544 |

## Benchmarks

The bench runs the ★ arm on 50000 arrays of up to 50 values, the
constraints' most, over every value from 1 to 50, all drawn before any
is answered, each answered 16 rounds over, in all five languages. Every
implementation prints `50000 arrays of up to 50 values, 16 rounds: xor
sum 25244720, checksum 390592350`.

BENCHTAB

## Verification

All five arms print the same output as `twice.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.
(`twice_sorted.kara` was written with the `.into_iter()` after
`windows(2)` from the start, as kata 3151 had found it needed.)

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 7 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; `let mut ans = 0`
gained an `: i32`; and in the glue `Solution::` became `Solution.`,
`|&x|` became `|x|`, and the `as i64` on the result was dropped. The
`u64` mask with its `>>` and `<<` by an `i32`, and the `as i32` in the
glue, were kept as written.
