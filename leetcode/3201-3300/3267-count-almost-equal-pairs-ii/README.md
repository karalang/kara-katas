# 3267. Count Almost Equal Pairs II

**Attention**: In this version, the number of operations that can be
performed has been increased to **twice**.

You are given an array `nums` consisting of positive integers. We call
two integers `x` and `y` almost equal if both integers can become equal
after performing the following operation **at most twice**: choose
either `x` or `y` and swap any two digits within the chosen number.
Return the number of indices `i` and `j` in `nums` where `i < j` such
that `nums[i]` and `nums[j]` are almost equal. Note that it is allowed
for an integer to have leading zeros after performing an operation.

```
nums = [1023, 2310, 2130, 213]  ->  4
nums = [1, 10, 100]             ->  3
```

**Constraints:** `2 <= nums.length <= 5000`, `1 <= nums[i] < 10^7`.

## Approaches

Swaps never change which digits a number has, and a swap in each of two
numbers is the same as two swaps in one of them: if `s(x) = t(y)`, then
`y = t(s(x))`. So two numbers are almost equal exactly when at most two
swaps of the longer one's own digits give the other, a swap that moves a
0 to the front shortening it.

| file | mechanism |
|---|---|
| `pairs.kara` ★ | sorted ascending, each number lists in a `Set` every value up to two swaps of its own digits make, itself included, and counts how many earlier numbers hold one of them, from a `Map` of counts. O(n log n + n d^4) |
| `pairs_brute.kara` | every pair compared position by position, both written with seven digits: the differing positions must hold the same digits in both, and number none, two, three (a cycle, two swaps) or four that split into two swapped pairs. O(n^2 d) |
| `pairs_padded.kara` | no sorting: in the seven-digit form, leading zeros included, up to two swaps undo up to two swaps, so the relation is symmetric. Each number's padded swaps are computed arithmetically, `x + (d_j - d_i)(10^i - 10^j)`, and looked up in a `Map` of the values seen so far. O(n d^4) |
| `pairs_grouped.kara` | numbers grouped in a `SortedMap` by their seven digits sorted; within a group, sorted, each pair checked by whether the smaller is among the larger's values of up to two swaps, made on its text and parsed back. O(n log n + n d^4 + the sum of the group sizes squared) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: the number's `into_bytes`, the second swap starting after the first one's left end, a `HashSet` per number and a `HashMap` of counts; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and five
more (two swaps on one number, a cycle of four digits that needs three
swaps, a cycle of three that needs two, swaps that move zeros to the
front, and equal numbers), on one line; then four arrays of 500
numbers (one to three swaps of 1234567, of 1100220 and of 1002003, and
random numbers below `10^7`), on one line; then 2000 random arrays of 2
to 20 numbers, each up to four swaps of one of eight bases, folded into
a sum and a checksum. `pairs.py` mirrors the ★ arm, and its output is
byte-identical.

```
[4, 3, 1, 0, 1, 6, 3]
49782 98016 105523 1
2000 random arrays: pair sum 19474, checksum 93163575
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every pair, every sequence of at most two
operations, each on either number and each an exchange of two of that
number's digits, leading zeros kept as digits, with the two compared as
integers after each step. It draws 2000 random arrays of 2 to 8 numbers
of at most four digits, most of them up to four swaps of one of a
handful of bases so that almost equal pairs are common, all before any
arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the count lies between 0 and `n (n - 1) / 2` |
| P3 | the array reversed: the same count |
| P4 | the array followed by a copy of itself: four times the count, plus `n` for each number and its own copy |
| P5 | the count without the first number, plus the later numbers that the arm counts as a pair with it on their own: the same count |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, pair sum 3850: checksum 779432538, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, a recursive search over the swaps of either
number's digit string, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the second swap never undone, so swaps pile up | P1 249, P6 249 |
| M2 | ★: the numbers left unsorted | P1 479, P3 704, P4 704, P6 479 |
| M3 | brute: a cycle of three positions rejected | P1 551, P6 551 |
| M4 | brute: the third way to split four positions left out | P1 102, P6 102 |
| M5 | padded: the seventh power of ten left at 1 | P1 7, P3 10, P4 10, P6 7 |
| M6 | padded: digits read in base 9 | P1 1087, P3 515, P4 515, P6 1087 |
| M7 | grouped: the signature's digits left unsorted | P1 1189, P6 1189 |
| M8 | grouped: the smallest of a group never compared | P1 1409, P4 1791, P5 323, P6 1409 |
| M9 | solution: the second swap starting two after the first | P1 599, P6 599 |
| M10 | solution: a repeated number counted once | P1 240, P4 1412, P5 118, P6 240 |

## Benchmarks

The bench runs the ★ arm on 10 arrays of 2000 numbers below `10^7`,
each up to four swaps of one of five 7-digit bases, all drawn before any
is answered, in all five languages. Each language makes a fresh hash set
per number and keeps one hash map of counts per array: C an
open-addressing table, Rust `HashSet` and `HashMap`, Go maps and Python
`set` and `dict`. Every implementation prints `10 arrays of 2000
numbers: pair sum 2787989, checksum 807155778`.

BENCHTAB

## Verification

All five arms print the same output as `pairs.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written: `digits.swap` on a
`Vec[i64]` inside nested loops and swapped back; `match` on a length
with an or-pattern `0 | 2 | 3` and a block arm destructuring a 4-tuple;
`SortedMap` with `entry(..).or_insert(Vec.new()).push(x)`; and
`i64.parse(String.from_iter(twice.iter().cloned()))` on swapped
characters.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 39 fixes; a second run found nothing left. The `use
std::collections::{HashMap, HashSet};` line gave way to `struct Solution
{}`; `mut nums: Vec<i32>` became `nums: own Vec[i32]` with `let mut nums
= nums;` as the body's first line; `sort_unstable` became `sort`;
`HashMap` and `HashSet` became `Map` and `Set`, with `.new()`; `let mut
ans = 0` became `let mut ans: i32 = 0`; `for &x in &nums` and `for v in
&vis` became `for x in ref nums` and `for v in ref vis`;
`x.to_string().into_bytes()` became `x.to_string().bytes().to_vec()`;
`Self::to_num(&s)` became `Solution.to_num(s)`; `.copied()` became
`.cloned()`; `s: &[u8]` became `s: Slice[u8]`, and in its fold `|a, &c|`
lost its `&` and `(c - b'0') as i32` its cast, the widening from `u8`
being implicit; and in the glue `&Vec<i64>` became `ref Vec[i64]`,
`|&v|` lost its `&`, `Solution::` became `Solution.` and the final `as
i64` was dropped. The `b'0'` byte literal, `*cnt.entry(x).or_insert(0)
+= 1` and the swaps on a `Vec[u8]` passed as written.
