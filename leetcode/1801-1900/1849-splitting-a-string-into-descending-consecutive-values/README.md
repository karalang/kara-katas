# 1849. Splitting a String Into Descending Consecutive Values

You are given a string `s` that consists of only digits. Check if we can
split `s` into two or more non-empty substrings such that the numerical
values of the substrings are in descending order and the difference
between numerical values of every two adjacent substrings is equal to
`1`. For example, the string `s = "0090089"` can be split into `["0090",
"089"]` with numerical values `[90,89]`. The values are in descending
order and adjacent values differ by `1`, so this way is valid. Another
example, the string `s = "001"` can be split into `["0", "01"]`, `["00",
"1"]`, or `["0", "0", "1"]`. However all the ways are invalid because
they have numerical values `[0,1]`, `[0,1]`, and `[0,0,1]` respectively,
all of which are not in descending order. Return `true` if it is
possible to split `s` as described above, or `false` otherwise. A
substring is a contiguous sequence of characters in a string.

```
s = "1234"       ->  false
s = "050043"     ->  true      ["05","004","3"]
s = "9080701"    ->  false
s = "10009998"   ->  true      ["100","099","98"]
```

**Constraints:** `1 <= s.length <= 20`, `s` only consists of digits.

The arms are `fn split_string(s: String) -> bool`. A piece of 20 digits
can be worth up to 10^20 - 1, past `i64`, and Kāra checks overflow, so
each arm either bounds its first piece or reads in `u128`.

## Approaches

| file | mechanism |
|---|---|
| `split_string.kara` ★ | each first piece tried in turn, and from each a search for the rest, each next piece's digits read until its value reaches the one before, and taken when it is one below it. A first piece of 10^10 or more cannot be followed: a value one below it needs 10 digits more, and 11 + 10 is more than 20. O(n^3) |
| `split_string_wide.kara` | the ★ arm's search in `u128`, wide enough for any 20 digits, so no first piece is cut short; a next piece is checked as `value + 1 == prev`, which cannot go below zero. O(n^3) |
| `split_string_match.kara` | each first piece tried in turn, and the rest then forced: the next piece must read as the value one below the last, so that value's digits, as text, are looked for after any leading zeros with `starts_with`, and once a piece is 0 only zeros may follow. No search. O(n^2) |
| `split_string_stack.kara` | the ★ arm's search with an explicit stack of where the next piece starts, the value of the piece before and the count of pieces so far, in place of recursion. O(n^3) |
| `split_string_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `dfs` nested in the method, over `s.as_bytes()` in `u64`, the first piece bounded at 10^10), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, three more properties |

Every arm prints the same 4 lines: LeetCode's four examples (`FTFT`);
seven edges, one digit, one then zero, two zeros, a step down to zero
with zeros after it, a step back up after zero, leading zeros on the
first piece only, and ten steps down from 9 (`FTFTFTT`); the
constraints' most, twenty digits with a first piece of 10 digits and a
next of 9, 1 and nineteen zeros, twenty nines, twenty digits counting
down twice, and a first piece of 1 with eighteen leading zeros, then 0
(`TTFFT`); and 3000 random cases, half a run of values each one below
the last with some leading zeros and some digits changed, half 1 to 20
random digits (`3000 random cases: 867 split, checksum 139924981`).
`split_string.py` mirrors the ★ arm, and its output is byte-identical.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ and stack arms and the harness check clean as first
written. The wide arm first collected `c.to_digit(10).unwrap()`, a
`u32`, into a `Vec[u128]`; check refuses it with E0200, saying `collect`
does not convert its items, and `karac fix` widens each in the `map`, as
`(c.to_digit(10).unwrap()) as u128`. The match arm first read a digit
with `parse_int()`, which Kāra has not; check refuses it with E0236 and
points to `u128.parse(s)`, which it now uses. The Rust solution takes 12
fixes by `karac fix`'s count, and its diff is: the nested `fn dfs`
lifted out of the method to the top level, with `&[u8]` to `Slice[u8]`
and `usize` to `i64`; `struct Solution {}` added; `(s[j] - b'0') as u64`
to `(s[j] - b'0')`, which widens itself; `||` to `or` and `&&` to `and`;
`s.as_bytes()` to `s.bytes()`; and the harness's `s.clone()` to `s`,
since the parameter only borrows it. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every way to cut `s`, one cut or none after each digit but
the last, and of those with two or more pieces, any where each piece's
value is one below the one before. It makes 2000 draws, half a run of 2
to 4 values from up to 300 down, some pieces with a leading zero or two
and some with a digit changed, half 1 to 12 random digits, mostly small
ones; the 167 runs longer than 12 digits are dropped, leaving 1833
cases. Each arm meets up to five properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a leading zero added gives the same answer |
| P3 | a run of two or more values, each one below the last, splits |
| P4 | the run with one more piece, one below its last, still splits |
| P5 | the ★ arm's answer |

P3 and P4 apply to the runs left as built, P4 only when the run has not
reached 0. It checks clean as first written. All 33,170 checks pass on
every arm: `1833 cases: checksum 640673018, 33170 checks over 5 arms: 0
failures`, under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`. Python, over the same cases, gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The wide
arm's first edit was first to stop a piece only once it passed the last,
not when it reached it; a piece equal to the last is still never taken,
so it survived as an equivalent, and it now takes a piece two below the
last.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each next piece one above the last taken | P1 655, P2 27, P3 569, P4 566, P5 2620 |
| M2 | ★: no first piece of 100 or more tried | P1 377, P3 364, P4 366, P5 1508 |
| M3 | wide: each next piece two below the last taken | P1 649, P3 569, P4 566, P5 649 |
| M4 | wide: the whole string tried as the first piece | P1 1205, P5 1205 |
| M5 | match: anything taken after a piece of 0 | P1 467, P5 467 |
| M6 | match: only a piece's first digit passed over | P1 579, P3 552, P4 554, P5 579 |
| M7 | stack: each next piece equal to the last taken | P1 676, P2 25, P3 569, P4 566, P5 676 |
| M8 | stack: one piece counted as a split | P1 1034, P5 1034 |
| M9 | solution: one piece counted as a split | P1 1034, P5 1034 |
| M10 | solution: any smaller next piece taken | P1 1052, P5 1052 |

## Benchmarks

The bench builds one list of 10^4 strings of up to 20 digits once, half
a run of values from up to 32767 down, as many as fit, half 20 digits
from 0 to 2, and makes 5 * 10^5 calls of the ★ arm, each call's string
drawn from the checksum so far. Each call is handed the string itself,
not a copy. It checks clean as first written. Every implementation
prints `500000 calls: checksum 855446741`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.12 s against Rust's 0.10 s (0.12 s with overflow checks
on), C's 0.08 s and Go's 0.15 s; Python takes 3.6 s.
