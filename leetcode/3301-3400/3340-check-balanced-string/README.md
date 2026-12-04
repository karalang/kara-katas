# 3340. Check Balanced String

You are given a string `num` of digits. It is balanced when the sum of
the digits at even indices equals the sum of the digits at odd indices.
Return whether `num` is balanced.

```
num = "1234"   ->  false   (1 + 3 = 4, 2 + 4 = 6)
num = "24123"  ->  true    (2 + 1 + 3 = 6, 4 + 2 = 6)
```

**Constraints:** `2 <= num.length <= 100`, `num` is digits only.

## Approaches

| file | mechanism |
|---|---|
| `balanced.kara` ★ | one pass over `num.bytes().iter().enumerate()`, each digit added at an even index and taken off at an odd one; balanced when the two cancel. O(n) |
| `balanced_steps.kara` | the two sums apart: the digits by `to_digit(10)`, those at even indices by `step_by(2)`, those at odd ones by `skip(1).step_by(2)`, each summed. O(n) |
| `balanced_pairs.kara` | the bytes two at a time with `chunks(2)`: each pair adds its first and takes off its second, a lone last digit only adds. O(n) |
| `balanced_recursive.kara` | by recursion: the difference from index `i` on is that digit less the difference from `i + 1` on, since every later index changes parity relative to it. O(n) |
| `balanced_solution.kara` | a Rust solution as LeetCode's Rust users write it: `num.bytes().enumerate()` folded into a pair of sums by the parity of the index, destructured in the `let`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (two equal digits, two that differ, and zeros), on one line; then
100 digits, the constraints' most (`90` fifty times, `45` fifty times,
and a `9`, 98 zeros and another `9`, which balance); then 2000 random
strings of 2 to 12 digits and 2000 of 100, from the first 1 to 10
digits, each made balanced by its last digit half the time when one
digit can do it, folded into a count of the balanced and a checksum.
`balanced.py` mirrors the ★ arm, and its output is byte-identical.

```
[false, true, true, false, true]
[false, false, true]
4000 random strings: 1129 balanced, checksum 758285842
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the digits at the even indices gathered into one list
and those at the odd indices into another, each digit's value found by
its place in `"0123456789"`, and the two lists' totals compared. It
draws 2000 random strings of 2 to 12 digits, half of them balanced by
their last digit where one can be, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the string written twice over: the same answer for an even length, and balanced for an odd one, whose second copy has its parities swapped |
| P3 | the string reversed: the same answer |
| P4 | a 0 put in front: the same answer |
| P5 | every digit d made 9 - d: the same answer for an even length, and for an odd one balanced exactly when the even indices' total is 9 more than the odd ones' |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 strings, 729 balanced: checksum 370138901, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same strings, `num[0::2]` and `num[1::2]` summed, gives
the same count and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every third index added, not every second | P1 458, P2 909, P3 165, P4 274, P5 138, P6 458 |
| M2 | ★: the odd indices added too | P1 586, P2 811, P5 129, P6 586 |
| M3 | steps: the odd sum starting from index 2 | P1 803, P2 615, P3 558, P4 1408, P5 405, P6 803 |
| M4 | steps: the even sum stepping by 3 | P1 578, P2 807, P3 333, P4 440, P5 315, P6 578 |
| M5 | pairs: each second digit read one low | P1 804, P2 869, P3 82, P4 133, P5 139, P6 804 |
| M6 | pairs: no pair ever taken as two | P1 675, P2 811, P3 100, P4 194, P5 223, P6 675 |
| M7 | recursive: the rest added, not taken off | P1 586, P2 811, P5 129, P6 586 |
| M8 | recursive: the last digit left out | P1 696, P2 847, P3 405, P5 498, P6 696 |
| M9 | solution: the odd digits left out | P1 675, P2 811, P3 100, P4 194, P5 223, P6 675 |
| M10 | solution: a 9 read as 0 | P1 45, P5 331, P6 45 |

## Benchmarks

The bench runs the ★ arm on 800000 strings of 100 digits, the
constraints' most, all cut before any is answered from a run of 4000100
random digits, each string starting 5 digits after the last, so that
drawing the digits does not outweigh the work, in all five languages.
Every implementation prints `800000 strings of 100 digits: 11147
balanced, checksum 712553186`. C writes the run of digits straight into
one buffer rather than joining one-digit strings.

BENCHTAB

## Verification

All five arms print the same output as `balanced.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `c.to_digit(10).unwrap()
as i64`, `digits.iter().step_by(2).sum()` and `skip(1).step_by(2)` into
annotated `i64`s, `bytes.chunks(2)` on the `Slice[u8]` that `bytes()`
gives with `pair[0] as i64 - '0' as i64`, and a recursive function over
a `Vec[char]` whose body is an `if` expression. The ★ arm took one
machine fix, and the harness, which walks the digits the same way, took
the same one: `num.bytes().enumerate()` drew E0236, since `bytes()`
gives a `Slice`, and iterator adaptors want an explicit `.iter()`, which
`karac fix` put in.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 5 fixes; a second run found nothing left. `struct Solution {}`
was added; `num.bytes().enumerate()` became
`num.bytes().iter().enumerate()`, as in the ★ arm; and in the glue
`&String` became `ref String`, `Solution::` became `Solution.` and
`num.clone()` was dropped. The `fold((0, 0), |(e, o), (i, b)| ..)`
with a block body, `(b - b'0') as i32` and the `let (even, odd)`
destructuring passed as written.
