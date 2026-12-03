# 3280. Convert Date to Binary

You are given a string `date` representing a Gregorian calendar date in
the `yyyy-mm-dd` format. `date` can be written in its binary
representation obtained by converting year, month, and day to their
binary representations without any leading zeroes and writing them down
in `year-month-day` format. Return the binary representation of `date`.

```
date = "2080-02-29"  ->  "100000100000-10-11101"
date = "1900-01-01"  ->  "11101101100-1-1"
```

**Constraints:** `date.length == 10`, `date[4] == date[7] == '-'`, and
all other `date[i]`'s are digits; `date` is a valid Gregorian calendar
date between Jan 1st, 1900 and Dec 31st, 2100, both inclusive.

## Approaches

| file | mechanism |
|---|---|
| `date.kara` ★ | the statement as it reads: `split("-")`, each part parsed with `i64.parse` and written with the `b` format spec, `f"{x:b}"`, then `join("-")`. O(1) |
| `date_division.kara` | by hand: each part's digits accumulated from the date's bytes, then written in binary by repeated division by two, the remainders collected lowest first and reversed. O(1) |
| `date_shift.kara` | from the top bit down: the parts taken from the fixed positions of `yyyy-mm-dd` by slicing, each one's highest set bit found, then its bits read off with shifts and masks. O(1) |
| `date_recursive.kara` | recursively: the binary of `x` is the binary of `x / 2` followed by `x % 2`; the parts from `split_once` twice. O(1) |
| `date_solution.kara` | a Rust solution as LeetCode's Rust users write it: `split('-')`, `format!("{:b}", s.parse::<i32>().unwrap())`, `collect::<Vec<String>>()` and `join("-")`; carried to Kāra by `karac fix` and one edit by hand |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and two more
(the last date allowed, and one whose parts are all powers of two), one
line each; then every valid date from 1900-01-01 to 2100-12-31, each
answer's bytes folded into a checksum. `date.py` mirrors the ★ arm, and
its output is byte-identical.

```
2080-02-29 -> 100000100000-10-11101
1900-01-01 -> 11101101100-1-1
2100-12-31 -> 100000110100-1100-11111
2048-08-16 -> 100000000000-1000-10000
73414 dates: answer length 1504723, checksum 326018089
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each of the year, month and day written as 32 bits, the
leading zeros then stripped, and the three joined with dashes. It draws
2000 random valid dates from 1900-01-01 to 2100-12-31, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the answer is three runs of 0s and 1s joined by two dashes, each run starting with 1 |
| P3 | each run read back as binary gives the date's own number |
| P4 | the day doubled, when that is still a day of the month: the day's run with a 0 appended |
| P5 | each run depends on its own number only: the year's run is that of `year-01-01`, the month's of `1900-month-01`, the day's of `1900-01-day` |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 dates, answer length 40988: checksum 118787649, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same dates, with `bin(x)[2:]`, gives the same
length and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each part zero-padded to 8 places | P1 2000, P2 2000, P3 2000, P4 961, P5 2000, P6 2000 |
| M2 | ★: each part halved before it is written | P1 2000, P2 237, P3 2000, P4 555, P5 237, P6 2000 |
| M3 | division: every bit written inverted | P1 2000, P2 2000, P3 2000, P4 961, P5 2000, P6 2000 |
| M4 | division: the remainders left lowest first | P1 1993, P2 1750, P3 1993, P4 961, P5 1750, P6 1993 |
| M5 | shift: the search for the top bit stopping one short | P1 2000, P2 1678, P3 2000, P4 811, P5 1678, P6 2000 |
| M6 | shift: the day read from its last digit only | P1 1427, P2 200, P3 1427, P4 450, P5 200, P6 1427 |
| M7 | recursive: the recursion stopping at 2 | P1 1678, P2 1678, P3 1678, P4 811, P5 1678, P6 1678 |
| M8 | recursive: the lowest bit written first | P1 1993, P2 1750, P3 1993, P4 961, P5 1750, P6 1993 |
| M9 | solution: each part one more | P1 2000, P3 2000, P4 961, P6 2000 |
| M10 | solution: the parts joined by two dashes | P1 2000, P2 2000, P3 2000, P4 961, P5 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on every valid date from 1900-01-01 to
2100-12-31, 73414 of them, written out before any is converted, then
converted 40 times over, in all five languages. Rust uses
`format!("{:b}")`, Go `strconv.FormatInt(v, 2)` and Python `f"{x:b}"`;
C, whose `printf` has no binary conversion before C23, writes the bits
by hand into a fresh buffer per part, as the others allocate a string
per part. Every implementation prints
`73414 dates, 40 rounds: answer length 60188920, checksum 721578602`.

BENCHTAB

## Verification

All five arms print the same output as `date.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm was first written with `part.parse_int()`, which Kāra refuses
E0236: "no method 'parse_int' on type 'Str': a string is parsed by the
type it becomes: `i64.parse(s)`". `karac fix` had no fix for it, so the
advice was applied by hand, `i64.parse(part).unwrap()`. The `b` format
spec inside an f-string, `f"{...:b}"`, then passed as written. The
harness first folded each byte as `b as i64`, which `karac check` warns
is an unnecessary cast (`u8` widens to `i64` implicitly); the cast was
taken out. The division arm's `(b - b'0') as i64` drew the same warning,
and `karac fix` removed the cast (1 fix). The recursive arm's
`.collect::[Vec[String]]().join("-")` is refused, Kāra having no
call-site type arguments; `karac fix` rewrote it to
`Vec[String].from_iter(...).join("-")` (2 fixes). The shift arm, with
`date[0..4]` slices passed to `i64.parse`, checked clean as written.

LeetCode's Rust solution, with the glue, first took 4 fixes from `karac
fix`, among them these: the turbofish `collect::<Vec<String>>()` became
`Vec[String].from_iter(...)`, and in the glue `&String` became `ref
String` and `Solution::` became `Solution.`. That left one error with no
machine-applicable fix: "Kāra has no macros; `format!(...)` is Rust
syntax: write an f-string", on `format!("{:b}",
s.parse::<i32>().unwrap())`. `karac fix` rewrites `format!("{:b}", x)`
and `format!("{:b}", i64.parse(s).unwrap())` to f-strings, and the
turbofish `s.parse::<i64>()` outside a macro to `i64.parse(s)`, but with
the turbofish inside the macro's arguments it applies neither; this is
held as a finding. The advice was applied by hand,
`f"{s.parse::<i32>().unwrap():b}"`, and a second run made 5 more fixes,
among them these: `struct Solution {}` was added, that turbofish became
`i32.parse(s)`, the `'-'` pattern became `"-"`, and the glue's
`date.clone()` became `date`. A third run found nothing left.
