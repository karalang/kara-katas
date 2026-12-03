# 3285. Find Indices of Stable Mountains

There are `n` mountains in a row, and each mountain has a height. You
are given an integer array `height` where `height[i]` represents the
height of mountain `i`, and an integer `threshold`. A mountain is called
stable if the mountain just before it (if it exists) has a height
strictly greater than `threshold`. Note that mountain 0 is not stable.
Return an array containing the indices of all stable mountains in any
order.

```
height = [1,2,3,4,5], threshold = 2       ->  [3, 4]
height = [10,1,10,1,10], threshold = 3    ->  [1, 3]
height = [10,1,10,1,10], threshold = 10   ->  []
```

**Constraints:** `2 <= n == height.length <= 100`, `1 <= height[i] <=
100`, `1 <= threshold <= 100`.

## Approaches

Every arm answers in increasing order, which the statement allows.

| file | mechanism |
|---|---|
| `mountains.kara` ★ | the statement as it reads: `(1..n).filter(|i| height[i - 1] > threshold).collect()`. O(n) |
| `mountains_loop.kara` | a plain `for` over the indices from 1, pushing each one whose left neighbour passes. O(n) |
| `mountains_windows.kara` | by neighbouring pairs: `windows(2)`, enumerated, the pairs whose first height passes kept, and each pair's position plus one answered. O(n) |
| `mountains_shift.kara` | the heights read one place behind: each mountain but the last, enumerated with `take(n - 1)`, passes on its own index plus one when it is over the threshold. O(n) |
| `mountains_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(1..height.len()).filter(|&i| height[i - 1] > threshold).map(|i| i as i32).collect()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's three examples and two
more (two mountains, and every mountain over the threshold), one line
each; then 2000 random ranges of 2 to 100 mountains from 1 to 100, the
constraints' most, with thresholds from 1 to 100, each answer folded
into a checksum. `mountains.py` mirrors the ★ arm, and its output is
byte-identical.

```
[3, 4]
[1, 3]
[]
[1]
[1, 2, 3]
2000 random ranges: 50285 stable mountains, checksum 631582379
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each mountain in turn, stable when a mountain just
before it exists and is strictly higher than the threshold. It draws
2000 random ranges of 2 to 10 mountains from 1 to 6 with thresholds from
1 to 6, so that heights meet the threshold exactly, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer rises strictly, each index from 1 to `n - 1` |
| P3 | threshold 0: every index from 1; threshold the largest height: none |
| P4 | a mountain appended: `n` added at the end when the last mountain is over the threshold, and otherwise the same answer |
| P5 | every height and the threshold raised by 5: the same answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 ranges, 4096 stable mountains: checksum 429582725, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same ranges gives the same count and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a neighbour level with the threshold counted | P1 1119, P3 1712, P4 328, P6 1119 |
| M2 | ★: each mountain's own height checked | P1 1252, P4 668, P6 1252 |
| M3 | loop: the index of the neighbour pushed | P1 1346, P2 795, P3 2000, P4 795, P6 1346 |
| M4 | loop: the second mountain never looked at | P1 795, P3 2000, P6 795 |
| M5 | windows: each pair's own position answered | P1 1346, P2 795, P3 2000, P4 795, P6 1346 |
| M6 | windows: each pair's second height checked | P1 1252, P4 668, P6 1252 |
| M7 | shift: the last mountain read too | P1 795, P2 795, P3 2000, P4 1145, P6 795 |
| M8 | shift: a height one over the threshold not counted | P1 913, P3 1097, P4 283, P6 913 |
| M9 | solution: a neighbour level with the threshold counted | P1 1119, P3 1712, P4 328, P6 1119 |
| M10 | solution: every index answered one too high | P1 1346, P2 829, P3 2000, P4 795, P6 1346 |

## Benchmarks

The bench runs the ★ arm on 12000 ranges of 100 mountains from 1 to
100, the constraints' most, all drawn before any is answered, each asked
with every threshold from 1 to 100, in all five languages. Each answer
is a fresh vector, in C a fresh `malloc`ed array. Every implementation
prints `12000 ranges, 100 thresholds: 58744209 stable mountains,
checksum 98885926`.

BENCHTAB

## Verification

All five arms print the same output as `mountains.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

Three of the four arms of my own checked clean as written: a range's
`filter` with a closure indexing the borrowed heights, then `collect`; a
plain `for` with `push`; and `enumerate().take(n - 1)` over the borrowed
heights. The windows arm was first written
`height.windows(2).enumerate()`, which Kāra refuses E0236: `windows`
returns a `Vec` of windows, not an iterator, and "iterator
adaptors/terminals require an explicit `.into_iter()`". Two follow-on
E0200 errors on the closures' tuple patterns, whose type was not yet
known, came with it. `karac fix` inserted the `.into_iter()` (1 fix),
which cleared all three.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 13 fixes; a second run found nothing left. `struct Solution {}`
was added; the `Vec<i32>` spellings became `Vec[i32]`; `|&i|` and `|&h|`
lost their `&`; and in the glue `&Vec<i64>` became `ref Vec[i64]` and
`Solution::` became `Solution.`. The `i as i32` and `i as i64` casts on
the indices and `.into_iter().map(..).collect()` on the returned `Vec`
passed as written.
