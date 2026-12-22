# 1842. Next Palindrome Using Same Digits

You are given a numeric string `num`, representing a very large
palindrome. Return the smallest palindrome larger than `num` that can
be created by rearranging its digits. If no such palindrome exists,
return an empty string `""`.

```
num = "1221"      ->  "2112"
num = "32123"     ->  ""
num = "45544554"  ->  "54455445"
num = "2"         ->  ""
```

**Constraints:** `1 <= num.length <= 100000`, `num` consists of digits,
`num` does not have leading zeros, and `num` is a palindrome.

Each arm is `fn next_palindrome(num: String) -> String` (the solution
arm as `Solution.next_palindrome`, the brute arm as
`next_palindrome_brute`).

## Approaches

| file | mechanism |
|---|---|
| `next_palindrome.kara` ★ | a palindrome is fixed by its first half, so the next permutation of the half's digits, mirrored around the middle digit if there is one. O(n) |
| `next_palindrome_solution.kara` | the Solution template's arm: depth-first backtracking over the half's digit counts, generating its permutations in lexicographic order; the first past the half, mirrored |
| `next_palindrome_brute.kara` | every permutation of all the digits, generated from the digit counts by backtracking; the smallest palindrome greater than `num` kept. Factorial in the length |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's four
examples, an odd-length case with a next palindrome, and one whose half
does not rise (`"2112" "" "54455445" "" "21312" ""`); a 100000-digit
palindrome of ones around a pair of twos, whose answer is folded char
by char (`100000 digits: length 100000, checksum 301598189`); and 2000
random cases whose half is 1 to 6 digits, each 1 or 2, with a middle
digit half of the time, each answer folded the same way, the empty
string folding to 0 (`2000 random cases: 1078 with a next palindrome,
checksum 946252704`). The random digits are only 1 and 2 so the brute
arm's scan of every permutation stays feasible at that length. The
brute arm prints the same first and third lines, but its big line runs
the same pattern at 12 digits in place of 100000 (`12 digits in place
of 100000: length 12, checksum 954578879`).
`next_palindrome.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: the permutations of the digits in lexicographic order,
from the smallest up, and the first palindrome among them greater than
`num`. 1500 random cases whose half is 1 to 4 digits from 0 to 2, the
first of them nonzero, with a middle digit half of the time. Every
case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is empty, or a greater palindrome of the same length and digits, with no leading zero |
| P3 | the answer is empty exactly when the first half does not rise |
| P4 | every digit shifted on by the same amount shifts the answer the same way |
| P5 | applying the arm to the answer goes on validly |
| P6 | the ★ arm's answer |

All 12,000 checks pass: `1500 cases: checksum 256337949, 12000 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20000 rounds of a 1000-digit palindrome
whose half is 500 digits drawn from the LCG, the first of them nonzero,
so a next permutation almost always exists; each answer's length and
then its chars are folded into the checksum. Every implementation
prints `20000 rounds of 1000 digits: checksum 392826088`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
