# 2966. Divide Array Into Arrays With Max Difference

You are given an integer array `nums` of size `n` where `n` is a
multiple of 3 and a positive integer `k`.

Divide the array `nums` into `n / 3` arrays of size **3** satisfying
the following condition:

- The difference between **any** two elements in one array is **less
  than or equal** to `k`.

Return a **2D** array containing the arrays. If it is impossible to
satisfy the conditions, return an empty array. And if there are
multiple answers, return **any** of them.

```
nums = [1, 3, 4, 8, 7, 9, 3, 5, 1], k = 2  ->  [[1, 1, 3], [3, 4, 5], [7, 8, 9]]
nums = [2, 4, 2, 2, 5, 2], k = 2           ->  []
nums = [4, 2, 9, 8, 2, 12, 7, 12, 10, 5, 8, 5, 5, 7, 9, 2, 5, 11], k = 14
    ->  [[2, 2, 12], [4, 8, 5], [5, 9, 7], [7, 8, 5], [5, 9, 10], [11, 12, 2]]
```

**Constraints:** `n == nums.length`; `1 <= n <= 10^5`; `n` is a
multiple of 3; `1 <= nums[i] <= 10^5`; `1 <= k <= 10^5`.

Any answer is allowed, so every arm returns the same one: the numbers
sorted and cut into threes in order. Whenever any division works, that
one does, since three numbers neighbouring in sorted order spread no
more than any three that cover the same places. The answers then
compare as they are.

## Approaches

| file | mechanism |
|---|---|
| `divide.kara` ★ | sorted, then cut into threes in order, failing where three neighbours spread more than k. O(n log n) |
| `divide_counts.kara` | a counting sort: how many of each value up to the largest, then the values dealt out rising into an open array, checked as each one fills. O(n + max) |
| `divide_heap.kara` | every number in a `PriorityQueue`, smallest first, and three popped at a time, `heap.pop() ?? low` for the second and third. O(n log n) |
| `divide_tree.kara` | each distinct value and its count in a `SortedMap`, walked in key order to lay the values out, then cut by `map` over `0..n / 3` and refused by `any`. O(n log n) |
| `divide_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums` sorted in place, `nums.chunks(3)`, and `vec![]` for the empty answer, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's three examples, the
third, 18 numbers with k = 14, answered by the sorted cut, one of its
many answers; 99999 numbers, LeetCode's most that divide by 3, up to
20000 with k = 1 and k = 3, each as its count of arrays and a fold of
the answer; then how many divide and a checksum over 20000 random cases
of 3 to 60 numbers up to 10, 100 or 10^5 with k up to 3, 30 or 10^5.
Every k here and below is drawn from 0, one under LeetCode's least,
since k = 0 asks the same question. `divide.py` mirrors the ★ arm and
its output is byte-identical.

```
[[1, 1, 3], [3, 4, 5], [7, 8, 9]] []
[[2, 2, 2], [4, 5, 5], [5, 5, 7], [7, 8, 8], [9, 9, 10], [11, 12, 12]]
0 0 33333 228404078
20000 random cases: 10730 divided, checksum 755608789
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way of sharing the numbers into arrays of three
searched, the first number left always going with two of the others,
and the numbers divide when some way keeps every pair in every array
within k. It draws 2000 random cases of 3, 6 or 9 numbers up to 6, 20
or 100 with k up to 3, 10 or 40, all before any arm answers.

| | property |
|---|---|
| P1 | an answer exactly when the literal reading finds a way |
| P2 | the numbers reversed: the same answer |
| P3 | every number plus 7: every number of the answer plus 7 |
| P4 | k one higher: still an answer when there was one |
| P5 | an answer is n/3 arrays of three, each within k, that read in order are the numbers sorted |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 805 divided: checksum 784906883,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only the first two of each three compared | P1 304, P5 304, P6 304 |
| M2 | ★: the numbers cut into threes unsorted | P1 594, P2 1600, P5 1184, P6 1259 |
| M3 | counts: the largest value never dealt | P1 365, P5 644, P6 907 |
| M4 | counts: only the last two of each three compared | P1 318, P5 318, P6 318 |
| M5 | heap: only the last two of each three compared | P1 318, P5 318, P6 318 |
| M6 | heap: the largest popped first | P1 1195, P5 1992, P6 1992 |
| M7 | tree: the last array left off | P1 362, P5 643, P6 905 |
| M8 | tree: a spread of exactly k refused | P1 118, P6 118 |
| M9 | solution: each array put in front | P5 543, P6 543 |
| M10 | solution: a spread of k + 1 allowed | P1 108, P5 108, P6 108 |

## Benchmarks

The bench draws 2000 arrays of 999 numbers up to 300 with k up to 5,
so that a little over half divide, all first, then answers each 5
times by the ★ arm in all five languages, a fold of every answer in
the checksum. The C mirror sorts into one buffer and returns the count
of arrays. Every implementation prints `2000 arrays of 999 numbers, 5
rounds: checksum 473986189`.

BENCHTAB

## Verification

All five arms print the same output as `divide.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`arrays.push(open)` moving the full array out and `open = Vec.new()`
giving the name a new one, `while let Some(low) = heap.pop()`, and the
differential's recursive search taking `used` as `mut ref Vec[bool]`
with `let Some(first) = (0..n).find(..) else { return true; };`.

LeetCode's Rust template took 21 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the `mut
nums: Vec<i32>` parameter became `nums: own Vec[i32]` rebound by `let
mut nums = nums;`; `Vec<Vec<i32>>` and `Vec<i32>` became
`Vec[Vec[i32]]` and `Vec[i32]`; both `vec![]`s became `Vec.new()`; the
`&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::` took `.`,
and the `|&x|`s lost their `&`. `nums.chunks(3)`, `c[2] - c[0]` and
`c.to_vec()` passed as written.
