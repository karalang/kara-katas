# 2997. Minimum Number of Operations to Make Array XOR Equal to K

You are given a **0-indexed** integer array `nums` and a positive
integer `k`.

You can apply the following operation on the array **any** number of
times:

- Choose **any** element of the array and **flip** a bit in its
  **binary** representation. Flipping a bit means changing a `0` to `1`
  or vice versa.

Return *the **minimum** number of operations required to make the
bitwise* `XOR` *of **all** elements of the final array equal to* `k`.

**Note** that you can flip leading zero bits in the binary
representation of elements. For example, for the number `(101)_2` you
can flip the fourth bit and obtain `(1101)_2`.

```
nums = [2, 1, 3, 4], k = 1  ->  2
nums = [2, 0, 2, 0], k = 0  ->  0
```

**Constraints:** `1 <= nums.length <= 10^5`; `0 <= nums[i] <= 10^6`;
`0 <= k <= 10^6`.

## Approaches

| file | mechanism |
|---|---|
| `flips.kara` ★ | a flip changes one bit of one number, and so exactly one bit of the XOR of them all: the XOR folded with k, and each bit still set, by `count_ones()`, is one flip. O(n) |
| `flips_bits.kara` | bit by bit over the 21 bits 10^6 can set: the numbers holding it counted with `filter(..).count()`, and a flip where that count's parity differs from k's bit. O(21 n) |
| `flips_clear.kara` | the XOR folded by `iter().fold(k, ..)`, and its set bits counted by clearing the lowest with `x & (x - 1)` until none is left. O(n) |
| `flips_binary.kara` | the XOR written out in binary with the `{x:b}` format, and its `'1'` characters counted. O(n) |
| `flips_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.iter().fold(k, \|acc, &x\| acc ^ x).count_ones() as i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
numbers, LeetCode's most, every one 10^6, with k 0, 10^6 and 2^19 - 1;
then the flips' sum and a checksum over 20000 random lists of 1 to 100
numbers up to 10^6 with k up to 10^6. `flips.py` mirrors the ★ arm and
its output is byte-identical.

```
2 0
0 7 19
20000 random lists: flips 200141, checksum 583907584
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a breadth-first search over arrays one flip apart, from
`nums` until an array whose XOR is k, flipping bits 0 to 2 of any
number, one bit past the highest any number or k holds. It draws 2000
random lists of 1 to 3 numbers below 4 with k below 4, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers in reverse order: the same answer |
| P3 | k and the first number both XORed with the same mask, 1 to 7: the same answer |
| P4 | every number and k shifted left by 3: the same answer |
| P5 | k replaced by the XOR of the numbers: 0; and the first number with bit 4 flipped: one more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, flips 2025: checksum 471218109,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python breadth-first search over the same lists
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: k left out of the fold | P1 1247, P3 1561, P5 1523, P6 1247 |
| M2 | ★: OR in place of XOR | P1 1126, P3 1291, P5 1790, P6 1126 |
| M3 | bits: bit 4 and up never looked at | P4 1005, P5 2000 |
| M4 | bits: each parity compared with k's next bit | P1 1277, P3 1569, P4 1021, P5 1523, P6 1277 |
| M5 | clear: each set bit counted twice | P1 1501, P5 2000, P6 1501 |
| M6 | clear: the fold started at 0 | P1 1247, P3 1561, P5 1523, P6 1247 |
| M7 | binary: the 0 digits counted | P1 1519, P4 1501, P5 2000, P6 1519 |
| M8 | binary: OR in place of XOR | P1 1126, P3 1291, P5 1790, P6 1126 |
| M9 | solution: k left out of the fold | P1 1247, P3 1561, P5 1523, P6 1247 |
| M10 | solution: a sum in place of XOR | P1 924, P3 1210, P5 1790, P6 924 |

## Benchmarks

The bench draws 100 lists of 10^5 numbers up to 10^6, LeetCode's most,
each with a k, all first, then answers each 10 times by the ★ arm in
all five languages, every answer folded into the checksum. Every
implementation prints `100 lists of 100000 numbers, 10 rounds: checksum
643159678`. The fold is one XOR per number, which every compiler here
may vectorize.

BENCHTAB

## Verification

All five arms print the same output as `flips.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`count_ones()` on an `i64` giving an `i64`, `k >> b & 1` compared with
a count's parity, `f"{x:b}".chars().filter(|c| c == '1').count()`, and
the literal reading's arrays packed as base-8 digits into one `i64`.

LeetCode's Rust template took 10 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<i32>`
became `Vec[i32]`; the `|acc, &x|` and `|&x|` lost their `&`; the
`&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::` took `.`,
and the final `as i64` went. `fold(k, ..)` and `count_ones() as i32`
passed as written.
