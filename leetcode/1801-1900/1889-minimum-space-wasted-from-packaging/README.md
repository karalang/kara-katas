# 1889. Minimum Space Wasted From Packaging

You have `n` packages that you are trying to place in boxes, one package
in each box. There are `m` suppliers that each produce boxes of
different sizes (with infinite supply). A package can be placed in a box
if the size of the package is less than or equal to the size of the box.

The package sizes are given as an integer array `packages`, where
`packages[i]` is the size of the `i`-th package. The suppliers are given
as a 2D integer array `boxes`, where `boxes[j]` is an array of box sizes
that the `j`-th supplier produces.

You want to choose a single supplier and use boxes from them such that
the total wasted space is minimized. For each package in a box, we
define the space wasted to be `size of the box - size of the package`.
The total wasted space is the sum of the space wasted in all the boxes.

Return the minimum total wasted space by choosing the box supplier
optimally, or `-1` if it is impossible to fit all the packages inside
boxes. Since the answer may be large, return it modulo `10^9 + 7`.

```
packages = [2,3,5],            boxes = [[4,8],[2,8]]               ->  6
packages = [2,3,5],            boxes = [[1,4],[2,3],[3,4]]         ->  -1
packages = [3,5,8,10,11,12],   boxes = [[12],[11,9],[10,5,14]]     ->  9
```

**Constraints:** `n == packages.length`, `m == boxes.length`, `1 <= n <=
10^5`, `1 <= m <= 10^5`, `1 <= packages[i] <= 10^5`, `1 <=
boxes[j].length <= 10^5`, `1 <= boxes[j][k] <= 10^5`,
`sum(boxes[j].length) <= 10^5`, the elements in `boxes[j]` are distinct.

The arms are `fn min_wasted_space(packages: Vec[i64], boxes:
Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_wasted_space.kara` ★ | the waste is the boxes' space less the packages' sizes, the same for every supplier, so the least space wins; each of a supplier's boxes, smallest first, takes the packages no larger than it that a smaller box left, found by `partition_point`. O(n log n + b log b) over `b` boxes in all |
| `min_wasted_space_counting.kara` | the packages counted by size up to the largest size there is, the counts carried upward, so each box reads the packages it takes in one step. O(n + max + b log b) |
| `min_wasted_space_waste.kara` | the waste itself, box by box: the packages a box takes found by a hand-written binary search, their sizes read from prefix sums. O(n log n + b log b) |
| `min_wasted_space_iter.kara` | each supplier with a box for the largest package, by `filter`, folded into its boxes' space by `fold`, and the least by `min`. O(n log n + b log b) |
| `min_wasted_space_solution.kara` | a Rust solution as LeetCode's Rust users write it (the waste box by box from prefix sums, `partition_point` and `i64::MAX` for no supplier yet), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`6 -1 9`);
seven edges, one package in a box its size, in one too small and in the
largest box, a supplier too small beside one that fits, equal packages,
boxes given largest first, and a box no package needs (`0 -1 99999 6 3 0
1`); the constraints' most, 10^5 packages at random up to 32768 with one
supplier of 10^5 boxes, 10^5 packages of size 1 and 10^5 suppliers of
one box of 10^5, a waste past the modulus, and the same packages against
1000 suppliers of 100 boxes (`the most: 4758 999899937 31527670`); and
3000 random cases of 1 to 8 packages and 1 to 4 suppliers of 1 to 4
boxes, every size from 1 to 10 (`3000 random cases: 911 with no
supplier, checksum 638322671`). Some random suppliers repeat a size,
which the constraints rule out and no arm minds. `min_wasted_space.py`
mirrors the ★ arm, and its output is byte-identical; Python's check of
each package in its smallest box agrees with it on 3000 more random
cases. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every Kāra arm and the harness check clean as first
written. The Rust solution takes 35 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `mut packages: Vec<i32>, mut
boxes: Vec<Vec<i32>>` to `packages: own Vec[i32], boxes: own
Vec[Vec[i32]]` and two `let mut` rebindings in the body;
`sort_unstable()` to `sort()` twice; `vec![0i64; n + 1]` to
`Vec.filled(n + 1, 0)`; `i64::MAX` to `i64.MAX` twice; `0i64` to `0`;
`for &size` and `|&p|` to `for size` and `|p|`; three `as i64` casts
dropped, as an `i32` widens to `i64` by itself and an index is an `i64`;
and in the harness, `Vec<..>` to `Vec[..]` five times, `|&x|` to `|x|`
twice, `Solution::` to `Solution.`, and the `as i64` on the answer
dropped. The solution takes `i32`s, so its harness narrows the lists.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every supplier with a box for the largest package, each
package in the smallest of its boxes that holds it, the least total
waste. It runs 2000 random cases drawn as the harness draws them. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the packages, the suppliers and every supplier's boxes in reverse order waste as much |
| P3 | a supplier whose boxes are the packages' own sizes wastes nothing |
| P4 | a supplier of one box the largest package's size wastes the differences, and is taken exactly when it wastes less |
| P5 | every package and every box one larger wastes as much |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 883586079, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a box not taking the packages its own size | P1 1064, P3 1860, P4 1624, P5 706, P6 4256 |
| M2 | ★: a supplier judged by its smallest box, not its largest | P1 1057, P3 1750, P6 4228 |
| M3 | counting: each box charged for every package up to its size | P1 1097, P3 1772, P5 883, P6 1097 |
| M4 | counting: the counts not carried up to the largest size | P1 976, P3 1086, P4 1086, P6 976 |
| M5 | waste: the binary search stopping at packages the box's size | P1 745, P3 1750, P6 745 |
| M6 | waste: each box's packages' sizes summed from the first package | P1 1119, P2 321, P3 1776, P5 216, P6 1119 |
| M7 | iter: a supplier whose largest box just fits the largest package left out | P1 644, P3 1931, P4 1425, P6 644 |
| M8 | iter: the packages a box took never marked as packed | P1 1097, P3 1772, P5 883, P6 1097 |
| M9 | solution: every box charged from the first package | P1 1089, P3 1750, P6 1089 |
| M10 | solution: the last fitting supplier taken, not the least | P1 320, P2 560, P4 741, P6 320 |

## Benchmarks

The bench builds 10 cases of 10^5 packages up to 32768 and 1000 suppliers
of 100 boxes once, and makes 100 calls of the ★ arm, each call's case
drawn from the checksum so far. Each call is handed the lists
themselves, copies and sorts the packages and each supplier's boxes with
each language's own sort, C's `qsort`, Rust's `sort_unstable`, the
algorithm Kāra's integer `sort` uses and Go's `slices.Sort`, and finds
each box's packages by a binary search, C's by hand. It checks clean as
first written. Every implementation prints `100 calls: checksum
302837575`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.33 s against Rust's 0.29 s (0.32 s with overflow checks
on), C's 2.0 s and Go's 1.6 s; Python takes 4.0 s.
