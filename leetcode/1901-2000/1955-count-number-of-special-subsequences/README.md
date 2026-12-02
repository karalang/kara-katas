# 1955. Count Number of Special Subsequences

A sequence is special if it consists of a positive number of `0`s,
followed by a positive number of `1`s, then a positive number of `2`s.
For example, `[0,1,2]` and `[0,0,1,1,1,2]` are special, and `[2,1,0]`,
`[1]` and `[0,1,2,0]` are not. Given an array `nums` (consisting of only
integers `0`, `1` and `2`), return the number of different subsequences
that are special. Since the answer may be very large, return it modulo
`10^9 + 7`. A subsequence of an array is a sequence that can be derived
from the array by deleting some or no elements without changing the
order of the remaining elements. Two subsequences are different if the
set of indices chosen are different.

```
nums = [0,1,2,2]      ->  3
nums = [2,2,0,0]      ->  0
nums = [0,1,2,0,1,2]  ->  7
```

**Constraints:** `1 <= nums.length <= 10^5`; `0 <= nums[i] <= 2`.

The arms are `fn count_special_subsequences(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `count_special_subsequences.kara` ★ | three counts, of the subsequences of 0s alone, of 0s then 1s, and of special ones; each element doubles the count it may end, as each such sequence takes it or leaves it, and adds the count of those it may extend, or 1 for a 0, which starts one of its own. O(n) |
| `count_special_subsequences_table.kara` | the three counts kept for every prefix in a table of `n + 1` rows, each row the one before with the element's own count updated. O(n) |
| `count_special_subsequences_fold.kara` | the three counts carried through a `fold` as a tuple, the element matched to the count it updates. O(n) |
| `count_special_subsequences_array.kara` | the counts in an `Array[i64, 3]` indexed by the value itself, each fed by the count before it, or by 1 for a 0. O(n) |
| `count_special_subsequences_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `vec![0i64; 3]` of counts and a `match` on each value), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 0 7`);
five edges, the one special sequence of three, a lone 0, the stages
backwards, two of each in order, and a 1 before any 0 (`1 0 0 27 3`);
the constraints' most, 10^5 values, a third each of 0s, 1s and 2s in
order, the three repeated in turn, and random values (`the most:
990332613 629845175 862939082`); and 3000 random cases of 1 to 12 values
(`3000 random cases: 1809 with none, checksum 11440350`).
`count_special_subsequences.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, every set of positions tried
and its values matched against `0+1+2+`, agrees with it on all 9840
lists of 1 to 8 values and on 300 random lists of 9 to 13. Every arm
gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The table and array arms first indexed through `let v = nums[i]
as usize;`, which check passes in a program of its own; in the
differential, where a cast of mine elsewhere did mix a `usize` with an
`i64`, check's program-wide sweep (design.md §5: sizes and indices are
`i64`) refused those two casts as well, and the arms now index by the
`i64` value itself, as that section asks. The Rust solution takes 10
fixes by `karac fix`'s count, all in one round, and its diff is: `struct
Solution {}` added; `Vec<i32>` to `Vec[i32]`, in the solution and the
adapter; `vec![0i64; 3]` to `Vec.filled(3, 0)`; `for &num in` to `for
num in`; and in the adapter, `Solution::` to `Solution.` and the `as
i64` on the `i32` answer dropped, as it widens itself. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every nonempty set of positions, special when its values
start with a 0, each next value equals the last or is one more, and the
last is a 2. It runs 2000 random cases of 1 to 10 values, half of them
with a 0 first and a 2 last. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a 2 before them all and a 0 after them all join nothing |
| P3 | the stages swapped end for end, the list reversed and each value `v` made `2 - v`, count the same |
| P4 | the values sorted count `(2^a - 1) (2^b - 1) (2^c - 1)` for `a` 0s, `b` 1s and `c` 2s, each stage any nonempty subset of its own |
| P5 | a 2 appended twice: each 2 doubles the count and adds those that wait only for a 2, so the second answer is three times the first less twice the start |
| P6 | the ★ arm's answer |

As first written, the differential's own code cast three values `as
usize`, two into indices and one into `Vec.filled`; check refuses each,
and `karac fix` drops them, 3 fixes. All 60,000 checks pass on every
arm: `2000 cases: checksum 125557937, 60000 checks over 5 arms: 0
failures`, under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`. Python, over the same cases, gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a 0 counted as joining no sequence of 0s it may end | P1 471, P3 643, P4 878, P6 1884 |
| M2 | ★: a 1 let start a sequence of its own | P1 1152, P3 1103, P4 1274, P6 4608 |
| M3 | table: the count of special ones not carried from row to row | P1 445, P2 768, P3 537, P6 445 |
| M4 | table: each element fed one more than the count before its own | P1 1821, P2 2000, P3 1692, P4 1821, P6 1821 |
| M5 | fold: a 1 counted as joining no sequence it may end | P1 486, P4 760, P6 486 |
| M6 | fold: a 2 fed the count of 0s alone, not of 0s then 1s | P1 1272, P4 1131, P6 1272 |
| M7 | array: the count of 0s then 1s returned | P1 802, P3 1103, P4 998, P6 802 |
| M8 | array: a 0 counted as starting two sequences | P1 907, P4 1191, P6 907 |
| M9 | solution: a 0 let start no sequence | P1 907, P4 1191, P6 907 |
| M10 | solution: a 2 counted as joining no sequence it may end | P1 506, P3 643, P4 894, P5 1152, P6 506 |

## Benchmarks

The bench draws ten lists of 10^5 values once, five of random 0s, 1s and
2s and five of runs of 1 to 20 of each in turn, and makes 500 calls of
the ★ arm, each on the list the checksum so far picks. Every
implementation keeps the three counts the same way. Every implementation
prints `500 calls: checksum 592125237`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.26 s against Rust's 0.30 s (0.35 s with
overflow checks on), C's 0.34 s and Go's 0.32 s; Python takes 6.6 s.
