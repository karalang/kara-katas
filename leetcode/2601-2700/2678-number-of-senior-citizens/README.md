# 2678. Number of Senior Citizens

You are given a 0-indexed array of strings `details`. Each element is
information about one passenger, compressed into a string of length 15:
the first ten characters are the passenger's phone number, the next
character is their gender, the following two characters are their age,
and the last two characters are their seat. Return the number of
passengers who are strictly more than 60 years old.

```
details = ["7868190130M7522","5303914400F9211","9273338290F4010"]  ->  2
details = ["1313579440F2036","2921522980M5644"]                    ->  0
```

**Constraints:** `1 <= details.length <= 100`; `details[i].length ==
15`; `details[i]` consists of digits from 0 to 9, and
`details[i][10]` is `M`, `F` or `O`; the phone numbers and seats
are distinct.

## Approaches

| file | mechanism |
|---|---|
| `seniors.kara` ★ | the age is the two digits at places 11 and 12 of each record, read from its bytes, and the records with an age over 60 are counted. O(n) |
| `seniors_parse.kara` | the age cut out of each record as the text `d[11..13]` and parsed with `i64.parse`, and the records over 60 counted. O(n) |
| `seniors_naive.kara` | every age over 60, from 61 to 99, written out as its two digits, and each record compared with every one of them; a record that matches one is counted. O(40 n) |
| `seniors_rec.kara` | recursion: the count over the records from i on is 1 for record i when its age is over 60, plus the count over the records after it. Depth: n |
| `seniors_iter.kara` | iterators: each record `map`ped to its age, the two digits read with `chars().skip(11).take(2)` and `fold`ed into a number, then `filter`ed to those over 60 and `count`ed |
| `seniors_solution.kara` | LeetCode's Rust template: `Vec<String>` in, `i32` out, the age cut out as `d[11..13]` and parsed with `parse::<i32>().unwrap()`, and the records over 60 counted with `filter` and `count() as i32`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's two examples and three more
(an age of 60 exactly, the oldest and youngest ages, and the ages on
either side of 60), then 2000 random flights of 1 to 100 passengers,
half of the ages from 0 to 99 and half from 55 to 65, as a total of the
answers and a checksum. `seniors.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against the age read as
`int(d[11:13])`, on 5000 random lists of 1 to 20 records, and the two
agreed on all of them.

## Check and fix

The harness was first written with `let gender = ["M", "F",
"O"][next_random(mut seed) % 3];`. `check` refuses it
(E_INDEX_MOVE_NON_COPY: the element is a `String`, which an index cannot
move out of) and `karac fix` appends `.clone()`. The ★ arm wrote both
digits `as i64`, and `fix` takes the second cast away (lossless_cast:
a `u8` widens to the `i64` the sum already is); it took the `as i64`
off the iter arm's `to_digit(10).unwrap()` the same way. `check`
flagged none of the other three Kāra arms.

The template wrote `Vec<String>`, `parse::<i32>()`, `struct Solution;`
and an adapter with a `Solution::` call and `as i64`. `check` reports
4 errors and `karac fix` carries the arm in one call, reporting 7 edits.
The turbofish becomes `i32.parse(d[11..13])`, as Kāra names the type to
parse to before the call; the generic brackets, the struct and the `::`
path take Kāra's spelling, and the adapter's `as i64` goes, as the
`i32` result widens. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the record's characters collected, the age the number the
12th and 13th of them are as digits, and the passengers strictly over 60
counted. It checks 400 random flights of 1 to 12 passengers, half of the
ages from 0 to 99 and half from 55 to 65, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the records in reverse order: the same answer |
| P3 | every phone number and seat written backwards and every gender changed: the same answer |
| P4 | the records listed twice: the answer doubled |
| P5 | a passenger of 60 and one of 61 added: the answer plus one |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 flights, total 1129: checksum 929295300,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
ages counted in Python. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the age read one place early | P1 372, P5 400, P6 372 |
| M3 | ★: the digits read the other way round | P1 315, P5 400, P6 315 |
| M6 | ★: the seat read as the age | P1 298, P3 236, P5 400, P6 298 |
| M7 | parse: the age cut one place late | P1 316, P3 23, P5 400, P6 316 |
| M8 | parse: 61 taken as not over 60 | P1 103, P5 400, P6 103 |
| M9 | parse: only the tens digit parsed | P1 368, P5 400, P6 368 |
| M12 | naive: 99 never written out | P1 14, P6 14 |
| M13 | naive: 60 written out too | P1 108, P5 400, P6 108 |
| M15 | naive: either digit enough to match | P1 400, P5 400, P6 400 |
| M17 | rec: the last passenger never looked at | P1 172, P2 188, P4 172, P5 228, P6 172 |
| M19 | rec: the passengers not over 60 counted | P1 336, P6 336 |
| M21 | rec: only the even places counted | P1 269, P2 140, P4 141, P5 197, P6 269 |
| M23 | iter: three digits read | P1 369, P3 2, P5 400, P6 369 |
| M24 | iter: under 60 kept | P1 335, P5 400, P6 335 |
| M26 | iter: 90 and over dropped | P1 111, P6 111 |
| M29 | solution: one too many | P1 400, P4 400, P6 400 |
| M31 | solution: only the tens digit over 6 | P1 332, P5 400, P6 332 |

P1 and P6 kill all seventeen, P5 thirteen, P3 and P4 three each, and P2
two. P5's two added passengers sit on either side of the line and carry
seats of their own, so an edit that reads the wrong places or draws the
line at the wrong age fails it on every flight; reordering the records
or disguising the other fields catches only an edit that looks at the
order or at those fields.

All thirty-one edits in the table's run were killed, and none crashed or
failed differently under the two backends. Fourteen are not kept.
Twelve fail with the same counts as another edit, because the same slip
fails alike in every arm: 60 taken as over 60 (M1, M28, as M13); the
ones digit ignored, or only the tens digit read (M4, as M31); the count
held at 1, and at most one senior (M5, M18); every senior counted twice,
or the tens digit read as the ones too (M10, M14, as M9); the last
passenger never looked at (M11, as M17); the first passenger never
looked at (M20, M30); the age read one place late (M22, as M7); and the
seat read as the age (M27, as M6). The other two, the naive arm's tens
digit enough to match (M16) and the iter arm's digits both taken as tens
(M25), fail in ways of their own but were left over once their arm had
its share.

## Verification

Every arm prints the same output as `seniors.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.33 to 1.04 s under every lane (compile included where there is one),
except the naive and iter arms under `karac __mir-run`, 2.8 and 2.6 s;
the differential takes 0.54 to 1.32 s.

## Benchmarks

The bench builds 200000 records with ages from 0 to 99 once from its own
generator, then makes 200 passes, each giving 1000 records the generator
picks a new age and counting the seniors, and folds every count plus the
pass into the checksum. It uses the ★ arm's read of the two age bytes in
all five languages, each record a string of its own. Every
implementation prints `200 passes over 200000 records: checksum
282704816`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
