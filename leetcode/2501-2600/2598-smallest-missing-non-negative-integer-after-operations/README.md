# 2598. Smallest Missing Non-negative Integer After Operations

You are given a 0-indexed integer array `nums` and an integer `value`.
In one operation, you can add or subtract `value` from any element of
`nums`. The MEX (minimum excluded) of an array is the smallest missing
non-negative integer in it. Return the maximum MEX of `nums` after
applying the operation any number of times.

```
nums = [1,-10,7,13,6,8], value = 5  ->  4    (-10 -> 0, 7 -> 2, 13 -> 3)
nums = [1,-10,7,13,6,8], value = 7  ->  2    (-10 -> 4)
```

**Constraints:** `1 <= nums.length, value <= 10^5`;
`-10^9 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `mex.kara` ★ | adding or taking away value keeps a number's remainder mod value and reaches every integer with it, so a number can become m exactly when it shares m's remainder. The numbers counted by remainder (`rem_euclid`) in an array, then m walked up from 0, using one number of m's remainder each time, until none is left. O(n + value + answer) |
| `mex_map.kara` | the same walk with the remainders counted in a `Map`, written `((x % value) + value) % value`, so only the remainders that occur take room |
| `mex_naive.kara` | for m = 0, 1, 2, ... in turn, the numbers searched for one not yet used that steps of value turn into m; the first m with none left is the answer. O(n * answer) |
| `mex_rec.kara` | the walk as recursion: m is missing when no number of its remainder is left, and otherwise one is used and the answer is the next m's. answer + 1 deep |
| `mex_iter.kara` | no walk: with c numbers of remainder r, the values r, r + value, ... up to r + (c - 1) value can all be made and r + c value cannot, so the answer is the least c value + r. The counts by `fold`, the least by `map` and `min`. O(n + value) |
| `mex_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `i32` in, `i32` out, the counts in a `vec![0; value as usize]` indexed with `as usize` casts; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (a single 0 with value 1, the most negative number alone with value
10^5, four numbers of one remainder, and value 1, where any number can
become any other), then 300 random arrays of 1 to 12 numbers from -20 to
20 with value from 1 to 6, and 20 of 2000 numbers from -10^9 to 10^9
with value from 1 to 3000, each as a total of the answers and a
checksum. `mex.py` mirrors the ★ arm and its output is byte-identical.
The mirror was checked against a brute force that matches the numbers
one to one onto 0, 1, 2, ... by augmenting paths for as long as it can,
on 3000 random arrays of 1 to 10 numbers from -25 to 25 with value from
1 to 7 and on the six fixed cases, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms as first written, and `karac
fix` finds nothing on them.

