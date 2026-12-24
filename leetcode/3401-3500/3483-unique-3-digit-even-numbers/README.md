# 3483. Unique 3-Digit Even Numbers

You are given an array of digits called `digits`.
Your task is to determine the number of distinct
three-digit even numbers that can be formed using
these digits. Each copy of a digit may be used at
most once per number, and numbers may not have
leading zeros.

```
digits = [1,2,3,4]    ->  12
digits = [0,2,2]      ->  2
digits = [6,6,6]      ->  1
digits = [1,3,5]      ->  0
```

**Constraints:** `3 <= digits.length <= 10`; each
digit is in `0..9`. Each arm is
`fn total_numbers(digits: Vec[i64]) -> i64` (the
solution arm as `Solution.total_numbers`; the
brute arm as `total_numbers_brute`), keeping
LeetCode's own method name (`totalNumbers`) for
the question. There are only `9 * 10 * 5 = 450`
such numbers, so the answer is small; it is an
`i64` throughout.

## Approaches

Count copies, not positions. A three-digit even
number is fixed by its hundreds digit (1..9, never
a leading zero), its tens digit (0..9) and its
units digit (even), and it is formable exactly
when the array holds at least as many copies of
each chosen digit value as the number uses. So
every arm is a way of walking the at most 450
candidate numbers against the digit multiset
without spending a copy twice or counting a
number twice when the array holds duplicates.

| file | mechanism |
|---|---|
| `unique_3_digit_even_numbers.kara` ★ | a frequency table over digit values, borrowed from and restored as digit values are chosen: hundreds `h` in 1..9, tens `t` in 0..9, units `u` over the even digits, decrementing `freq` on the way in and restoring it on the way out, counting each `(h, t, u)` whose copies remain; O(len + 450) |
| `unique_3_digit_even_numbers_solution.kara` | the Solution template's arm, backtracking DFS over the three positions: the distinct digit values present are collected once with their frequency counts, and the search fills hundreds, tens and units in turn, trying every distinct value with a copy left (skipping zero first and odd digits last), decrementing its count for the recursive call and restoring it on return; O(len + 10^3) |
| `unique_3_digit_even_numbers_brute.kara` | no frequency table, no digit-value loops: every ordered triple of distinct array indices `i != j != k`, keeping `digits[i] * 100 + digits[j] * 10 + digits[k]` when the hundreds digit is nonzero and the units digit even, inserted into a `Set` so duplicate digits cannot count a number twice; the answer is the set's size; O(len^3) |
| `differential.kara` | the three arms against a literal oracle that enumerates the even numbers 100..998 and tests each one's digits as a sub-multiset of the array, twelve more properties |

Idiomatic probing notes. Everything probed worked
as written, with no diagnostics to report:
`Vec.filled(10, 0)` frequency tables indexed and
borrowed/restored in place (`freq[h] -= 1` ...
`freq[h] += 1`), the stepped range
`(0..10).step_by(2)` for the even units digits,
the solution arm's recursion carrying the distinct
values as `values: ref Vec[i64]` beside
`freq: mut ref Vec[i64]` and `ans: mut ref i64`
(decremented, recursed on with `mut freq, mut
ans`, restored), `Set.new()` with `seen.insert(x)`
and `seen.len()` in the brute arm,
`digits.iter().rev().cloned().collect()` and
`digits.iter().cloned().collect()` for the
reversed and duplicated digit lists in the
differential, and the harness's
`shown.iter().map(|x| f"{x}").collect()` joined
with `" "`. No feature gap found; nothing here
needs a ledger row.

All three arms print the same 3 lines: the
examples above plus `[0,0,0]` (nothing but a
leading zero), `[2,0,2]`, all ten digits
`[0,1,2,3,4,5,6,7,8,9]` (328), `[8,8,8,8]`,
`[0,1,2]`, `[0,0,2]`, `[2,2,2]`, `[1,1,2]`,
`[1,2,2]`, `[0,4,6]`, `[9,8,7]`, the five even
digits `[0,2,4,6,8]`, the five odd digits
`[1,3,5,7,9]`, `[5,5,6]`, `[0,0,0,2]`,
`[3,4,4,4]` and `[0,1,3,5]`, space-joined (`12 2
1 0 0 2 328 1 3 1 1 1 2 4 2 48 0 1 1 3 6`); a big
case, the sum over 2000 formula arrays of length
10, digit `j` of array `i` being
`((i * 1103515245 + j * 1234567 + 3483) / 65536)
% 10`, sized so the brute arm's ordered-triple
scan still finishes while every arm is bounded by
the 450 possible answers, which sums to `462136`;
and 2000 random cases from the LCG (length 3..10,
each digit 0..9, drawn in that order, within the
constraints) (`2000 random cases: checksum
319767574`). The checksum folds in each answer as
`check = (check * 131 + got) % 1000000007`.
`unique_3_digit_even_numbers.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: enumerate every even number
from 100 to 998 and count it when its three digits
form a sub-multiset of the array, each digit value
needed no more times than the array holds it,
exactly as the statement reads -- no position
loops over the array, no search. 1500 random cases
from the LCG (length 3..10, each digit 0..9, so
duplicates, zeros and all-odd arrays are all
common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer lies between 0 and 450 |
| P3 | reversing the order the digits are listed in preserves the answer |
| P4 | adding one more digit copy never lowers the answer |
| P5 | making every digit odd (even `d` becomes `d + 1`) answers 0 |
| P6 | a single distinct even digit `d`, three copies, answers exactly 1 (`ddd`) |
| P7 | the answer is at most distinct-nonzero × distinct × distinct-even choices |
| P8 | removing the last digit copy never raises the answer |
| P9 | duplicating the whole array never lowers the answer |
| P10 | all ten digits once answer 328 |
| P11 | `[0,0,d]` answers 1 when `d` is nonzero (`d00`), else 0 |
| P12 | dropping every even digit answers 0 |
| P13 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum
792387466, 24000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 80000 random digit
arrays of length 10 from the LCG (each digit
0..9), folding each answer into the checksum.
Every implementation prints `80000 random cases:
checksum 13797453`; that sink was verified
identical across the Kara (MIR), Rust, C and
Python mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per case it draws ten digits and
runs the frequency-table loops (at most
`9 * 10 * 5 = 450` candidate checks, far fewer
when copies run out). The Go mirror is written
but untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 80 ms, Rust 47 ms (86 ms overflow-checks), C 33 ms, Python 1.63 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
