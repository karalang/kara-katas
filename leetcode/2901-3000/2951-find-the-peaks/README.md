# 2951. Find the Peaks

You are given a **0-indexed** array `mountain`. Your task is to find
all the **peaks** in the `mountain` array.

Return *an array that consists of* indices *of **peaks** in the given
array in **any order**.*

**Notes:**

- A **peak** is defined as an element that is **strictly greater**
  than its neighboring elements.
- The first and last elements of the array are **not** a peak.

```
mountain = [2, 4, 4]        ->  []
mountain = [1, 4, 3, 8, 5]  ->  [1, 3]
```

**Constraints:** `3 <= mountain.length <= 100`; `1 <= mountain[i] <=
100`.

Every arm returns the peaks rising, so the answers compare as they
are.

## Approaches

| file | mechanism |
|---|---|
| `peaks.kara` ★ | every inner index checked against its two neighbours, kept when strictly higher than both. O(n) |
| `peaks_windows.kara` | `windows(3)`, then `enumerate`, `filter` on the middle beating both sides, and `map` to the window's index plus one. O(n) |
| `peaks_zip.kara` | three views of the heights, `iter()`, `skip(1)` and `skip(2)`, zipped so each item is a height with the one before and the one after. O(n) |
| `peaks_slopes.kara` | the sign of each step taken once with `signum`, and a peak where a rising step meets a falling one. O(n) |
| `peaks_solution.kara` | a Rust solution as LeetCode's Rust users write it: `(1..len - 1).filter(\|&i\| ..).map(\|i\| i as i32).collect()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the count
of peaks in 100 heights, LeetCode's most, zigzagging and all equal;
then a count and a checksum over 20000 random ranges of 3 to 100
heights up to 3, 10 or 100. `peaks.py` mirrors the ★ arm and its output
is byte-identical.

```
[] [1, 3]
49 0
20000 random ranges: 263039 peaks, checksum 830770715
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every index, the ends included, asked whether it has a
neighbour on each side and is strictly greater than every neighbour it
has. It draws 2000 random ranges of 3 to 10 heights up to 2, 4 or 50,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the heights reversed: the peaks mirrored, in reverse |
| P3 | every height plus 5: the same peaks |
| P4 | every height doubled: the same peaks |
| P5 | the peaks rise strictly, none at an end, no two side by side |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 ranges, 1950 peaks: checksum 415017784,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same ranges gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a tie with the right neighbour allowed | P1 628, P2 821, P6 628 |
| M2 | ★: the last inner index never checked | P1 395, P2 658, P6 395 |
| M3 | windows: the window's own index reported | P1 1234, P2 1234, P5 453, P6 1234 |
| M4 | windows: higher than either side enough | P1 1443, P5 851, P6 1443 |
| M5 | zip: the after view one short | P1 1234, P6 1234 |
| M6 | zip: a tie with the height after allowed | P1 628, P2 821, P6 628 |
| M7 | slopes: a level step after a rise counted | P1 628, P2 821, P6 628 |
| M8 | slopes: the first inner index never checked | P1 453, P2 658, P6 453 |
| M9 | solution: each peak reported one along | P1 1234, P2 1234, P5 395, P6 1234 |
| M10 | solution: a tie with the left neighbour allowed | P1 605, P2 821, P6 605 |

## Benchmarks

The bench draws 100000 ranges of 100 heights up to 100, LeetCode's
most, all first, then answers each 5 times by the ★ arm in all five
languages, each answer's length and last peak folded into the checksum.
Every implementation prints `100000 ranges of 100 heights, 5 rounds:
checksum 410038154`.

BENCHTAB

## Verification

All five arms print the same output as `peaks.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `windows(3)` took
the `.into_iter()` an adaptor on a `Vec` needs from the start, as 2943
learned. The differential's literal reading first filtered its
neighbours with `|j| **j >= 0`, as Rust's `iter().filter` needs; the
check refused the second `*` (E0209), as in 2947, and it became `*j`.

LeetCode's Rust template took 17 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `&&` became `and`; the `&Vec<i64>` parameter became
`ref Vec[i64]`; `Solution::` took `.`, and the `|&i|` and `|&x|`s lost
their `&`. The `i as i32` on the index passed as written.
