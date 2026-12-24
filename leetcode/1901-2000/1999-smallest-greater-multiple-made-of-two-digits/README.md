# 1999. Smallest Greater Multiple Made of Two Digits

Given an integer `k` and two digits `digit1` and `digit2`, return
the smallest integer that is strictly greater than `k`, is a
multiple of `k`, and whose decimal representation consists only of
`digit1` and `digit2`. If no such integer fits in a signed 32-bit
integer, return `-1`.

```
k = 4, digit1 = 0, digit2 = 4  ->  40
k = 7, digit1 = 1, digit2 = 2  ->  21
k = 5, digit1 = 0, digit2 = 0  ->  -1
```

**Constraints:** `1 <= k <= 1000`; `0 <= digit1, digit2 <= 9`; the
answer must be at most 2147483647, otherwise `-1`. The two digits
may be equal, and a leading zero is not a representation, so when
one digit is 0 every candidate starts with the other digit (and
when both are 0 there is no candidate at all).

Each arm is
`fn smallest_greater_multiple_two_digits(k: i64, digit1: i64, digit2: i64) -> i64`
(the solution arm as `Solution.smallest_greater_multiple_two_digits`;
the brute arm as `smallest_greater_multiple_two_digits_brute`).
There are only finitely many candidates: every length-1..10 string
over the two digits that stays within the cap, at most 2046 values.
Enumerating them in increasing numeric order -- by length first,
then lexicographically -- and stopping at the first multiple
strictly greater than `k` gives the answer, and exhausting them
gives `-1`. Note the strictness: `k = 999` with digits 9 and 9
answers 999999, not 999, and `k = 1000` with digits 1 and 0 answers
10000, not 1000.

## Approaches

| file | mechanism |
|---|---|
| `smallest_greater_multiple_two_digits.kara` ★ | BFS over the values themselves: a `VecDeque` seeded with the distinct nonzero digits ascending, children (`v * 10 + d`, within the cap) appended in ascending digit order, so values leave the queue in increasing numeric order. At most 2046 values |
| `smallest_greater_multiple_two_digits_solution.kara` | the Solution template's arm: length-and-mask enumeration as an iterator -- `(1..11).flat_map(...)` over mask ranges, a mask bit picking the larger or smaller digit most-significant-first, then `find` for the first strictly greater multiple within the cap |
| `smallest_greater_multiple_two_digits_brute.kara` | scan the multiples literally, `m = k, 2k, 3k, ...` up to the cap, checking each `m`'s digits; three obvious impossibilities (both digits 0; `k` even with both digits odd; `k` a multiple of 5 with neither digit 0 or 5) short-circuit, every other `-1` scans the whole range |
| `differential.kara` | the three arms against a literal candidate-enumeration oracle, eight more properties |

No language gap shaped these arms: `VecDeque` push/pop, `min`/`max`
on `i64`, and the solution arm's `flat_map`/`map`/`find` chain with
captured digits all work as written. The one piece of care is
duplicate digits: when `digit1 == digit2` the candidate set is a
single chain of repdigits, so the star arm deduplicates its digit
list before seeding and expanding (expanding by both copies of the
same digit would still be correct, just wasteful), and the solution
arm collapses to one mask per length.

The star and solution arms print the same 3 lines: the examples
above plus `(1, 1, 2)`, `(2, 1, 2)`, `(3, 0, 1)`, `(6, 2, 4)`,
`(8, 0, 8)`, `(9, 9, 0)`, `(10, 9, 9)`, `(1000, 1, 0)` and
`(999, 9, 9)` (`40 21 -1 2 12 111 24 80 90 -1 10000 999999`); a
big sweep of every `k` in 1..1000 against ten digit pairs
`(p, (3p + 1) % 10)` for `p` in 0..9 (`big sweep: 10000 combos,
7229 found, checksum 608281232`); and 2000 random cases from the
LCG (`k` in 1..1000, both digits in 0..9) (`2000 random cases:
1189 found, checksum 546759701`). Every checksum here folds in
`got + 1`, so a `-1` answer contributes 0 rather than dragging the
running checksum negative.
`smallest_greater_multiple_two_digits.py` mirrors the ★ arm, and
its output is byte-identical. The brute arm prints the same first
line, then 2000 constructed cases (`2000 constructed cases: 2000
found, checksum 269288258`): a witness value of 2 to 5 digits is
built from the two digits and kept only when a random divisor
`s` in 2..100 splits it as `witness = k * s` with `k <= 1000`, so
an answer always exists at most `s <= 100` scan steps away. Its
literal scan cannot take the big sweep or the random line, where
`-1` answers would each scan up to the cap.

## Differential

`differential.kara` holds copies of the three arms and a literal
oracle (generate every candidate value within the cap depth-first,
in no useful order, and keep the smallest strictly greater
multiple, with no early exit). 1500 constructed cases from the same
recipe as the brute harness, so an answer always exists within the
witness; the `-1` side is covered by the shown examples and by P6
and P7.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is a strictly greater multiple within the cap |
| P3 | the answer uses only the two digits |
| P4 | the answer beats the constructed witness |
| P5 | swapping the digits changes nothing |
| P6 | both digits zero: no answer |
| P7 | even `k` with both digits odd: no answer |
| P8 | restricting to one digit cannot improve the answer |
| P9 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 260291821, 18000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20000 random cases from the LCG (`k` in
1..1000, both digits in 0..9), folding each answer into the
checksum as `got + 1` so `-1` contributes 0. Every implementation
prints `20000 random cases: checksum 587316553`.

BENCHTAB

Measured by hand under the build lock (load average about 0.7-1.1),
medians of 15 runs: Kāra 56.9 ms, Rust 57.5 ms (57.2 ms with
overflow checks on), C 34.1 ms (its queue is a fixed stack array
where the others allocate a deque per case), and Python 2.83 s
(median of 5). The Go mirror is written but untested -- no Go
toolchain on this machine.
