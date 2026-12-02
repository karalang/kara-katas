# 2980. Check if Bitwise OR Has Trailing Zeros

You are given an **array** of **positive** integers `nums`.

You have to check if it is possible to select **two or more** elements
in the array such that the bitwise `OR` of the selected elements has
**at least** one trailing zero in its binary representation.

For example, the binary representation of `5`, which is `"101"`, does
not have any trailing zeros, whereas the binary representation of `4`,
which is `"100"`, has two trailing zeros.

Return `true` *if it is possible to select two or more elements whose
bitwise* `OR` *has trailing zeros, return* `false` *otherwise*.

```
nums = [1, 2, 3, 4, 5]  ->  true
nums = [2, 4, 8, 16]    ->  true
nums = [1, 3, 5, 7, 9]  ->  false
```

**Constraints:** `2 <= nums.length <= 100`; `1 <= nums[i] <= 100`.

An OR ends in a 0 bit only when every number in it does, so the answer
is whether two or more of the numbers are even.

## Approaches

| file | mechanism |
|---|---|
| `zeros.kara` ★ | the even numbers counted, returning at the second. O(n) |
| `zeros_pairs.kara` | every pair of places tried, `(nums[i] \| nums[j]) & 1 == 0`; a larger selection's OR has its lowest bit clear only if each of its pairs' does, so pairs are enough. O(n^2) |
| `zeros_filter.kara` | `filter` on the even numbers, then `take(2).count() == 2`, so the walk stops at the second. O(n) |
| `zeros_bits.kara` | `trailing_zeros` on each number, the ones with at least one ORed together as they come and counted, and the answer two or more of them with an OR that still has one. O(n) |
| `zeros_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.iter().filter(\|&&x\| x & 1 == 0).count() >= 2`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100
numbers, LeetCode's most, all odd, then with one even and with two;
then the count that has trailing zeros and a checksum over 20000 random
lists of 2 to 100 numbers up to 100, each even with a chance of 1 in 2,
1 in 20 or 1 in 200. `zeros.py` mirrors the ★ arm and its output is
byte-identical.

```
true true false
false false true
20000 random lists: 10897 with trailing zeros, checksum 723932494
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every selection of two or more places, its numbers
ORed together, and true when any of those ORs has its lowest bit clear.
It draws 2000 random lists of 2 to 8 numbers up to 16, each even with a
chance of 1 in 2, 1 in 4 or 1 in 8, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers in reverse order: the same answer |
| P3 | every number doubled: true |
| P4 | every number made odd, 2x + 1: false |
| P5 | every number plus 2, or one more odd number appended: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, 792 with trailing zeros: checksum
833768117, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same lists gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: one even number enough | P1 616, P6 616 |
| M2 | ★: the odd numbers counted | P1 1278, P3 2000, P4 2000, P5 215, P6 1278 |
| M3 | pairs: a number paired with itself | P1 616, P6 616 |
| M4 | pairs: AND in place of OR | P1 616, P6 616 |
| M5 | filter: one even number enough | P1 616, P6 616 |
| M6 | filter: only multiples of 4 counted | P1 440, P3 1208, P5 501, P6 440 |
| M7 | bits: one even number enough | P1 616, P6 616 |
| M8 | bits: only numbers with two trailing zeros taken | P1 440, P3 1208, P5 501, P6 440 |
| M9 | solution: three even numbers asked for | P1 395, P3 290, P6 395 |
| M10 | solution: the second bit tested | P1 935, P3 1208, P4 792, P5 856, P6 935 |

## Benchmarks

The bench draws 100000 lists of 100 numbers up to 100, LeetCode's
most, each even with a chance of 1 in 50, so a typical answer walks
most of its list, all first, then answers each 20 times by the ★ arm in
all five languages, every answer folded into the checksum. Every
implementation prints `100000 lists of 100 numbers, 20 rounds:
checksum 125274555`.

BENCHTAB

## Verification

All five arms print the same output as `zeros.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`x.trailing_zeros()` on an `i64`, `joined |= x`, a `filter` with
`take(2)` before `count`, and the differential's `mask >> i & 1 == 1`,
which parses as `((mask >> i) & 1) == 1` as in Rust.

LeetCode's Rust template took 9 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `|&&x|` lost both `&`s and `|&x|` its one; the
`&Vec<i64>` parameter became `ref Vec[i64]`, and `Solution::` took
`.`. The `x & 1 == 0` test passed as written: as in Rust, `&` binds
tighter than `==`.