The template wrote `Vec<i32>`, `vec![0; value as usize]`, a `for &x`
pattern, `struct Solution;`, a `Solution::` call and a `|&x|` closure
pattern. `check` reports 5 errors and `karac fix` carries the arm in one
call, reporting 10 edits: the generic brackets take Kāra's spelling,
`vec![0; value as usize]` becomes `Vec.filled(value, 0)`, the two `&`
leave their patterns, the struct gets its braces, the `::` path becomes
`.`, the adapter's `as i64` on the `i32` result goes, and `let mut ans =
0` gains an `i32` annotation, since it is returned as the method's
`i32`. The three `as usize` casts inside the index expressions stand
(Kāra accepts them); in 2597's template the same kind of cast was taken
out with the edits around it. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way of moving each number by whole steps of value onto
one of 0 to n - 1, or leaving it where it is, tried by recursion, the
MEX of each result found by looking for 0, 1, 2, ... in turn, and the
largest kept. It checks 400 random arrays of 1 to 6 numbers from -12 to
12 with value from 1 to 5, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answer |
| P3 | every number 3 value smaller: the same answer |
| P4 | the answer put on as one more number: a larger answer |
| P5 | every number replaced by its remainder mod value: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 874: checksum 919517018,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement that tries every choice of targets. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the remainder of a negative number turned positive | P1 64, P3 50, P5 64, P6 64 |
| M3 | ★: two numbers used for each m | P1 123, P4 97, P6 123 |
| M5 | ★: one less returned | P1 400, P4 318, P6 400 |
| M7 | map: a negative number keeping its negative remainder | P1 86, P3 81, P5 86, P6 86 |
| M10 | map: each remainder counted from one | P1 191, P6 191 |
| M11 | map: a missing remainder read as one number | P1 209, P4 130, P6 209 |
| M12 | naive: the number added to m, not taken from it | P1 86, P4 116, P6 86 |
| M13 | naive: every number that fits used up for one m | P1 138, P4 191, P6 138 |
| M15 | naive: the search starting at 1 | P1 242, P6 242 |
| M17 | rec: the last number of a remainder never used | P1 270, P4 130, P6 270 |
| M18 | rec: the remainder of m + 1 read | P1 244, P4 318, P6 244 |
| M19 | rec: m stepped by two | P1 222, P6 222 |
| M22 | iter: the count not scaled by value | P1 142, P4 172, P6 142 |
| M23 | iter: the largest taken | P1 318, P6 318 |
| M26 | iter: every remainder counted from one | P1 400, P6 400 |
| M29 | solution: value passed one larger | P1 286, P3 220, P5 294, P6 286 |
| M31 | solution: the first number dropped | P1 187, P2 120, P6 187 |

P1 and P6 kill all seventeen, P4 eight, P3 and P5 three each, and P2
one. P3 and P5 move the numbers between negative and non-negative, so
they catch the slips in the remainder of a negative number (M1, M7) and
the template's wrong value (M29). P2 catches only the template's first
number dropped (M31), the one edit that depends on where a number sits.

The rec arm's second edit was first two numbers used for each m
(`count[r] -= 2`): a count of 1 then goes to -1, never reads 0 again, and
the recursion never ends, so it died with a stack overflow under both
backends and was replaced by the remainder of m + 1 read (M18). The
template's third edit was first ans stepped by two, which fails with
the same counts as the rec arm's m stepped by two (M19); it was replaced
by value passed one larger (M29), which fails on its own, so the
template keeps two edits of its own.

All thirty-one edits as they stand ran, and none crashed, survived, or
failed differently under the two backends. Fourteen are not kept, and
all fourteen fail with the same counts as a kept edit, because the same
slip fails alike in every arm: the remainder of a negative number turned
positive or counted by its size in the ★, rec, iter and template arms
(M20, M25, M27, as M1); the last number of a remainder never used in
the ★ and map arms (M2, M8, as M17); m stepped by two in the ★ arm (M4,
as M19); the walk starting at 1 in the ★, rec and template arms (M6,
M21, M30, as M15); a remainder used up at its first m in the map arm
(M9, as M13); each number one step short in the naive arm (M16, as
M18); one past each first missing value in the iter arm (M24, as M5); a
remainder used once more than it has in the template (M28, as M26); and
the first number never searched in the naive arm (M14, as M31).

## Verification

Every arm prints the same output as `mex.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.25 to 0.5 s under every lane (compile included where there is one).
The differential takes 9.0 s under `karac __mir-run`, nearly all of it
the literal reading's search over every choice of targets, and 1.6 s
under `karac __mir-llvm-asan`.

## Benchmarks

The bench builds 100000 numbers from -10^9 to 10^9 once from its own
generator, then makes 1500 passes, each setting 100 numbers the
generator picks to new ones and folding the answer for a value from 1
to 1000, plus the pass, into the checksum. It uses the ★ arm's count
and walk in all five languages, with a fresh count array per call
(`calloc` in C). Every implementation prints `1500 passes over 100000
numbers: checksum 198568535`, under both a `KARAC_AUTO_PAR=0` build and
a default one.

BENCHTAB
