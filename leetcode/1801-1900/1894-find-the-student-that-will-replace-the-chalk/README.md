# 1894. Find the Student that Will Replace the Chalk

Students `0` to `n - 1` take turns solving problems, student `i`
using `chalk[i]` pieces of chalk each turn, cycling back to student
0 after the last. There are `k` pieces to start. Return the index
of the first student who cannot complete their turn because the
remaining chalk is less than they need.

```
chalk = [5,1,5],   k = 22  ->  0
chalk = [3,4,1,2], k = 25  ->  1
```

**Constraints:** `1 <= chalk.length <= 10^5`,
`1 <= chalk[i] <= 10^5`, `1 <= k <= 10^9`. The harness big line
uses the full 100000 students with `k = 10000000`, small enough
that the brute arm's round-by-round simulation finishes; the bench
uses `k = 1000000000`.

Each arm is `fn chalk_replacer(chalk: Vec[i64], k: i64) -> i64`
(the solution arm as `Solution.chalk_replacer`, taking
`own Vec[i64]`; the brute arm as `chalk_replacer_brute`). Whole
rounds consume the same total each time, so only `k` modulo the
round total decides the answer.

## Approaches

| file | mechanism |
|---|---|
| `chalk_replacer.kara` ★ | prefix sums by `scan`, `k` reduced modulo the round total, `partition_point` finds the first prefix past the remainder. O(n) |
| `chalk_replacer_solution.kara` | the Solution template's arm: round total by iterator `sum`, then a `scan` of running totals located with `position`. O(n) |
| `chalk_replacer_brute.kara` | simulate round after round, subtracting each student's chalk until someone cannot complete. O(k) worst case |
| `differential.kara` | the three arms against the statement read literally, five more properties |

All three arms print the same 3 lines: LeetCode's two examples, a
single student, an exact round, running out mid-round, wrapping
into a second round, and running out at the second student
(`0 1 0 0 1 1 1`); 100000 students needing 1 to 5 chalk with
`k = 10000000` (`100000 students, k=10000000: 30143`); and 2000
random cases of 1 to 12 students needing 1 to 9 chalk with `k`
from 1 to 200 (`2000 random cases: 5385 in all, checksum
899693309`). `chalk_replacer.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: hand out chalk student by student, round after
round, until someone cannot complete. 1500 random cases of 1 to 12
students needing 1 to 9 chalk with `k` from 1 to 200, each with a
scale factor drawn for P4. Every case is drawn before any arm
answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | prefix before the answer <= `k` mod total < prefix through it |
| P3 | one more full round of chalk changes nothing |
| P4 | scaling chalk by `c` and `k` to `c*k + c - 1` changes nothing |
| P5 | one more piece of chalk moves the answer forward or wraps it |
| P6 | the arms agree |

All 12,000 checks pass on every arm: `1500 cases: checksum
214918861, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of 100000 students needing 1
to 100 chalk with `k = 1000000000`. Every implementation prints
`50 rounds of 100000 students: checksum 303184026`. The Python
version builds prefix sums with `accumulate` and searches with
`bisect`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 4.5
at the start and 4.3 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 35 ms, Rust 154 ms (178 ms with overflow checks on),
C 22 ms, and Python 2.33 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
