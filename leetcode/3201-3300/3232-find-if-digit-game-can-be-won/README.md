# 3232. Find if Digit Game Can Be Won

You are given an array of **positive** integers `nums`. Alice and Bob
are playing a game. In the game, Alice can choose **either** all
single-digit numbers or all double-digit numbers from `nums`, and the
rest of the numbers are given to Bob. Alice wins if the sum of her
numbers is **strictly greater** than the sum of Bob's numbers. Return
`true` if Alice can win this game, otherwise, return `false`.

```
nums = [1, 2, 3, 4, 10]     ->  false
nums = [1, 2, 3, 4, 5, 14]  ->  true
nums = [5, 5, 5, 25]        ->  true
```

**Constraints:** `1 <= nums.length <= 100`, `1 <= nums[i] <= 99`.

## Approaches

Every number is single-digit or double-digit, so Alice's two choices
are the two halves of one split, and she takes whichever sum is larger.
She loses only when the two sums are equal.

| file | mechanism |
|---|---|
| `digits.kara` ★ | the two sums kept side by side and compared with `!=`. O(n) |
| `digits_signed.kara` | one signed total, single digits added and double digits taken away, through `map` and `sum`. O(n) |
| `digits_partition.kara` | the numbers split with `nums.iter().cloned().partition(\|x\| x < 10)` into two `Vec[i64]` and their sums compared. O(n) |
| `digits_text.kara` | each number written out with `to_string()`, its length indexing a table of sums. O(n) |
| `digits_solution.kara` | a Rust solution as LeetCode's Rust users write it: `let (mut a, mut b) = (0, 0)` and a `for x in nums` loop; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (one double-digit number, two nines, and sums of 10 on each side);
every array of two single-digit numbers and one double-digit number,
with how many Alice wins and the results folded into a checksum; then
3000 random arrays of up to 100 numbers, the constraints' most, half
drawn freely and half built even (1 to 4 double-digit numbers and
single digits of 5 to 9 summing to the same, at most 84 numbers),
folded into a checksum. `digits.py` mirrors the ★ arm, and its output
is byte-identical.

```
[false, true, true, true, true, false]
two singles and a double: Alice wins 7245 of 7290, checksum 879882992
3000 random arrays: Alice wins 1443, checksum 734786712
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: Alice tries both choices, every number whose digits,
counted by repeated division by 10, number one, and then every number
whose digits number two; Bob gets the rest, and Alice wins when either
choice gives her the strictly larger sum. It draws 2000 random arrays
of 1 to 12 numbers, half of them built even, all before any arm
answers.

| | property |
|---|---|
| P1 | the result is the literal reading's |
| P2 | the array reversed: the same result |
| P3 | the array turned by one place: the same result |
| P4 | the array written twice over: the same result |
| P5 | 10, 1 and 9 added at the end: the same result |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, Alice wins 979: checksum
344601086, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays gives the same count
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: 10 taken for a single digit | P1 36, P5 988, P6 36 |
| M2 | ★: Alice's side fixed to the single digits | P1 906, P6 906 |
| M3 | signed: the double digits added, not taken away | P1 1021, P6 1021 |
| M4 | signed: only a larger single-digit sum wins | P1 906, P6 906 |
| M5 | partition: 9 put with the double digits | P1 393, P5 628, P6 393 |
| M6 | partition: the counts compared, not the sums | P1 1173, P5 305, P6 1173 |
| M7 | text: the numbers counted, not summed | P1 1173, P5 305, P6 1173 |
| M8 | text: only a larger double-digit sum wins | P1 73, P6 73 |
| M9 | solution: each single digit counted as 1 | P1 1021, P6 1021 |
| M10 | solution: the result turned round | P1 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 20000 arrays, half of 100 numbers, the
constraints' most, a single digit one time in 2, and half built even
as in the harness, all drawn before any is answered, each answered 50
rounds over, in all five languages. Every implementation prints `20000
arrays, 50 rounds: Alice wins 500850, checksum 119095929`.

BENCHTAB

## Verification

All five arms print the same output as `digits.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The partition arm was first written `let (single, double): (Vec[i64],
Vec[i64]) = nums.iter().partition(|x| x < 10);`. `karac check` refused
it (E0200: expected `(Vec[i64], Vec[i64])`, found `(Vec[ref i64],
Vec[ref i64])`) with no hint, and `karac fix` had nothing to apply. The
types are right, as Rust's `iter().partition` gives `Vec<&i64>` too, but
Kāra copies a `ref i64` to an `i64` without being asked in most places,
and the message does not name the repair, `.cloned()` before
`partition`, which the arm now has. It is held as a diagnostics finding.
The other three arms checked clean.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 11 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `let (mut a, mut b)` became
`let mut (a, b)`; and in the glue `&Vec<i64>` became `ref Vec[i64]`,
`|&x|` lost its `&` and `Solution::` became `Solution.`. `for x in nums`
over the owned vector and the `as i32` cast passed as written.

The harness's first draft tried every pair of numbers from 1 to 99 and
random arrays nudged toward a tie; Alice won all 9801 pairs and all but
2 of the 3000 arrays, so it was rebuilt around arrays that can tie.
