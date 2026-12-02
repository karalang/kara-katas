# 1987. Number of Unique Good Subsequences

You are given a binary string `binary`. A subsequence of `binary` is
considered good if it is not empty and has no leading zeros (with the
exception of `"0"`). Find the number of unique good subsequences of
`binary`. For example, if `binary = "001"`, then all the good
subsequences are `["0", "0", "1"]`, so the unique good subsequences are
`"0"` and `"1"`. Note that subsequences `"00"`, `"01"`, and `"001"` are
not good because they have leading zeros. Return the number of unique
good subsequences of `binary`. Since the answer may be very large,
return it modulo `10^9 + 7`. A subsequence is a sequence that can be
derived from another sequence by deleting some or no elements without
changing the order of the remaining elements.

```
binary = "001"  ->  2
binary = "11"   ->  2
binary = "101"  ->  5
```

**Constraints:** `1 <= binary.length <= 10^5`; `binary` consists of only
`'0'`s and `'1'`s.

The arms are `fn number_of_unique_good_subsequences(binary: String) ->
i64`.

## Approaches

| file | mechanism |
|---|---|
| `number_of_unique_good_subsequences.kara` ★ | the distinct good subsequences, those that start with a 1, counted by their last digit: a 1 extends every one of them and starts the lone `"1"`, which makes all that end in 1 now, as each that ended in 1 before is one of those extended; a 0 does the same for those that end in 0, and starts nothing; `"0"` counted apart, once if any 0 is in the string. O(n) |
| `number_of_unique_good_subsequences_fold.kara` | the ★ arm's counts as a `fold` over the bytes, the state a tuple of those ending in 0, those ending in 1, and whether a 0 was seen, destructured in the closure's parameter. O(n) |
| `number_of_unique_good_subsequences_last.kara` | a good subsequence other than `"0"` starts with a 1 and can be matched with that 1 at the string's first 1; so they are that 1 alone and that 1 before each distinct nonempty subsequence of what follows it, those counted by the classic recurrence, each digit doubling the count less the count before that digit's last time. O(n) |
| `number_of_unique_good_subsequences_next.kara` | from the right, the distinct subsequences whose first digit is matched at each place, matched as early as can be: that digit alone, and that digit before one starting at the next 0 or the next 1; the good ones other than `"0"` those starting at the first 1. O(n) |
| `number_of_unique_good_subsequences_solution.kara` | a Rust solution as LeetCode's Rust users write it (`let (mut end0, mut end1) = (0i64, 0i64)`, a `const MOD` of `1_000_000_007` inside the function, and `binary.chars()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 2 5`);
six edges, a lone 0 and a lone 1, all 0s, all 1s, a 1 then a 0, and a 0
then a 1 (`1 1 1 3 3 2`); the constraints' most, 10^5 digits, all 1s,
all 0s, `10` repeated, whose answers are every other Fibonacci number,
and random digits (`the most: 100000 1 879053727 970642147`); and 3000
random cases of 1 to 12 digits, a 1 with chance 1 to 7 in 8 (`3000
random cases: 612 answering 1, checksum 785319632`).
`number_of_unique_good_subsequences.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every subsequence
gathered in a set and the good ones counted, agrees with it on 3000
random cases. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 9 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added; `let (mut end0, mut end1) = (0i64,
0i64)` to `let mut (end0, end1) = (0, 0)`, the suffixes dropped as the
types are inferred; and in the adapter, `Solution::` to `Solution.`, a
`.clone()` handed to a borrowing parameter dropped, and an `as i64` on
the `i32` answer, which widens itself, dropped. `1_000_000_007`,
`binary.chars()` and `'1'` stay as written. Every arm's output matches
on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every subsequence of the string, each nonempty bit mask of
its digits in turn, gathered in a `Set[String]`, and those that are
`"0"` or start with a 1 counted. It runs 2000 random cases of 1 to 10
digits, a 1 with chance 1 to 7 in 8. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | a 0 put in front adds only `"0"`, and only if no 0 was there |
| P3 | a digit more at the end never makes fewer |
| P4 | with a 1 put in front, the good subsequences are that 1 alone, that 1 before each distinct subsequence of the string, and `"0"`; and the distinct subsequences are those that start with a 1 and those that start with a 0, which are the flipped string's that start with a 1; so `f("1" + s) = 1 + f(s) + f(flip(s)) - [s has a 1]` |
| P5 | and so `f("1" + s) - f("1" + flip(s))` is whether `s` has a 0 less whether it has a 1 |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 805157547,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. The next
arm's edits were chosen so that no index runs off the list: adding the
next 1's count under the test for the next 0 reads `starts[-1]` when no
1 follows.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a 1 that no longer starts the lone "1" | P1 1669, P4 2000, P6 6676 |
| M2 | ★: "0" never counted | P1 1659, P2 341, P4 1669, P5 672, P6 6636 |
| M3 | fold: "0" counted after a 1 as well as a 0 | P1 341, P2 341, P4 331, P5 672, P6 341 |
| M4 | fold: a 0 taken to start a subsequence of its own | P1 1659, P2 2000, P4 1669, P5 2000, P6 1659 |
| M5 | last: each digit doubling the count with nothing taken off for repeats | P1 1217, P4 1743, P6 1217 |
| M6 | last: the count before a digit's last time taken after it | P1 1217, P4 1743, P6 1217 |
| M7 | next: each start's count begun at 2 in place of 1 | P1 1669, P4 2000, P6 1669 |
| M8 | next: the good subsequences taken from the first digit, whatever it is | P1 669, P2 1669, P4 1328, P6 669 |
| M9 | solution: a 0 taken to start a subsequence of its own | P1 1659, P2 2000, P4 1669, P5 2000, P6 1659 |
| M10 | solution: "0" never counted | P1 1659, P2 341, P4 1669, P5 672, P6 1659 |

## Benchmarks

The bench draws ten strings of 10^5 binary digits once, a 1 with chance
1 to 7 in 8, and makes 500 calls of the ★ arm, each on the string the
checksum so far picks. Every language walks the string's bytes, Python
its characters. Every implementation prints `500 calls: checksum
697470373`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.28 s against Rust's 0.26 s (0.26 s with overflow checks
on), C's 0.26 s and Go's 0.27 s; Python takes 5.6 s.
