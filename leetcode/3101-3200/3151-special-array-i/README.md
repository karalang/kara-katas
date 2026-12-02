# 3151. Special Array I

An array is considered special if every pair of its adjacent elements
contains two numbers with different parity. You are given an array of
integers `nums`. Return `true` if `nums` is a special array, otherwise
return `false`.

```
nums = [1]           ->  true
nums = [2, 1, 4]     ->  true
nums = [4, 3, 1, 6]  ->  false
```

**Constraints:** `1 <= nums.length <= 100`, `1 <= nums[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `special.kara` ★ | each value against the one before it, returning `false` at the first pair of the same parity. O(n) |
| `special_xor.kara` | two neighbours differ in parity exactly when the low bit of their XOR is set, asked of every adjacent pair with `all`. O(n) |
| `special_parity.kara` | an alternating array's parities are fixed by the first value, so the value at `i` must have the parity of the first plus `i`, asked with `enumerate` and `all`. O(n) |
| `special_sum.kara` | neighbours of different parity have an odd sum; the odd adjacent sums counted with `filter(...).count()` and compared with `n - 1`. O(n) |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.windows(2).all(...)` over `Vec<i32>`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100
values, the constraints' longest, counting down from 100 (so
alternating), and the same with its last value made 2; then 3000 random
arrays of 1 to 12 values of 1 to 100, each built to alternate in parity
and then, half the time, one value redrawn, the special ones counted and
their indices folded into a checksum. `special.py` mirrors the ★ arm,
and its output is byte-identical.

```
true true false
100 values: true false
3000 random arrays: 2295 special, checksum 714588856
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every adjacent pair is looked at, and one of the two
must be even and the other odd. It draws 2000 random arrays the same way
as the arms' harness, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same answer |
| P3 | every value raised by 1: the same answer |
| P4 | the first value dropped (two or more values): `true` whenever the whole array is |
| P5 | the array written twice: `true` exactly when the array is, and its last and first values differ in parity |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 1529 special: checksum 52854886,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same arrays, every adjacent sum odd, gives the
same count and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first pair never compared | P1 111, P2 135, P5 225, P6 111 |
| M2 | ★: each value against the one two before it | P1 1301, P5 326, P6 1301 |
| M3 | xor: the high bits of the XOR read, not the low | P1 1270, P3 272, P5 25, P6 1270 |
| M4 | xor: OR taken, not XOR | P1 240, P3 471, P5 510, P6 240 |
| M5 | parity: every parity taken from the first value | P1 1413, P5 246, P6 1413 |
| M6 | parity: the first value's parity read as odd | P1 733, P2 747, P3 1529, P4 700, P6 733 |
| M7 | sum: one odd sum allowed to be missing | P1 175, P5 858, P6 175 |
| M8 | sum: the even sums counted | P1 1413, P5 246, P6 1413 |
| M9 | solution: neighbours required to match in parity | P1 1413, P5 246, P6 1413 |
| M10 | solution: windows of three compared end to end | P1 1301, P5 326, P6 1301 |

## Benchmarks

The bench runs the ★ arm on 10000 arrays of 100 values, the
constraints' longest, alternating in parity so that every pair is
compared, with one in four then broken at its last value (made equal to
the one before); all drawn before any is answered, each answered 90
rounds over, in all five languages. Every implementation prints `10000
arrays of 100 values, 90 rounds: 674910 special, checksum 924766406`.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 10 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; `.into_iter()`
was put after `nums.windows(2)`, which in Kāra gives the windows as a
`Vec[Slice[i32]]` rather than an iterator over them; and in the glue `Vec<...>` became
`Vec[...]`, `|&x|` became `|x|`, and `Solution::` became `Solution.`.
The `as i32` cast was kept as written.
