# 1458. Max Dot Product of Two Subsequences

Given two arrays `nums1` and `nums2`. Return the maximum dot product between non-empty subsequences of `nums1` and `nums2` with the same length. A subsequence of an array is a new array formed from the original by deleting some (can be none) of the elements without disturbing the relative positions of the remaining elements.

```
nums1 = [2,1,-2,5], nums2 = [3,0,-6]  ->  18
nums1 = [3,-2], nums2 = [2,-6,7]      ->  21
nums1 = [-1,-1], nums2 = [1,1]        ->  -1
```

**Constraints:** `1 <= nums1.length, nums2.length <= 500`, and `-1000 <= nums1[i], nums2[i] <= 1000`.

The arms are `fn max_dot_product(nums1: Vec[i32], nums2: Vec[i32]) -> i32`.

## Approaches

| file | mechanism |
|---|---|
| `max_dot_product.kara` ★ | a table of the best dot product over each pair of prefixes, `Vec.filled(n + 1, Vec.filled(m + 1, i32.MIN))` for none yet: each cell the pair's product plus the diagonal's best when above 0, or the cell above, or the cell to the left, through `.max()`. O(nm) |
| `max_dot_product_rows.kara` | the same table one row at a time, the row above kept and replaced, the values walked by `iter()` and `iter().enumerate()` and multiplied as the references they are. O(nm) time, O(m) space |
| `max_dot_product_memo.kara` | the choices from the front by recursion over suffixes, `i32.MIN` once either is used up, each answer kept in a `Vec[Vec[Option[i32]]]` passed down by `mut ref` and read back through `if let Some(known)`. O(nm) |
| `max_dot_product_signs.kara` | the one case where every product is negative, one array all below 0 and the other all above, answered first from `iter().max()` and `iter().min()` by the pair nearest 0; otherwise a table that allows the empty subsequences at 0, since the best never needs a negative sum. O(nm) |
| `max_dot_product_solution.kara` | a Rust solution as LeetCode's Rust users write it (the table by `vec![vec![i32::MIN; m + 1]; n + 1]`, the choices folded through `.max()` from the product alone, and the lengths taken once into `let (n, m)`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 3 lines: LeetCode's three examples and four more, one value each of opposite signs, all negative against all positive, and 500 values of 1000 against 500 of -1000 and of 1000 (`18 21 -1 -21 -1 -1000000 500000000`); the constraints' most, 500 values from -1000 to 1000 each (`500 and 500: 142080458`); and 2000 random pairs of 1 to 60 values from -top to top, top from 0 to 1000 (`2000 random pairs: total 4301091714, checksum 332547149`). `max_dot_product.py` mirrors the ★ arm, and its output is byte-identical. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ and rows arms check clean as first written. The memo arm took its indices as `i: usize, j: usize` and compared them with `len()`, which `karac check` refuses as mixing `usize` and `i64`, and `karac fix` writes them `i64`, 2 fixes. The signs arm filled its table with `0` and returned a cell in the `i32` answer, which `karac check` refuses, saying the table's elements are `i64` because the literal took the default, and `karac fix` writes `0i32`, 1 fix. The Rust solution takes one round of 8 fixes by `karac fix`'s count: `struct Solution;` to `struct Solution {}`, `Vec<i32>` to `Vec[i32]`, and `vec![vec![i32::MIN; m + 1]; n + 1]` to `Vec.filled(n + 1, Vec.filled(m + 1, i32.MIN))`. The bench's `let (mut a, b) = ..` is fixed to `let mut (a, b) = ..`. Every arm's output matches on the first run.

The differential gathers its cases as pairs, `cases.push((Vec.filled(500, 1000), Vec.filled(500, -1000)))` into a `Vec[(Vec[i32], Vec[i32])]`, which `karac check` first refused with no fix, finding `(Vec[i64], Vec[i64])`: the slot typed a constructor's literals pushed alone, but not inside a tuple. Kara 95bb5be7d1 (B-2026-11-26-86, found the same day by kata 1803) gave a pushed tuple's parts their slots, so the differential checks clean as written.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: every non-empty subsequence of `nums1` against every one of `nums2` of the same length, the largest dot product, while both have at most 8 values. LeetCode's examples, seven edge cases (one value each in every sign pairing and with a 0, all negative against all positive both ways, and zeros against values of both signs), the two arrays of 500 equal values above, the constraints' most, and 1990 random pairs, half of 1 to 8 values and half of 1 to 60, a quarter of them with one side all negative and the other all positive.

| | property |
|---|---|
| P1 | the statement read literally, while both have at most 8 values |
| P2 | the two arrays swapped give the same answer |
| P3 | both reversed give the same answer |
| P4 | both negated give the same answer |
| P5 | at least the best single pair, and a 0 more on `nums1` gives at least as much |
| P6 | the ★ arm's answer |

All 55,190 checks pass on every arm: `2003 cases: checksum 95423833, 55190 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run` and `karac __mir-llvm-run`.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a value of nums1 never skipped | P1 624, P2 1849, P3 1570, P5 1331, P6 6000 |
| M2 | ★: a pair always added to at least 1 | P1 1023, P6 8012 |
| M3 | rows: a value of nums1 never skipped | P1 624, P2 1849, P3 1570, P5 1331, P6 1500 |
| M4 | rows: the diagonal read one column late | P1 731, P2 1395, P6 1205 |
| M5 | memo: a value of nums2 never skipped | P1 619, P2 1843, P3 1607, P5 806, P6 1494 |
| M6 | memo: the pair always taken, once known | P1 434, P3 1301, P5 374, P6 1273 |
| M7 | signs: the all-negative case paired with the largest positive | P1 17, P2 514, P4 511, P5 503, P6 503 |
| M8 | signs: a value of nums2 never skipped | P1 635, P2 1333, P3 1074, P5 344, P6 1057 |
| M9 | solution: the run extended from the row above, not the diagonal | P1 731, P2 1395, P6 1205 |
| M10 | solution: a value of nums2 never skipped | P1 654, P2 1849, P3 1607, P5 828, P6 1541 |

## Benchmarks

The bench draws 200 pairs of 500 values from -1000 to 1000, the constraints' most, once; each pair is answered with the ★ arm after one value of its first array is set from the checksum so far, so no answer carries over, and the answer is folded into the checksum. Each implementation fills one table of 501 by 501 cells per pair: a `Vec` of `Vec`s in Kāra, Rust and Go, and one flat allocation in C. Every implementation prints `200 pairs of 500 values: checksum 77865979`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.18 s against Rust's 0.20 s (0.20 s with overflow checks on), C's 0.06 s and Go's 0.34 s; Python takes 11.5 s.
