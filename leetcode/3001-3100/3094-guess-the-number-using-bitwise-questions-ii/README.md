# 3094. Guess the Number Using Bitwise Questions II

There is a number `n` between `0` and `2^30 - 1` (both inclusive) that
you have to find.

There is a pre-defined API `int commonBits(int num)` that helps you with
your mission. But here is the challenge, every time you call this
function, `n` changes in some way. The API does the following:

- Calculate count of bits that both `n` and `num` have the same value
  in that position of their binary representation.
- `n = n XOR num`
- Return the calculated count.

Return *the number* `n`.

```
n = 31  ->  31
n = 33  ->  33
```

**Constraints:** `0 <= n <= 2^30 - 1`; `0 <= num <= 2^30 - 1`; if you
ask for some `num` out of the given range, the output wouldn't be
reliable.

## Approaches

Asked with `0`, the API changes nothing and counts the zero bits of n.
Asked with the single bit `1 << i`, it counts the same places except
bit i, which now agrees when it is set and disagrees when it is clear:
one more than the zeros count when the bit is set, one fewer when it is
clear. That question also flips bit i of n, which a second one flips
back.

The arms take the API as `api: mut ref Api`, a struct whose
`common_bits` method answers as the statement says; it stands in for
LeetCode's global `commonBits`, which Kāra, with no mutable globals,
does not have.

| file | mechanism |
|---|---|
| `guess.kara` ★ | the zeros counted with `0`, then each bit asked, compared with that count, and asked again to flip n back. 61 questions |
| `guess_pairs.kara` | each bit asked twice in a row: the first answer counts the bit as it was and the second after the flip, so the first is the larger exactly when it was set. 60 questions |
| `guess_running.kara` | the zeros counted once, each bit asked once and never flipped back, the zeros count moved by one the other way after each flip. 31 questions |
| `guess_chain.kara` | the pairs as an iterator chain: `filter` keeping the bits whose first question answers more than the second, both asked inside its closure through the captured `mut ref Api`, then `map` and `sum` |
| `guess_solution.kara` | a Rust solution as LeetCode's Rust users write it, each bit asked twice in `i32`, with the API passed in, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the hidden number, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 0 and 2^30
- 1; then 20000 random numbers below 2^30, how many were found and a
checksum of the answers. `guess.py` mirrors the ★ arm, and its output is
byte-identical.

```
31 33
0 1073741823
20000 random numbers: 20000 found, checksum 532451031
```

## Differential

`differential.kara` holds copies of the five arms and an API of its own
that answers as the statement says and also counts the questions and
marks any that is neither `0` nor a single bit below 2^30. The literal
reading here is the hidden number itself. It draws 2000 numbers below
2^30, 0, 2^30 - 1 and every single bit among them, each with a random
mask, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the hidden number |
| P2 | at most 61 questions |
| P3 | asked again on the same API, from where n now stands: that n |
| P4 | the number XOR the mask: the answer XOR the same mask |
| P5 | every question is `0` or a single bit below 2^30 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 numbers: checksum 721343266, 60000 checks
over 5 arms: 0 failures` under every lane in Verification, and the same
numbers drawn in Python give the same checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a bit read as set when the count drops | P1 2000, P3 2000, P6 2000 |
| M2 | ★: n never flipped back | P1 1997, P3 1997, P4 2000, P6 1997 |
| M3 | pairs: a bit read as set when the second answer is larger | P1 2000, P3 2000, P6 2000 |
| M4 | pairs: the second question asked with 0 | P1 1999, P3 1999, P4 2000, P6 1999 |
| M5 | running: a set bit not counted as a new zero | P1 1968, P3 1996, P4 2000, P6 1968 |
| M6 | running: the zeros counted one too many | P1 1999, P3 1999, P4 1317, P6 1999 |
| M7 | chain: the bits whose second answer is larger kept | P1 2000, P3 2000, P6 2000 |
| M8 | chain: each bit added as its place, not its value | P1 1999, P3 1999, P4 2000, P6 1999 |
| M9 | solution: the second answer taken as one less than the first | P1 1999, P3 1999, P4 2000, P6 1999 |
| M10 | solution: the top bit never asked | P1 955, P3 955, P4 976, P6 955 |

## Benchmarks

The bench draws 30000 hidden numbers below 2^30, then finds each by the
★ arm in all five languages, through an API that loops over the 30 bit
places on every question, every answer folded into the checksum. Every
implementation prints `30000 hidden numbers: checksum 829481471`.

BENCHTAB

## Verification

All five arms print the same output as `guess.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of our own checked clean as written, the chain arm's
`filter` closure calling the captured `mut ref Api` twice included.

LeetCode's Rust template calls a global `unsafe fn commonBits(num: i32)
-> i32`; the solution arm takes `api: &mut Api` instead, the only change
from it, and took 8 `karac fix` edits in one run, the glue included:
`struct Solution {}` was added; `&mut Api` became `mut ref Api` in both
signatures; the `(1 << i) as i64` casts on the questions were dropped;
`Solution::` became `Solution.`, the call gained `mut api`, and the
glue's `as i64` on the `i32` answer was dropped.
