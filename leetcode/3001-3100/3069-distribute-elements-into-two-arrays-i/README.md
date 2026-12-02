# 3069. Distribute Elements Into Two Arrays I

You are given a **1-indexed** array of **distinct** integers `nums` of
length `n`.

You need to distribute all the elements of `nums` between two arrays
`arr1` and `arr2` using `n` operations. In the first operation, append
`nums[1]` to `arr1`. In the second operation, append `nums[2]` to
`arr2`. Afterwards, in the `i`-th operation:

- If the last element of `arr1` is **greater** than the last element of
  `arr2`, append `nums[i]` to `arr1`. Otherwise, append `nums[i]` to
  `arr2`.

The array `result` is formed by concatenating the arrays `arr1` and
`arr2`.

Return *the array* `result`.

```
nums = [2, 1, 3]     ->  [2, 3, 1]
nums = [5, 4, 3, 8]  ->  [5, 3, 4, 8]
```

**Constraints:** `3 <= n <= 50`; `1 <= nums[i] <= 100`; all elements
in `nums` are distinct.

## Approaches

| file | mechanism |
|---|---|
| `split.kara` ★ | the rule played out: two `Vec`s started with the first two values, each later value pushed onto the one whose `last()` is larger, then `extend` with the second. O(n) |
| `split_sides.kara` | one pass labels each value with its side, keeping only the two last values; the result is two `filter`s over the labels `chain`ed. O(n) |
| `split_fold.kara` | the pair of arrays carried through a `fold` over the values after the first two, each step pushing onto one side and handing the pair on. O(n) |
| `split_recursive.kara` | a function places the value at i and calls itself for i + 1, the two arrays lent down the calls as `mut ref`. O(n) time and stack |
| `split_solution.kara` | a Rust solution as LeetCode's Rust users write it: `vec![nums[0]]` and `vec![nums[1]]`, the two `Option`s from `last()` compared directly, `arr1.extend(arr2)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's two examples; 50 values,
LeetCode's most, rising (every value after the first goes to arr2),
falling (the two sides alternate), and shuffled; then the total length
of arr1 and a checksum over 20000 random arrays of 3 to 50 distinct
values from 1 to 100, the first n of a Fisher-Yates shuffle. `split.py`
mirrors the ★ arm and its output is byte-identical.

```
[2, 3, 1] [5, 3, 4, 8]
[1, 2, 3, ..., 50]
[50, 48, 46, ..., 2, 49, 47, ..., 1]
[74, 43, 37, 12, 97, ...]
20000 random arrays: arr1 lengths 263045, checksum 14786922
```

(the three long lines are shortened here; `split.py` prints them whole)

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, its 1-indexed operations kept through an `at(i)` that
reads `nums[i - 1]`: `nums[1]` to arr1, `nums[2]` to arr2, then each
`nums[i]` for i from 3 to n by the rule, the two arrays concatenated.
It draws 2000 random arrays of 3 to 10 distinct values from 1 up to
10, 20 or 100, all before any arm answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | a rearrangement of nums, starting with nums[0] |
| P3 | 1000 added at the end: it lands at the end of arr1 when arr1's last value is the larger, otherwise at the very end |
| P4 | every value doubled: the result doubled |
| P5 | the last value dropped: the result without it |
| P6 | each arm agrees with at least three of the other four |

A first P3 claimed that every value v made 101 - v sends each later
value to the other side. It fails on most arrays, all five arms alike:
the sides' last values change once a value goes the other way, so the
comparisons after it are not mirrored. It was replaced.

The differential prints `2000 arrays, arr1 lengths 6454: checksum
703380082, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M7 replaces a mutant that started the deal at
the fourth value: on a three-value array cut to two by P5 it read past
the end and stopped the whole run.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the value sent where the last is smaller | P1 2000, P3 2000, P6 2000 |
| M2 | ★: the third value never dealt | P1 2000, P2 2000, P6 2000 |
| M3 | sides: the first value labelled for arr2 | P1 1525, P2 1525, P3 1422, P6 1525 |
| M4 | sides: arr1's last value never moved on | P1 724, P3 440, P6 724 |
| M5 | fold: the first values compared, not the last | P1 1066, P3 675, P6 1066 |
| M6 | fold: the second value dealt again | P1 2000, P2 2000, P3 756, P6 2000 |
| M7 | recursive: the last value never dealt | P1 2000, P2 2000, P3 2000, P5 1751, P6 2000 |
| M8 | recursive: the two sides swapped | P1 2000, P3 2000, P6 2000 |
| M9 | solution: arr2 started with nums[0] | P1 2000, P2 2000, P3 979, P6 2000 |
| M10 | solution: arr2 put first | P1 2000, P2 2000, P3 1011, P6 2000 |

## Benchmarks

The bench builds 20000 arrays of 50 distinct values, LeetCode's most,
all first, then distributes each 40 times by the ★ arm in all five
languages, two of each result's values, chosen by the round, folded
into the checksum. C mallocs both arrays per call and copies the
second after the first. Every implementation prints `20000 arrays of 50
values, 40 rounds: checksum 555359764`.

BENCHTAB

## Verification

All five arms print the same output as `split.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The sides and fold arms were first written with Rust's `let (mut
last1, mut last2) = ..` and `let (mut arr1, arr2) = ..`. The check
refused `mut` inside a pattern (E0001): in Kāra `mut` goes before the
whole pattern and makes every binding mutable, and `karac fix` rewrote
them to `let mut (last1, last2)` and `let mut (arr1, arr2)`. The
second makes `arr2` mutable though nothing changes it, and no warning
says so. The other two checked clean as written: `arr1.last().unwrap()
> arr2.last().unwrap()` and `mut ref Vec[i64]` parameters pushed
through a recursion.

LeetCode's Rust template took 15 `karac fix` edits in one run, the glue
included: `struct Solution {}` came for the `impl`; `vec![nums[0]]`
became the list literal `[nums[0]]`; `for &x in nums.iter().skip(2)`
became `for x in ..`, `arr1.push(x)` reading through the reference
unchanged; `Vec<i32>` became `Vec[i32]`, `&Vec<i64>` became `ref
Vec[i64]`, `|&x|` became `|x|` and `Solution::` became `Solution.`.
The comparison of two `Option[ref i32]`s, `arr1.last() >
arr2.last()`, passed as written.
