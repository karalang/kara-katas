# 1904. The Number of Full Rounds You Have Played

You are participating in an online chess tournament. There is a chess
round that starts every 15 minutes. The first round of the day starts at
`00:00`, and after every 15 minutes, a new round starts.

For example, the second round starts at `00:15`, the fourth round starts
at `00:45`, and the seventh round starts at `01:30`.

You are given two strings `loginTime` and `logoutTime` where `loginTime`
is the time you will login to the game, and `logoutTime` is the time you
will logout from the game. If `logoutTime` is earlier than `loginTime`,
this means you have played from `loginTime` to midnight and from
midnight to `logoutTime`.

Return the number of full chess rounds you have played in the
tournament.

Note: All the given times follow the 24-hour clock. That means the first
round of the day starts at `00:00` and the last round of the day starts
at `23:45`.

```
loginTime = "09:31", logoutTime = "10:14"   ->  1
loginTime = "21:30", logoutTime = "03:00"   ->  22
```

**Constraints:** `loginTime` and `logoutTime` are in the format `hh:mm`,
`00 <= hh <= 23`, `00 <= mm <= 59`, `loginTime` and `logoutTime` are not
equal.

The arms are `fn number_of_rounds(login_time: String, logout_time:
String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `number_of_rounds.kara` ★ | each time split at its `:` and parsed; the logout moved a day on when it comes first, and the quarters between the login rounded up and the logout rounded down. O(1) |
| `number_of_rounds_walk.kara` | each time read from its four digit bytes; each round's start walked in steps of 15 and counted when the round lies wholly between the login and the logout. O(rounds in two days) |
| `number_of_rounds_midnight.kara` | each time split into its pieces and parsed; a play past midnight split there into two plays of one day, each stepping its login up to a quarter and counting the whole quarters after it. O(1) |
| `number_of_rounds_minutes.kara` | each time's digits folded into one number `hhmm`; every minute of the play walked, each quarter reached after the first counted as a round finished. O(minutes played) |
| `number_of_rounds_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arithmetic, each time parsed from its two slices), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`1 22`);
eight edges, one round exactly, a minute late for it, the whole day but
its last minute, the last minute to midnight, midnight's first round to
midnight, noon to a minute before it, a minute short of a round either
side, and a quarter before midnight to a quarter after (`1 0 95 0 95 95
0 2`); the constraints' most, every login with the logout a minute
before it, the longest play, and a minute after it, the shortest, each
summed (`the most: 136800 0`); and 3000 random cases of two different
times, every third within an hour of the first (`3000 random cases: 401
with no full round, checksum 682696093`). `number_of_rounds.py` mirrors
the ★ arm, and its output is byte-identical; Python's walk over every
round of two days agrees with the mirror for every login against every
seventh minute of the day as the logout. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 10 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; the closure `|s: &str| -> i32` to `|s:
Str|`, as a view of text is a `Str` and a closure's return type is
inferred; `s[0..2].parse().unwrap()` to `i32.parse(s[0..2]).unwrap()`,
and the same for the minutes; `to_min(&login_time)` to
`to_min(login_time)` twice, as an argument borrows with no sigil;
`std::cmp::max` to `max`; and in the harness,
`Solution::number_of_rounds(..) as i64` to
`Solution.number_of_rounds(..)`, the cast dropped as an `i32` widens to
`i64` on its own. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the 96 rounds of the day by their clock text, `00:00` to
`00:15` through `23:45` to `24:00`, each played when the login comes no
later than its start and the logout no earlier than its end, compared as
text; past midnight, a round is played when it lies in the login to
`24:00` or in `00:00` to the logout. It runs 2000 random cases of two
different times, every third within an hour of the first and every
fourth with both on a quarter. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | both times a quarter later, past midnight if need be, play the same rounds |
| P3 | this play and the rest of the day, the logout to the login, hold every round of the day but the ones the two times cut, one when both cut the same round |
| P4 | a logout a minute later, short of the login, finishes no fewer rounds and at most one more |
| P5 | the rounds fit in the minutes played, with less than two rounds' worth left over |
| P6 | the ★ arm's answer |

P4 is skipped when the logout is the minute before the login. The first
P3 subtracted a round for each time not on a quarter, so it took off the
same round twice when both times fall inside it, and failed on every arm
alike, 315 checks, with P1 clean: the property was wrong, not the arms,
and it counts that round once now. All 59,995 checks pass on every arm:
`2000 cases: checksum 732582903, 59995 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum,
and its own reading of the statement as text agrees on every case.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the login rounded down to its quarter, not up | P1 1340, P3 1507, P5 656, P6 5360 |
| M2 | ★: a play inside one round left at minus one round | P1 58, P3 63, P5 58, P6 232 |
| M3 | walk: a round ending at the logout not counted | P1 556, P3 664, P6 556 |
| M4 | walk: the walk starting at the day's second round | P1 4, P2 8, P3 7, P6 4 |
| M5 | midnight: the play after midnight starting a minute in | P1 668, P2 23, P3 1964, P5 226, P6 668 |
| M6 | midnight: a login a minute past a quarter counted from that quarter | P1 60, P2 1, P3 88, P6 60 |
| M7 | minutes: the logout's own minute not walked | P1 556, P3 664, P6 556 |
| M8 | minutes: a login on a quarter counted as a round finished | P1 602, P3 675, P5 602, P6 602 |
| M9 | solution: a login on a quarter rounded to the next one | P1 597, P3 670, P6 597 |
| M10 | solution: the minutes read from their last digit alone | P1 1466, P2 1289, P3 776, P4 77, P5 1087, P6 1466 |

## Benchmarks

The bench builds the 1440 times of a day as `hh:mm` once, and makes
20000000 calls of the ★ arm, each call's login and logout drawn from the
checksum so far. Each call is handed the times themselves, not copies,
and splits and parses them with each language's own: Kāra's `split_once`
and `i64.parse`, Rust's `split_once` and `parse`, Go's `strings.Cut` and
`strconv.ParseInt`, and C's `strchr` and `strtol`. It checks clean as
first written. Every implementation prints `20000000 calls: checksum
702637397`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.92 s against Rust's 0.66 s (0.83 s with overflow checks
on), C's 1.7 s and Go's 1.3 s; Python takes 22.0 s.
