# 3079. Find the Sum of Encrypted Integers

You are given an integer array `nums` containing **positive** integers.
We define a function `encrypt` such that `encrypt(x)` replaces **every**
digit in `x` with the **largest** digit in `x`. For example,
`encrypt(523) = 555` and `encrypt(213) = 333`.

Return *the **sum** of encrypted elements*.

```
nums = [1, 2, 3]     ->  6
nums = [10, 21, 31]  ->  66
```

**Constraints:** `1 <= nums.length <= 50`; `1 <= nums[i] <= 1000`.

## Approaches

The encrypted value is the largest digit times the repunit with as many
ones as the value has digits (523 is 5 x 111); the arms find the two
pieces in different ways.

| file | mechanism |
|---|---|
| `encrypted.kara` ★ | each value's digits peeled off by `% 10`, the largest kept and the repunit grown one digit per digit. O(n log V) |
| `encrypted_text.kara` | as text: `f"{x}"`, its largest digit by `chars().max()`, that character collected once per character, and `i64.parse` |
| `encrypted_recursive.kara` | three small recursions on `x / 10`: the largest digit, the width, and the value rebuilt from the largest digit repeated |
| `encrypted_fold.kara` | the digits collected into a `Vec` by a loop, and the encrypted value folded from them with the largest in every place |
| `encrypted_solution.kara` | a Rust solution as LeetCode's Rust users write it: `to_string()`, `chars().max()` and `to_digit(10)`, then `(0..s.len()).fold`, carried to Kāra by `karac fix` and one edit by hand (see Writing it) |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; the sum
over every value from 1 to 1000, and over 1000 alone; then 20000
random arrays of 1 to 50 values from 1 up to 9, 100 or 1000.
`encrypted.py` mirrors the ★ arm, and its output is byte-identical.

```
6 66
713386 1111
20000 random arrays: sum 130854797, checksum 620149886
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each value written out, every digit replaced by the
largest with `String.replace`, the text parsed back, and the results
summed. It draws 2000 random arrays of 1 to 12 values from 1 up to 9,
100 or 1000 (the solution arm sums in `i32`, as LeetCode's signature
has it, so the values stay within the constraints), all before any arm
answers.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | the values in reverse order: the same sum |
| P3 | every value given twice: the sum doubled |
| P4 | a 9 appended: the sum plus 9 |
| P5 | every value replaced by its own encryption: the same sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, sum 3363547: checksum 694043043,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading of the same arrays, `int(max(str(x)) *
len(str(x)))`, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last digit peeled taken for the largest | P1 1170, P5 1170, P6 1170 |
| M2 | ★: the leading digit never peeled | P1 2000, P4 2000, P5 1144, P6 2000 |
| M3 | text: the smallest digit taken | P1 1301, P5 1301, P6 1301 |
| M4 | text: a 0 written after each value | P1 2000, P4 2000, P6 2000 |
| M5 | recursive: the leading digit left out of the largest | P1 1855, P4 2000, P5 1144, P6 1855 |
| M6 | recursive: 10 counted one digit wide | P1 136, P5 136, P6 136 |
| M7 | fold: the smallest digit taken | P1 1301, P5 1301, P6 1301 |
| M8 | fold: one digit fewer folded | P1 2000, P4 2000, P6 2000 |
| M9 | solution: one digit fewer folded | P1 2000, P4 2000, P6 2000 |
| M10 | solution: the smallest digit taken | P1 1301, P5 1301, P6 1301 |

## Benchmarks

The bench builds 200 arrays of 1000 values up to 10^9, all first, then
sums each 25 times by the ★ arm in all five languages, every sum folded
into the checksum. Every implementation prints `200 arrays of 1000
values up to 10^9, 25 rounds: checksum 974565690`.

BENCHTAB

## Verification

All five arms print the same output as `encrypted.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The text arm first parsed with Rust's turbofish shape,
`encrypted.parse[i64]()`. Kāra has no call-site type arguments, and
`karac check` said so (E0001) and named the form, which `karac fix`
wrote: `i64.parse(encrypted)`. The other three arms of my own checked
clean as written.

LeetCode's Rust template took 9 `karac fix` edits in its first run and
was then refused once with no machine-applicable fix: the closure's
`(0..s.len()).fold(0, |acc, _| acc * 10 + mx)`, with `mx` an `i32`,
gets an `i64` seed in Kāra (an unsuffixed literal takes the default,
and `mx` widens into it), so the `.sum()` returned as `i32` was refused
E0200 ("implicit coercion from 'i64' to 'i32' would narrow") with only
the bare `as i32` advice. Fed back, it took `.sum() as i32` by hand.
Rust types that seed `i32` from the closure. The same fold returned
straight from an `i32` function checks clean, as the expected type
reaches the seed there; through `map(..).sum()` it does not. The edits
that did apply: `struct Solution {}` was added, `Vec<i32>` became
`Vec[i32]`, `|&x|` became `|x|` and `Solution::` became `Solution.`,
the glue's `&Vec<i64>` became `ref Vec[i64]`, and a later run dropped
the glue's `as i64`.
