# 1957. Delete Characters to Make Fancy String

A fancy string is a string where no three consecutive characters are
equal. Given a string `s`, delete the minimum possible number of
characters from `s` to make it fancy. Return the final string after the
deletion. It can be shown that the answer will always be unique.

```
s = "leeetcode"  ->  "leetcode"
s = "aaabaaaa"   ->  "aabaa"
s = "aab"        ->  "aab"
```

**Constraints:** `1 <= s.length <= 10^5`; `s` consists only of lowercase
English letters.

The arms are `fn make_fancy_string(s: String) -> String`.

## Approaches

| file | mechanism |
|---|---|
| `make_fancy_string.kara` ★ | the length of the run each character ends kept as it is read, and the character written only while that run is at most 2. O(n) |
| `make_fancy_string_bytes.kara` | the bytes kept in a `Vec[u8]`, each compared with the two kept before it, and read back with `String.from_utf8`. O(n) |
| `make_fancy_string_runs.kara` | the string cut into runs of one character over a `Vec[char]`, each run written at most twice. O(n) |
| `make_fancy_string_filter.kara` | the characters filtered by position over the original string, one dropped when the two before it there are the same as it, as then it is the third or later of its run; `collect` gathers the rest into the `String`. O(n) |
| `make_fancy_string_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `Vec<char>` of kept characters, each compared with the last two, collected at the end), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`leetcode
aabaa aab`); six edges, one letter, two the same, three the same, a run
of ten, two letters that alternate, and a run at each end (`z zz zz qq
abababab aaxyzz`); the constraints' most, 10^5 of one letter, the
alphabet in runs of 1 to 5, and random letters in long runs, each
answer's length and the three folded to one number (`the most: 2 60001
42114, checksum 592174055`); and 3000 random cases of 1 to 20 letters
from the first 1 to 3 (`3000 random cases: 19522 deleted, checksum
1289316`). `make_fancy_string.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, the fewest deletions found by
trying every set of positions, agrees with it on all 9840 strings of 1
to 8 letters from `abc` and on 200 random strings of 9 to 12 letters
from `ab`, and finds one answer on each. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four Kāra arms check clean as first written; the
harness took one machine fix, an `as i64` on a byte that widens itself
dropped (W0310). The Rust solution takes 7 fixes by `karac fix`'s count,
and its diff is: `struct Solution {}` added; `Vec<char>` to `Vec[char]`
and `Vec::new()` to `Vec.new()`; each `&&` to `and`; and in the adapter,
`Solution::` to `Solution.`. Its `res.into_iter().collect()` into the
`String` stands as written. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every set of positions kept tried, and the fancy strings left
by the fewest deletions gathered in a `Set[String]`. It runs 2000 random
cases of 1 to 9 letters from the first 1 to 3, drawn as the harness's
random ones are. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally, whose fewest deletions leave one string |
| P2 | the answer is fancy, and what is left of `s` after deletions |
| P3 | a fancy string is left as it is |
| P4 | the string reversed leaves the answer reversed |
| P5 | the letters renamed, `a` to `z` and `b` to `y` and on, leave the answer renamed |
| P6 | the ★ arm's answer |

As first written, check refused its renaming's `c as u8` on a `char`,
which cannot narrow to a byte directly, and `karac fix` makes it `c as
u32 as u8`, 1 fix. All 60,000 checks pass on every arm: `2000 cases:
checksum 262413559, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a run's second character dropped | P1 1758, P6 7032 |
| M2 | ★: each new run counted from 0, so it keeps three | P1 1474, P2 1474, P6 5896 |
| M3 | bytes: a byte dropped when only the one kept before it is the same | P1 539, P4 609, P6 539 |
| M4 | bytes: a byte dropped when either of the two kept before it is the same | P1 560, P4 639, P6 560 |
| M5 | runs: each run written at most three times | P1 1474, P2 1474, P6 1474 |
| M6 | runs: a run cut after three, its rest taken as a new run | P1 1136, P2 1136, P3 1136, P6 1136 |
| M7 | filter: the first three characters always kept | P1 1208, P2 1208, P4 485, P6 1208 |
| M8 | filter: a character dropped when either of the two before it is the same | P1 560, P3 129, P4 621, P6 560 |
| M9 | solution: a character dropped when only the one kept before it is the same | P1 539, P4 609, P6 539 |
| M10 | solution: the first three characters always kept | P1 1208, P2 1208, P4 485, P6 1208 |

## Benchmarks

The bench draws ten strings of 10^5 letters once, five of all 26 letters
in runs of 1 to 6 and five of two letters at random, and makes 1000
calls of the ★ arm, each on the string the checksum so far picks, its
answer folded by its length and its middle letter. Each language builds
its answer the way its strings grow: Kāra and Rust push to a `String`, C
writes a `malloc`'d buffer, Go a `strings.Builder`, Python a list it
joins. Every implementation prints `1000 calls: checksum 18443452`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.64 s against Rust's 0.45 s (0.60 s with overflow checks
on), C's 0.35 s and Go's 1.4 s; Python takes 7.2 s.
