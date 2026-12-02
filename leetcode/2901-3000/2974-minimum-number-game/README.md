# 2974. Minimum Number Game

You are given a **0-indexed** integer array `nums` of **even** length
and there is also an empty array `arr`. Alice and Bob decided to play a
game where in every round Alice and Bob will do one move. The rules of
the game are as follows:

- Every round, first Alice will remove the **minimum** element from
  `nums`, and then Bob does the same.
- Now, first Bob will append the removed element in the array `arr`,
  and then Alice does the same.
- The game continues until `nums` becomes empty.

Return *the resulting array* `arr`.

```
nums = [5, 4, 2, 3]  ->  [3, 2, 5, 4]
nums = [2, 5]        ->  [5, 2]
```

**Constraints:** `2 <= nums.length <= 100`; `1 <= nums[i] <= 100`;
`nums.length % 2 == 0`.

## Approaches

| file | mechanism |
|---|---|
| `game.kara` ★ | each round takes the two smallest left and Bob's goes in first, so the answer is the numbers sorted with each pair swapped by `swap(i, i + 1)`. O(n log n) |
| `game_heap.kara` | the game played on a smallest-first `PriorityQueue`: `while let Some(alice) = heap.pop()`, Bob pops, and Bob's number is pushed before Alice's. O(n log n) |
| `game_play.kara` | the game played as told: Alice and then Bob each search what is left for its smallest number and `remove` it. O(n^2) |
| `game_chunks.kara` | the numbers sorted, cut by `chunks(2)` into the rounds' pairs, and each pair written larger first by `flat_map`. O(n log n) |
| `game_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_unstable`, then `nums.swap(i, i + 1)` over `(0..nums.len()).step_by(2)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; checksums
of the answers for 100 numbers, LeetCode's most, falling from 100 and
all equal; then the sum of the first numbers and a checksum over 20000
random lists of 2 to 100 numbers, an even count, drawn up to 3, 10 or
100. `game.py` mirrors the ★ arm and its output is byte-identical.

```
[3, 2, 5, 4] [5, 2]
959691925 212013592
20000 random lists: first numbers 72046, checksum 915623778
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each round what is left sorted afresh, Alice taking the
first and Bob the second, Bob's appended and then Alice's. It draws
2000 random lists of 2 to 12 numbers, an even count, drawn up to 2, 5
or 50, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same answer |
| P3 | every number plus 5: every answer number plus 5 |
| P4 | every number doubled: every answer number doubled |
| P5 | a rearrangement of the numbers, each pair's first at least its second, and each pair's second at least the pair before's first |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, first numbers 12937: checksum
833044351, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same lists gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the pairs never swapped | P1 1604, P5 1604, P6 1604 |
| M2 | ★: the last pair never swapped | P1 1036, P5 1036, P6 1036 |
| M3 | heap: Alice's number appended first | P1 1604, P5 1604, P6 1604 |
| M4 | heap: a largest-first queue | P1 1896, P5 1896, P6 1896 |
| M5 | play: the largest taken | P1 1896, P5 1896, P6 1896 |
| M6 | play: the last number never searched | P1 1253, P2 1528, P5 1253, P6 1253 |
| M7 | chunks: each pair written as it lies | P1 1604, P5 1604, P6 1604 |
| M8 | chunks: the numbers never sorted | P1 1723, P2 1865, P5 1723, P6 1723 |
| M9 | solution: the numbers never sorted | P1 1723, P2 1865, P5 1723, P6 1723 |
| M10 | solution: the first pair never swapped | P1 1017, P5 1017, P6 1017 |

## Benchmarks

The bench draws 100000 lists of 100 numbers up to 100, LeetCode's most,
all first, then answers each 10 times by the ★ arm in all five
languages, each answer's first and last number folded into the
checksum. Every implementation prints `100000 lists of 100 numbers, 10
rounds: checksum 396481678`.

BENCHTAB

## Verification

All five arms print the same output as `game.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `chunks(2)` took the
`.into_iter()` an adaptor needs from the start, as 2943 learned, and
`flat_map` was handed `[pair[1], pair[0]].to_vec().into_iter()`. The
differential first compared each answer with
`found.iter().map(|x| x + 5).collect::<Vec[i64]>()`; the check refused
the turbofish (E0001), and `karac fix` wrote
`Vec[i64].from_iter(found.iter().map(|x| x + 5))`, for the doubled
answer too.

LeetCode's Rust template took 17 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the
`mut nums: Vec<i32>` parameter became `nums: own Vec[i32]` with a
`let mut nums = nums;` rebinding; `Vec<..>` became `Vec[..]`;
`sort_unstable` became `sort`; the `&Vec<i64>` parameter became
`ref Vec[i64]`; `Solution::` took `.`, and `|&x|` lost its `&`. The
`(0..nums.len()).step_by(2)` loop and the
`.into_iter().map(|x| x as i64).collect()` passed as written.
