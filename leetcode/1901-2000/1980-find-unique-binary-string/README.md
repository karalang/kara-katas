# 1980. Find Unique Binary String

Given an array of strings `nums` containing `n` unique binary strings
each of length `n`, return a binary string of length `n` that does not
appear in `nums`. If there are multiple answers, you may return any of
them.

```
nums = ["01","10"]          ->  "11"
nums = ["00","01"]          ->  "11"
nums = ["111","011","001"]  ->  "101"
```

**Constraints:** `n == nums.length`; `1 <= n <= 16`; `nums[i].length ==
n`; `nums[i]` is either `'0'` or `'1'`; all the strings of `nums` are
unique.

The arms are `fn find_different_binary_string(nums: Vec[String]) ->
String`. Any string the list leaves out is an answer, and the arms are
written two ways: the ★ arm and the solution take Cantor's diagonal, and
the other three the smallest number left out. So the harness prints
whether each answer is allowed, not the answer, and the differential
checks each arm against its own way.

## Approaches

| file | mechanism |
|---|---|
| `find_different_binary_string.kara` ★ | Cantor's diagonal: the answer's `i`-th bit is the opposite of the `i`-th string's `i`-th bit, so it differs from every string in one place at least. O(n) |
| `find_different_binary_string_set.kara` | the strings read as numbers into a `Set`, and the smallest number not in it, which is at most `n`, written back out in `n` bits. O(n^2) |
| `find_different_binary_string_sort.kara` | the strings sorted, which for one length is their order as numbers, and the first place `i` whose string is not `i` in binary, built by a closure. O(n^2 log n) |
| `find_different_binary_string_flags.kara` | a list of `n + 1` flags set from the strings parsed by `i64.from_str_radix`, the first flag left clear found by `position`, and written in binary and padded with zeros by hand. O(n^2) |
| `find_different_binary_string_solution.kara` | a Rust solution as LeetCode's Rust users write it (Cantor's diagonal as one chain, `enumerate`, `s.as_bytes()[i]` and `collect` into a `String`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples, each
answer allowed (`examples: ok ok ok`); six edges, one string of each
bit, a pair of complements, the three smallest numbers, the three
largest, and the four strings of one set bit (`edges: ok ok ok ok ok
ok`); the constraints' most, 16 strings of 16 bits, 0 to 15, 1 to 16,
and random strings (`the most: 3 of 3 valid`); and 3000 random cases of
1 to 12 strings, half of them crowding the smallest numbers (`3000
random cases: 3000 valid`). `find_different_binary_string.py` mirrors
the ★ arm, and its output is byte-identical; Python's literal reading,
every string of `n` bits listed and the given ones taken out, holds the
★ arm's answer on 3000 random cases of up to 10 strings. Every arm gives
the same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the ★ and set arms check clean as first written. The
harness's first version wrote Rust's `format!("{:016b}", v)` twice, and
`karac fix` made each `f"{v:016b}"`, 2 fixes; the sort arm's closure
declared its return type, `|v: i64| -> String`, and `karac fix` dropped
it, 1 fix more. The flags arm's first version wrote the missing number
back as Rust authors do, `format!("{:0width$b}", missing, width = n)`.
Check refused it, as Kāra has no macros, but `karac fix`, which rewrote
every other `format!` in the file, left this one with no word on why: an
f-string's width is a literal number in v1, so no f-string can hold `n`,
and the message's advice to write one cannot be followed. That is
B-2026-12-02-230, filed; the arm pads by hand,
`"0".repeat(n - bits.len())`. The Rust solution takes 5 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added; `Vec<String>`
to `Vec[String]`; `s.as_bytes()[i]` to `s.bytes()[i]`; and in the
adapter, `Solution::` to `Solution.`. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every number from 0 to `2^n - 1` written out in `n` bits, the
given strings taken out, and the answer one of those left. It runs 2000
random cases of 1 to 10 strings, half of them crowding the smallest
numbers. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally: the answer is one of the strings allowed |
| P2 | the strings in another order still give an allowed answer |
| P3 | every bit flipped still gives an allowed answer |
| P4 | a second call gives the same answer |
| P5 | the answer is the arm's own way's: the diagonal's opposite for the ★ arm and the solution, the smallest number left out for the others |
| P6 | a 1 put before every string and a string of zeros added gives an allowed answer for that longer list |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 872107213,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. The checksum folds the ★
arm's answers read as numbers. Python, over the same cases, gives the
same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried. One edit that would have survived was set aside before
running: the flags arm's flag for `n` itself never set, since with `n`
strings the number `n` is the answer only when 0 to `n - 1` are all
given, and then it is never one of them.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the diagonal copied, not flipped | P1 956, P2 969, P3 956, P5 2000, P6 816 |
| M2 | ★: each string's first bit read in place of its `i`-th | P1 182, P2 176, P3 182, P5 1570 |
| M3 | set: the search stopping where the next number is missing | P1 1081, P2 1081, P3 649, P5 1081, P6 2000 |
| M4 | set: the answer's bits written in reverse order | P1 107, P2 107, P3 103, P5 525, P6 637 |
| M5 | sort: the strings left unsorted | P1 441, P2 431, P3 190, P5 441, P6 2000 |
| M6 | sort: `n - 1` answered when every place matches | P1 125, P2 125, P3 154, P5 125 |
| M7 | flags: the flag for 0 never set | P1 637, P2 637, P3 389, P5 637, P6 2000 |
| M8 | flags: one zero too few in the padding | P1 1768, P2 1768, P3 1759, P5 1768, P6 2000 |
| M9 | solution: the other diagonal read | P1 255, P2 248, P3 255, P5 1693, P6 55 |
| M10 | solution: the first string skipped | P1 2000, P2 2000, P3 2000, P5 2000, P6 2000 |

## Benchmarks

The bench draws ten lists of 16 different strings of 16 random bits
once, and makes `5 * 10^6` calls of the ★ arm, each on the list the
checksum so far picks, the answer read back as a number into the
checksum. Each call builds a new string: a Kāra `String`, a Rust
`String`, a C buffer `malloc`'d and freed, a Go `strings.Builder` and a
Python `join`. Every implementation prints `5000000 calls: checksum
631227420`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.36 s against Rust's 0.29 s (0.28 s with overflow checks
on), C's 0.20 s and Go's 0.76 s; Python takes 19.9 s.
