# 2961. Double Modular Exponentiation

You are given a **0-indexed** 2D array `variables` where `variables[i]
= [a_i, b_i, c_i, m_i]`, and an integer `target`.

An index `i` is **good** if the following formula holds:

- `0 <= i < variables.length`
- `((a_i^b_i % 10)^c_i) % m_i == target`

Return *an array consisting of **good** indices in **any order***.

```
variables = [[2,3,3,10],[3,3,3,1],[6,1,1,4]], target = 2  ->  [0, 2]
variables = [[39,3,1000,1000]], target = 17              ->  []
```

**Constraints:** `1 <= variables.length <= 100`; `variables[i] ==
[a_i, b_i, c_i, m_i]`; `1 <= a_i, b_i, c_i, m_i <= 10^3`; `0 <= target
<= 10^3`.

Every arm returns the good indices rising, so the answers compare as
they are.

## Approaches

| file | mechanism |
|---|---|
| `double.kara` ★ | square and multiply: two modular powers, each squaring the base and halving the exponent. O(n log 1000) |
| `double_naive.kara` | repeated multiplication, one factor at a time and reduced as it goes, which the limit of 1000 on every exponent allows; the indices kept by `filter` over `0..n`. O(n * 1000) |
| `double_cycle.kara` | the last digits of a^1, a^2, ... repeat with period dividing 4, so a^b % 10 is read off a table of the first four; the outer power by a recursive square and multiply. O(n log 1000) |
| `double_bits.kara` | left-to-right binary powering: each exponent read from bit 10 down, squaring the running value and multiplying in the base on a set bit. O(n log 1000) |
| `double_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `qpow(mut a, mut n, m)` helper nested in the method, `&` and `>>=`, and the indices by `filter_map` over `iter().enumerate()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100
variables, LeetCode's most, with every part up to 1000, how many are
good for every target from 0 to 9; then a total and a checksum over
5000 random cases of 1 to 100 variables with parts up to 10 or 1000
and a target up to 9. `double.py` mirrors the ★ arm and its output is
byte-identical.

```
[0, 2] []
[12, 14, 0, 1, 1, 1, 0, 1, 4, 2]
5000 random cases: 17183 good, checksum 131034972
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a^b and then its last digit to the c taken as whole
numbers, multiplied out with no reduction, and only the final value
reduced mod m. It draws 2000 random cases of 1 to 8 variables with a,
b and c up to 6, m up to 20 and a target up to 9, small enough that no
whole power overflows, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the variables reversed: the indices mirrored, in reverse |
| P3 | every a raised by 10: the same indices |
| P4 | the variables written twice over: the indices, then each plus n |
| P5 | the indices rise strictly within range, none with m <= target |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 755 good: checksum 494799069,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same cases gives the same total and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the outer power one short | P1 578, P6 578 |
| M2 | ★: the base multiplied in on even bits | P1 629, P6 629 |
| M3 | naive: the inner power reduced mod 9 | P1 563, P3 688, P6 563 |
| M4 | naive: the outer power one factor short | P1 578, P6 578 |
| M5 | cycle: the cycle read one place along | P1 382, P6 382 |
| M6 | cycle: an even exponent's half returned unsquared | P1 414, P6 414 |
| M7 | bits: the running value never squared | P1 559, P6 559 |
| M8 | bits: the base multiplied in on clear bits | P1 534, P6 534 |
| M9 | solution: the base multiplied in on even exponents | P1 629, P6 629 |
| M10 | solution: the outer power taken mod 10 | P1 670, P5 187, P6 670 |

## Benchmarks

The bench draws 10000 lists of 100 variables with every part up to
1000 and a target up to 9, all first, then answers each 3 times by the
★ arm in all five languages, every good index folded into the checksum.
Every implementation prints `10000 lists of 100 variables, 3 rounds:
checksum 800592092`.

BENCHTAB

## Verification

All five arms print the same output as `double.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written,
the cycle arm's `filter(|(_, v)| ..)` and `map(|(i, _)| i)` over
`enumerate()` destructuring each pair in the closure's parameter.

LeetCode's Rust template took 24 `karac fix` edits in one run, the
wrapper included. The fix lifted the nested `qpow` out of the method
to the top level, its `mut a` and `mut n` parameters becoming plain
ones rebound with `let mut`;
`struct Solution {}` came for the `impl`; `Vec<Vec<i32>>` and
`Vec<i32>` became `Vec[Vec[i32]]` and `Vec[i32]`; `target as i64` lost
its widening cast; the `&Vec<Vec<i64>>` parameter became `ref
Vec[Vec[i64]]`; `Solution::` took `.`, and the `|&x|`s lost their `&`.
`n & 1`, `n >>= 1`, `filter_map` and `Some(i as i32)` passed as
written.
