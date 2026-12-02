# 1995. Count Special Quadruplets

Given a 0-indexed integer array `nums`, return the number of distinct
quadruplets `(a, b, c, d)` such that: `nums[a] + nums[b] + nums[c] ==
nums[d]`, and `a < b < c < d`.

```
nums = [1,2,3,6]      ->  1
nums = [3,3,6,4,5]    ->  0
nums = [1,1,1,3,5]    ->  4
```

**Constraints:** `4 <= nums.length <= 50`; `1 <= nums[i] <= 100`.

The arms are `fn count_quadruplets(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `count_quadruplets.kara` ★ | `nums[a] + nums[b] == nums[d] - nums[c]`, so the pairs (c, d) right of `b` are counted by their difference in a `Vec` of 101, one column more as `b` moves left, and each `a` before `b` looks its sum up. O(n^2) |
| `count_quadruplets_brute.kara` | every quadruplet of indices in order tried. O(n^4) |
| `count_quadruplets_cubic.kara` | the values right of `c` counted in a `Vec` as `c` moves left, and each pair before `c` looks up its sum with `nums[c]`. O(n^3) |
| `count_quadruplets_sums.kara` | the sums of the pairs (a, b) left of `c` counted in a `Map`, through `entry` and `or_insert`, one column more as `c` moves right, and each `d` after `c` asks for the sum `nums[d] - nums[c]`. O(n^2) |
| `count_quadruplets_solution.kara` | a Rust solution as LeetCode's Rust users write it (four nested loops), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 0 4`);
five edges, the sum before its three parts, which does not count, the
least sum, 1 + 1 + 1 = 3, the most, 98 + 1 + 1 = 100, four 1s, and a sum
of 6 reached eight ways (`0 1 1 0 8`); the constraints' most, 50 values,
every one 1 but a 3 at the end, 1, 1, 1, 3 repeated, and random values
from 1 to 100 (`the most: 18424 24531 241`); and 3000 random cases of 4
to 12 values from 1 to 12, so that sums meet (`3000 random cases: 4592
quadruplets, checksum 679486180`). `count_quadruplets.py` mirrors the ★
arm, and its output is byte-identical; Python's literal reading, every
four indices in order from `itertools.combinations`, agrees with it on
1500 random cases. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 8 fixes by `karac fix`'s count, and its
diff is: `struct Solution;` to `struct Solution {}`; `Vec<i32>` to
`Vec[i32]`; and in the adapter, `Vec<i64>` to `Vec[i64]`, `|&x|` to
`|x|`, `Solution::` to `Solution.`, and the `as i64` on the `i32` it
returns dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every set of four indices, as a bit mask with four bits set,
read in order as `a`, `b`, `c` and `d`. It runs 2000 random cases of 4
to 10 values from 1 to 12. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | every value doubled gives the same count |
| P3 | a value above all the others put first is no part of any sum |
| P4 | the last value dropped loses exactly the triples before it that sum to it (with four values, the count is the number of those triples) |
| P5 | a value above three times the most put last is no sum |
| P6 | the ★ arm's count |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 762178936,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash; none of
the ten first written survived, so none was set aside.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each column of pairs started one place too far right | P1 373, P4 198, P6 1492 |
| M2 | ★: the value just before `b` never taken as `a` | P1 335, P4 170, P6 1340 |
| M3 | brute: `c` allowed to be `b` again | P1 740, P4 397, P6 740 |
| M4 | brute: a quadruplet counted when the sum reaches or passes the fourth value | P1 1992, P3 2000, P4 1986, P6 1992 |
| M5 | cubic: the value at `c` counted among those right of it | P1 295, P4 383, P5 295, P6 295 |
| M6 | cubic: `b` allowed to be `a` again | P1 666, P3 127, P4 375, P6 666 |
| M7 | sums: the value just after `c` never taken as `d` | P1 392, P4 174, P6 392 |
| M8 | sums: each column of pairs ended one place too early | P1 373, P4 198, P6 373 |
| M9 | solution: `b` never the value just after `a` | P1 335, P4 170, P6 335 |
| M10 | solution: each quadruplet counted twice | P1 512, P4 295, P6 512 |

## Benchmarks

The bench draws ten lists of 50 values from 1 to 30 once, low enough
that many triples meet a value, and makes 30000 calls of the ★ arm, each
on the list the checksum so far picks, each count folded into the
checksum. Every call allocates its 101 counts: a `Vec[i64]`, a
`Vec<i64>`, `calloc`'s array freed after it, a Go slice and a Python
list. Every implementation prints `30000 calls: checksum 645165757`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.11 s against Rust's 0.11 s (0.08 s with overflow checks
on), C's 0.05 s and Go's 0.07 s; Python takes 4.6 s.
