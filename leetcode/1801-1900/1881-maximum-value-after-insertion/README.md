# 1881. Maximum Value after Insertion

You are given a very large integer `n`, represented as a string, and an
integer digit `x`. The digits in `n` and the digit `x` are in the
inclusive range `[1, 9]`, and `n` may represent a negative number. You
want to maximize `n`'s numerical value by inserting `x` anywhere in the
decimal representation of `n`. You cannot insert `x` to the left of the
negative sign. For example, if `n = 73` and `x = 6`, it would be best to
insert it between `7` and `3`, making `n = 763`. If `n = -55` and `x =
2`, it would be best to insert it before the first `5`, making `n =
-255`. Return a string representing the maximum value of `n` after the
insertion.

```
n = "99",  x = 9    ->  "999"
n = "-13", x = 2    ->  "-123"
```

**Constraints:** `1 <= n.length <= 10^5`, `1 <= x <= 9`, the digits in
`n` are in the range `[1, 9]`, `n` is a valid representation of an
integer, and in the case of a negative `n`, it begins with `'-'`.

The arms are `fn max_value(n: String, x: i64) -> String`.

## Approaches

| file | mechanism |
|---|---|
| `max_value.kara` ★ | a walk over the bytes to the first digit `x` beats, a smaller one for a positive number and a larger one for a negative one, then `x` put there in the characters collected into a `Vec[char]`, and the characters collected back. O(n) |
| `max_value_position.kara` | the digits after any sign collected, the place found by `position`, and the number pushed together around `x`, its digit made by `char.try_from`. O(n) |
| `max_value_one_pass.kara` | the characters copied over one at a time, `x` dropped in the first time it beats the next digit. O(n) |
| `max_value_take_while.kara` | how many digits keep their place ahead of `x`, counted by `take_while` over the bytes, and the number cut there and joined around it by a format string. O(n) |
| `max_value_solution.kara` | a Rust solution as LeetCode's Rust users write it (the walk over `as_bytes()`, the answer built with `String::with_capacity` and `push_str`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`999 -123`);
eight edges, one digit with a larger and a smaller `x`, the same for a
negative digit, `x` equal to every digit, positive and negative, and `x`
going before every digit (`75 53 -57 -35 44444 -44444 91111 -19999`);
the constraints' most, 10^5 nines with 9 and with 1, and 10^5 random
digits with 5, positive and negative, each answer printed as its length
and a checksum of its bytes (`the most: 100001:209001393
100001:209001385 100001:246354544 100002:875849711`); and 3000 random
cases of 1 to 12 digits, a sign half of the time, and `x` from 1 to 9
(`3000 random cases: checksum 273005118`). The statement's digits run
from 1 to 9; the random digits after the first run from 0 to 9, which
changes nothing in the rule. `max_value.py` mirrors the ★ arm, and its
output is byte-identical; a Python search that puts `x` at every place
after the sign and keeps the largest number agrees with it on 3000 more
random cases. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the position, one-pass and take-while arms check clean as
first written. The ★ arm was first written putting `x` into a copy of
the string, `out.insert(at, digit as char)`, and check refused it
(`E0236`): a `String` is not edited by position, and the message names
the remedy, the characters collected into a `Vec[char]`, whose `insert`
does, and collected back. The ★ arm takes that remedy. The harness was
first written handing the same string of nines to two cases in one
array, `[(nines, 9), (nines, 1), ..]`, a second move of it, and `karac
fix` wrote `nines.clone()` in the first. The Rust solution takes 8 fixes
by `karac fix`'s count, and its diff is: `struct Solution {}` added;
`n.as_bytes()` to `n.bytes()`; `&&` to `and` twice;
`String::with_capacity` to `String.with_capacity`; `push_str(&n[..i])`
to `push_str(n[..i])` and the same for `&n[i..]`; and in the harness,
`Solution::` to `Solution.`. The solution takes `x` as an `i32`, so its
harness narrows it. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: `x` put at every place after the sign in turn, each result
read as a number, and the largest kept. It runs 2000 random cases drawn
as the harness draws them, of 1 to 12 digits so that every number read
stays within an `i64`. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | one character longer, and a copy of `x` taken out somewhere after the sign gives the number back |
| P3 | no smaller than `x` put first or put last |
| P4 | a larger `x` does no worse for a positive number, and no better for a negative one |
| P5 | a 9 at the front of a positive number, or a 1 at the front of a negative one's digits, is never passed by `x`, so the answer gains just that digit |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 272202574, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed
and fails the same way under both backends. Each was the first edit
tried but one: the first edit tried for M5, `x` dropped in before every
digit it beats, not only the first, was killed too, but by a crash, as
the number then outgrows an `i64` when read, so M5 is a second edit.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a negative number's `x` put before a digit equal to it, not only a larger one | P1 119, P3 119, P4 83, P6 476 |
| M2 | ★: the walk stopped one digit short, so `x` never goes last | P1 345, P3 345, P6 1380 |
| M3 | position: a negative number's `x` put before a digit equal to it | P1 119, P3 119, P4 83, P6 119 |
| M4 | position: `x` put first, not last, when no digit gives way to it | P1 389, P3 389, P5 405, P6 389 |
| M5 | one pass: `x` left off when no digit gives way to it | P1 406, P2 406, P3 187, P4 96, P6 406 |
| M6 | one pass: a negative number walked as a positive one | P1 985, P3 985, P5 870, P6 985 |
| M7 | take while: a negative number's digits equal to `x` not kept ahead of it | P1 119, P3 119, P4 83, P6 119 |
| M8 | take while: each digit read one higher | P1 375, P3 235, P4 83, P6 375 |
| M9 | solution: a positive number's digits equal to `x` not kept ahead of it | P1 109, P3 109, P4 74, P6 109 |
| M10 | solution: the digit one below `x` put in | P1 2000, P2 2000, P3 806, P4 109, P6 2000 |

## Benchmarks

The bench builds 200 numbers of 10^4 digits once, a sign on half of
them, and makes 10^4 calls of the ★ arm, each call's number and `x`
drawn from the checksum so far, and each answer folded in by its length
and one of its bytes. Each call is handed the number itself, not a copy.
Rust and Go collect the characters into a vector and insert `x` as Kāra
does; C copies the bytes around `x` into a new buffer, so it does far
less work. It checks clean as first written. Every implementation prints
`10000 calls: checksum 194234957`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.17 s against Rust's 0.21 s (0.24 s with
overflow checks on), C's 0.02 s and Go's 1.3 s; Python takes 2.8 s.
