# 1426. Counting Elements

Given an integer array `arr`, count how many elements `x` there are
such that `x + 1` is also in `arr`. If there are duplicates in `arr`,
count them separately.

```
arr = [1,2,3]                  ->  2
arr = [1,1,3,3,5,5,7,7]        ->  0
arr = [1,3,2,3,5,0]            ->  3
arr = [1,1,2,2]                ->  2
```

**Constraints:** `1 <= arr.length <= 1000`, `0 <= arr[i] <= 1000`.
The harness and bench draw past the length constraint (100000
numbers) to probe at scale; values stay in range in the harness and
reach 10000 in the bench.

Each arm is `fn count_elements(arr: Vec[i32]) -> i32` (the solution
arm as `Solution.count_elements`, taking `own Vec[i32]`). The answer
is at most the length and fits an `i32`.

## Approaches

| file | mechanism |
|---|---|
| `count_elements.kara` ★ | every value collected into a `Set`, then the elements whose successor the set contains counted by `filter`/`count`, duplicates one by one. O(n) |
| `count_elements_solution.kara` | the Solution template's arm: sort, then walk runs of equal values; a run counts in full when the next run is its successor. O(n log n) |
| `count_elements_brute.kara` | for each element, scan the whole array with `contains` for its successor. O(n^2) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's four
examples, a single 0, and the top of the value range with its
successor (`2 0 3 2 0 1`); 100000 numbers drawn from 0 to 1000
(`100000 numbers: 99911`); and 2000 random cases of 1 to 40 numbers
from 0 to 10 (`2000 random cases: 32927 in all, checksum
855345427`). The brute arm prints the same first and third lines, but
its big line runs the same draws on their first 2000 numbers only
(`first 2000 of 100000 numbers: 1690`). `count_elements.py` mirrors
the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: for each element, a scan for its successor. 1500
random cases of 1 to 12 numbers from 0 to 10, each with one more
number drawn for P4. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the count is between 0 and the length |
| P3 | reading the array backwards changes nothing |
| P4 | appending an element never lowers the count |
| P5 | shifting every value by the same amount changes nothing |
| P6 | the ★ arm's answer |

All 12,000 checks pass on every arm: `1500 cases: checksum
195890769, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 100000 numbers drawn from
0 to 10000. Every implementation prints `200 rounds of 100000
numbers: checksum 566859675`. The Rust version uses a `HashSet`; C a
presence bitmap over the value range; Go a `map`; Python a `set`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
