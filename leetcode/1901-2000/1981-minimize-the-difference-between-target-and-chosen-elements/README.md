# 1981. Minimize the Difference Between Target and Chosen Elements

You are given an `m x n` integer matrix `mat` and an integer `target`.
Choose one integer from each row in the matrix such that the absolute
difference between `target` and the sum of the chosen elements is
minimized. Return the minimum absolute difference. The absolute
difference between two numbers `a` and `b` is the absolute value of
`a - b`.

```
mat = [[1,2,3],[4,5,6],[7,8,9]], target = 13  ->  0
mat = [[1],[2],[3]], target = 100              ->  94
mat = [[1,2,9,8,7]], target = 6                ->  1
```

**Constraints:** `m == mat.length`; `n == mat[i].length`; `1 <= m, n <=
70`; `1 <= mat[i][j] <= 70`; `1 <= target <= 800`.

The arms are `fn minimize_the_difference(mat: Vec[Vec[i64]], target:
i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `minimize_the_difference.kara` ★ | the sums reachable with one value from each row so far, as a list of flags up to the largest possible sum, 4900; each row's flags made from the last row's, every reachable sum plus every value. O(m n S), S = 4900 |
| `minimize_the_difference_set.kara` | the reachable sums in a `Set`, kept small: every sum at or below the target, and of those above it only the smallest, as a larger one only grows further from the target. O(m n T), T the target |
| `minimize_the_difference_bits.kara` | the reachable sums as a bitset of 64-bit words, each row's set the union of the last set shifted up by each of the row's distinct values, the bits that cross a word carried from the word below. O(m n S / 64) |
| `minimize_the_difference_sorted.kara` | every reachable sum in a `SortedSet`, and after the last row the sums on either side of the target found with `range` and `range_inclusive`. O(m n S log S) |
| `minimize_the_difference_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `const MAX: usize`, `vec![false; MAX + 1]` flags, `for &v in row` and a `filter`, `map`, `min` chain), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`0 94 1`);
five edges, one value on the target, one value far above it, every value
1 against the largest target, two rows of two whose sums step over the
target, and one row whose values all miss it (`0 69 798 1 1`); the
constraints' most, 70 rows of 70, every value 70 against the smallest
target, every value 1 against the largest, random values from 1 to 70
against 800, and from 10 to 70 against 650 (`the most: 4899 730 0 72`);
and 3000 random cases of 1 to 5 rows of 1 to 5 values from 1 to 10
(`3000 random cases: 595 on the target, checksum 483313194`).
`minimize_the_difference.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, every choice of one value a
row by `itertools.product`, agrees with it on 3000 random cases, and the
last of the most is 72 as the smallest sum of that matrix is 722. Every
arm gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the ★, set and bits arms and the harness check clean as
first written. The sorted arm's first version asked `range(..target +
1)` and `range(target..)`, Rust's open ranges, and check refused each
with E0202, as Kāra's `range` takes both ends; `karac fix` wrote
`range(i64.MIN, target + 1)` and `range_inclusive(target, i64.MAX)`, 2
fixes. The Rust solution takes 18 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added; `Vec<Vec<i32>>` to `Vec[Vec[i32]]`;
`const MAX: usize` to `const MAX: i64`; `vec![false; MAX + 1]` to
`Vec.filled(MAX + 1, false)`; `for row in &mat` to `for row in ref mat`;
`for &v in row` to `for v in row`, and `s + v as usize` to `s + v`;
`|&s|` to `|s|`; and in the adapter, `|&x|` to `|x|`, `Solution::` to
`Solution.`, and an `as i64` on the `i32` answer, which widens itself,
dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every way to choose one value from each row tried by a
recursion, and the least distance of a whole choice's sum from the
target. It runs 2000 random cases of 1 to 4 rows of 1 to 4 values, from
1 to 10 in every other case and from 1 to 70 in the rest, so that the
sums cross the bits arm's 64-bit words, against a target up to the rows
times the largest value. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the rows in another order give the same |
| P3 | each row's values in reverse order give the same |
| P4 | every value one more, against a target `m` more, gives the same |
| P5 | one more row of a single value, against a target that much more, gives the same |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 918818122,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum. Its first draw took every value from 1
to 10, whose sums never reach 64, so the bits arm's carry from one word
to the next went untested; every other case now draws up to 70.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Four
first edits were set aside as equivalent: the set arm's `t <= target` as
`t < target`, since a sum on the target then becomes the smallest kept
above it; the sorted arm's `range(i64.MIN, target + 1)` made to stop
below the target, since `range_inclusive(target, i64.MAX)` still finds a
sum on it; the ★ arm's `s + v <= most` as `<`, since no sum the
differential draws comes near 4900; and the bits arm's `dedup` of each
row's values dropped, since a value shifted in twice sets the same bits.
One crashed, the set arm's smallest sum above the target kept as the
largest, which kept none at all and unwrapped `None` on an empty set;
the table holds the edit tried in its place.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the distance taken with its sign | P1 1313, P6 5252 |
| M2 | ★: the first row's sums started from 1 | P1 1754, P6 7016 |
| M3 | set: a sum at or below the target kept as the sum before the row's value | P1 1627, P2 209, P4 1586, P5 1924, P6 1627 |
| M4 | set: the sum kept above the target one more than it is | P1 773, P2 143, P4 58, P5 288, P6 773 |
| M5 | bits: no bits carried from the word below | P1 496, P4 143, P5 641, P6 496 |
| M6 | bits: each shift within a word one short | P1 214, P4 77, P5 218, P6 214 |
| M7 | sorted: the sum below the target one further than it is | P1 780, P6 780 |
| M8 | sorted: the largest sum taken for the one just above the target | P1 494, P6 494 |
| M9 | solution: the distance taken with its sign | P1 1334, P6 1334 |
| M10 | solution: every value taken one more | P1 1742, P5 1769, P6 1742 |

## Benchmarks

The bench draws ten matrices of 30 rows of 30 values from 1 to 70 once,
each with a target from 1 to 800, and makes 300 calls of the ★ arm, each
on the matrix the checksum so far picks. Every language builds a new
list of 4901 flags for each row: a `Vec[bool]`, a `Vec<bool>`, a C array
from `calloc` freed after it, a Go slice and a Python list. Every
implementation prints `300 calls: checksum 47504855`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.32 s against Rust's 0.16 s (0.25 s with overflow checks
on), C's 0.13 s and Go's 0.28 s; Python takes 14.9 s.
