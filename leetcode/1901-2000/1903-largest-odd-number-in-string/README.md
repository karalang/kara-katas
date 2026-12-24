# 1903. Largest Odd Number in String

Given a string `num` representing a large integer, return the
largest-valued odd integer that is a non-empty substring of `num`,
or `""` if there is none. A substring ending further right can be
extended left to the start of `num` for a larger value, and a
longer prefix beats a shorter one, so the answer is the prefix of
`num` through its rightmost odd digit.

```
num = "52"    ->  "5"
num = "4206"  ->  ""
num = "35427" ->  "35427"
```

**Constraints:** `1 <= num.length <= 10^5`, `num` consists of
digits and has no leading zeros (so `"0"` itself is allowed, and
answers `""`).

Each arm is `fn largest_odd(num: String) -> String` (the solution
arm as `Solution.largest_odd`, taking `own String`; the brute arm
as `largest_odd_brute`).

## Approaches

| file | mechanism |
|---|---|
| `largest_odd.kara` ★ | `rfind` each odd digit, take the rightmost hit, slice the prefix through it. O(n) |
| `largest_odd_solution.kara` | the Solution template's arm: `chars().rev().position` finds the first odd digit from the right, then slice. O(n) |
| `largest_odd_brute.kara` | try every prefix, longest first, return the first ending in an odd digit. O(n) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

One predicate `rfind` would be the idiomatic star, but it is not
available: a char predicate as a string pattern is deferred, so
the ★ arm probes the five odd digit strings instead. Repro:

```kara
fn main() {
    let s = "35427";
    println(f"{s.rfind(|c| c == '7')}");
}
```

`karac check` reports `error[E0200]: expected 'Str', found
'Fn(char) -> bool': a char predicate as a string pattern is
deferred (deferred.md § String Patterns)`. `s.rfind('7')` is
likewise rejected (`expected 'Str', found 'char'`); `s.rfind("7")`
works and returns an `Option[i64]` byte index, which the slice
`num[0..i + 1]` accepts.

All three arms print the same 3 lines: LeetCode's three examples,
`"0"`, `"1"`, trailing even digits after an odd digit, a lone
leading odd digit, and all even digits (`[5] [] [35427] [] [1]
[24681] [1] []`, brackets so the empty answers show); 100000
random digits, whose last digit is odd, so the whole string comes
back (`100000 digits: length 100000, digit sum 448679`); and 2000
random cases of 1 to 12 digits, the first non-zero unless the
case is a single digit (`2000 random cases: 11240 digits in all,
checksum 259411554`). The checksum folds each answer's length and
digit sum in as `check = (check * 131 + len * 1000 + digit_sum) %
1000000007`. `largest_odd.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
statement read literally: every non-empty substring ending in an
odd digit is a candidate, compared as a number (leading zeros do
not count toward its length), and the largest-valued one wins.
1500 random cases of 1 to 12 digits, generated as in the harness.
Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is a prefix, empty or ending odd, with only even digits after it |
| P3 | appending an even digit changes nothing |
| P4 | appending an odd digit makes the whole string the answer |
| P5 | prepending `2` prepends it to the answer, or keeps `""` |
| P6 | the arms agree |

All 13,500 checks pass: `1500 cases: checksum 489661812, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of 100000 mostly-even
digits with the only odd digit at index 9, so every `rfind` probe
scans nearly the whole string and the sliced answer is 10 digits.
Every implementation prints `50 rounds of 100000 digits: checksum
639432430`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 6.6
at the start and 6.0 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 531 ms, Rust 88 ms (90 ms with overflow checks on), C
82 ms, and Python 6.10 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
