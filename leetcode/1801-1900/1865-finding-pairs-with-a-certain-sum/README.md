# 1865. Finding Pairs With a Certain Sum

You are given two integer arrays `nums1` and `nums2`. Implement a data
structure that supports two kinds of query: add a positive integer to
the element of `nums2` at a given index, and count the pairs `(i, j)`
with `nums1[i] + nums2[j]` equal to a given value (`0 <= i <
nums1.length`, `0 <= j < nums2.length`).

Implement the `FindSumPairs` class:

* `FindSumPairs(nums1, nums2)` initializes the object with the two
  arrays.
* `add(index, val)` adds `val` to `nums2[index]`, that is,
  `nums2[index] += val`.
* `count(tot)` returns the number of pairs `(i, j)` with
  `nums1[i] + nums2[j] == tot`.

```
FindSumPairs([1,1,2,2,2,3], [1,4,5,2,5,4])
count(7), add(3, 2), count(8), count(4), add(0, 1), add(1, 1), count(7)
->  8, 2, 1, 11
```

**Constraints:** `1 <= nums1.length <= 1000`, `1 <= nums2.length <=
10^5`, `1 <= nums1[i] <= 10^9`, `1 <= nums2[i] <= 10^5`, `0 <= index <
nums2.length`, `1 <= val <= 10^5`, `1 <= tot <= 10^9`, and at most 1000
calls each to `add` and `count`.

Each arm is a `struct FindSumPairs` with `fn new(nums1: own Vec[i64],
nums2: own Vec[i64]) -> FindSumPairs`, `fn add(mut ref self, index: i64,
val: i64)` and `fn count(ref self, tot: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `find_sum_pairs.kara` ★ | the long list's values counted in a `Map`, each count moved on an `add`; a `count` walks the short list and looks up each number's partner among the counts. O(n2) to build, O(1) an add, O(n1) a count |
| `find_sum_pairs_grouped.kara` | the short list sorted into its distinct values, each with how many times it appears; a `count` looks each value up once, multiplies, and stops at the first value that reaches the total, as every number of the long list is at least 1 |
| `find_sum_pairs_both.kara` | both lists counted by value; a `count` walks the short list's distinct values and adds the product of each one's count and its partner's |
| `find_sum_pairs_sorted.kara` | the long list's values in a `SortedMap`, a value that no number holds any more taken out on an `add`; a `count` walks the short list. O(log n2) an add, O(n1 log n2) a count |
| `find_sum_pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `HashMap<i32, i32>` of the long list's values), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Each arm's harness runs a list of calls after the constructor and prints
the counts. Every arm prints the same 4 lines: LeetCode's example (`[8,
2, 1, 11]`); three edges, one number in each list with and without a
pair, the largest values, and a value moved away from its pairs onto new
ones (`[1, 0, 1] [1, 1] [4, 2, 2]`); the constraints' most, 1000 and
10^5 numbers from 1 to 1000 and then 2000 calls drawn at random, about
half of them adds (`the most: 1055 counts, 52734661 pairs, checksum
215689582`); and 300 random cases of 1 to 8 numbers in each list, from 1
to 10, with 1 to 20 calls (`300 random cases: 1575 counts, checksum
725556661`). `find_sum_pairs.py` mirrors the ★ arm, and its output is
byte-identical; a brute count over every pair in Python agrees with it
on 3000 more random cases. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, both and sorted arms and the harness check clean
as first written. The grouped arm was first written with `match
groups.last_mut() { Some(g) if g.0 == x => g.1 += 1, _ =>
groups.push((x, 1)) }`, and `Vec` has no `last_mut`: check refused it
with a remedy that writes through an index instead, and `karac fix`
rewrote the `match` as `if groups.len() > 0 and
groups[groups.len() - 1].0 == x { groups[groups.len() - 1].1 += 1; }
else { .. }`, its 1 fix, with the `else` block on one line, which `karac
fmt` lays out. The Rust solution takes 34 fixes by `karac fix`'s count,
and its diff is: `use std::collections::HashMap;` dropped; `Vec<i32>` to
`Vec[i32]` and `HashMap<i32, i32>` to `Map[i32, i32]`; `own` on the
constructor's two parameters; `HashMap::new()` to `Map.new()`; `for &x
in &nums2` to `for x in ref nums2`, and the same over `self.nums1`;
`&mut self` to `mut ref self` and `&self` to `self`; `let mut ans = 0`
to `let mut ans: i32 = 0`, as a literal beside an `i32` would otherwise
stay `i64`; `if let Some(&c) = self.cnt.get(&(tot - x))` to `if let
Some(c) = self.cnt.get(tot - x).cloned()`; and in the harness,
`Vec<i32>` to `Vec[i32]`, `FindSumPairs::new` to `FindSumPairs.new` and
an `as i64` dropped. The solution takes `i32`s and gives `i32`s, so its
harness narrows the lists and the calls. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the calls replayed on a copy of the long list, each count
trying every pair of places, one in each list. It runs 2000 random cases
of 1 to 8 numbers in each list, from 1 to 10, with 1 to 20 calls, about
half of them adds of 1 to 5 and the rest counts of 2 to 26. Each arm
meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the short list in reverse order gives the same counts |
| P3 | every number of the short list twice doubles every count |
| P4 | after the calls, the counts over every total there can be add up to every pair of places, once each |
| P5 | every number of both lists raised by one gives each count at a total two higher |
| P6 | the ★ arm's answers |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 412996265, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. Each is the
first edit tried but M4 and M7. The first edit tried at M4 gave every
copy of a repeated value a group of its own, which counts the same pairs
one copy at a time, an equivalent mutant. The first tried at M7 took a
value out while one number still held it, and the next `add` to that
number stopped on the missing key, a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the old value's count left as it was on an `add` | P1 1206, P3 1206, P4 1903, P6 4824 |
| M2 | ★: an `add` setting the number to `val`, not raising it by `val` | P1 987, P3 987, P5 911, P6 3948 |
| M3 | grouped: the walk stopped past half the total, not at the total | P1 883, P3 883, P4 1424, P6 883 |
| M4 | grouped: the short list left unsorted, so the walk can stop before a smaller value | P1 454, P2 451, P3 589, P4 925, P5 150, P6 454 |
| M5 | both: each value's partners counted once, not once for each copy of it | P1 605, P3 1452, P4 1094, P6 605 |
| M6 | both: an `add` counting the new value as `val` | P1 1381, P3 1381, P5 1156, P6 1381 |
| M7 | sorted: the first number holding each value counted twice when built | P1 1463, P3 1463, P4 2000, P6 1463 |
| M8 | sorted: each partner looked up one below where it is | P1 1532, P3 1532, P6 1532 |
| M9 | solution: an `add` raising the number by one less than `val` | P1 1200, P3 1200, P6 1200 |
| M10 | solution: a partner value counted once, however many numbers hold it | P1 1271, P3 1271, P4 1790, P6 1271 |

## Benchmarks

The bench builds the ★ arm once over 1000 and 10^5 random numbers from 1
to 1000, then makes 4 * 10^5 calls, each an `add` or a `count` as the
checksum so far draws it, with the index, the amount and the total drawn
the same way. C counts in an open-addressing hash table of its own, Rust
in `HashMap`, Go in a `map`. It checks clean as first written. Every
implementation prints `400000 calls: checksum 704816455`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 3.4 s against Rust's 2.8 s (2.7 s with overflow checks on),
C's 0.81 s and Go's 2.8 s; Python takes 14.7 s.
