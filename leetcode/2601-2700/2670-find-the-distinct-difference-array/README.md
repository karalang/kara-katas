# 2670. Find the Distinct Difference Array

You are given a 0-indexed array `nums` of length `n`. The distinct
difference array of `nums` is an array `diff` of length `n` such that
`diff[i]` is equal to the number of distinct elements in the suffix
`nums[i + 1, ..., n - 1]` subtracted from the number of distinct
elements in the prefix `nums[0, ..., i]`. Return the distinct difference
array of `nums`.

```
nums = [1,2,3,4,5]  ->  [-3,-1,1,3,5]
nums = [3,2,3,4,2]  ->  [-2,-1,0,2,3]
```

**Constraints:** `1 <= n == nums.length <= 50`; `1 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `diff.kara` ★ | every number's count over the whole array taken first; walking forward, a number seen for the first time adds one to the prefix's distinct count, and a number whose count left behind reaches 0 takes one from the suffix's. O(n + the largest number) |
| `diff_sets.kara` | a backward pass grows a `Set` and records how many distinct numbers each suffix holds; a forward pass grows another and subtracts. O(n) |
| `diff_naive.kara` | for each place, the prefix and the suffix counted afresh: a number counts when no number before it in the same part equals it. O(n^3) |
| `diff_rec.kara` | recursion: a recursion over the places carries the numbers seen in the prefix, recurses first, and fills the suffix's distinct counts on the way back, each one the next's plus one when its number appears nowhere after it. Depth: n |
| `diff_iter.kara` | iterators: each place `map`ped to the size of the `Set` its prefix `collect`s from `take`, less the size of the one its suffix collects from `skip`. O(n^2) |
| `diff_solution.kara` | LeetCode's Rust template: `Vec<i32>` in and out, `use std::collections::HashSet`, the suffix counts in a `vec![0; n + 1]` filled backwards, `set.len() as i32`, `Vec::with_capacity(n)` and `.iter().enumerate()` with a `&x` pattern; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one number, one number three times, a run repeated, and every number
new), then 2000 random arrays of 1 to 10 numbers from 1 to 6 and 3 of 50
numbers from 1 to 50, as the total of every entry and a checksum.
`diff.py` mirrors the ★ arm and its output is byte-identical. The mirror
was checked against the sizes of the prefix's and the suffix's sets, on
5000 random arrays of 1 to 12 numbers, and the two agreed on all of
them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `use std::collections::HashSet;`, `Vec<i32>` three
times, `vec![0; n + 1]`, `HashSet::new()`, `Vec::with_capacity(n)`,
`for (i, &x)`, `struct Solution;`, two `|&x|` closures and a
`Solution::` call. `check` reports 11 errors and `karac fix` carries the
arm in one call, reporting 16 edits. The `use` goes, as `Set` is in
Kāra's prelude, and `HashSet::new()` becomes `Set.new()`; `vec![0; n +
1]` becomes `Vec.filled(n + 1, 0)`; the `::` paths become `.`; the `&`
leaves the loop pattern and the closures; the generic brackets take
Kāra's spelling and the struct gets its braces. `set.len() as i32` and
the adapter's `as i32` and `as i64` stand as Rust wrote them. A second
call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each place i, every value from 1 to 50 looked for in
`nums[0..=i]` and in `nums[i + 1..]`, and the values found in the first
counted less those found in the second. It checks 400 random arrays of 1
to 8 numbers from 1 to 5, one in four allowed up to 50, all drawn before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | `nums` reversed: its entry at n - 1 - i the negated entry at i - 1, for i from 1, and its last entry the count of distinct numbers |
| P3 | every number x renamed 51 - x: the same answer |
| P4 | every number written twice in place: the entry at 2 i + 1 the entry at i |
| P5 | the entries never fall, and the last is the count of distinct numbers |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 1346: checksum 860910913,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
sizes of sets in Python. On a failure it prints the first ten and then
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
| M1 | ★: the numbers never there counted in the suffix | P1 400, P2 400, P5 400, P6 400 |
| M3 | ★: a number above 40 never counted in the prefix | P1 47, P2 47, P3 386, P5 47, P6 47 |
| M4 | ★: the suffix count falling only at the first six places | P1 108, P2 108, P4 255, P5 108, P6 108 |
| M7 | sets: the suffix counts capped at four | P1 42, P2 54, P6 42 |
| M9 | sets: the last number never in a suffix | P1 353, P2 353, P4 353, P6 353 |
| M10 | sets: the suffix counts read backwards | P1 353, P2 353, P4 400, P5 353, P6 353 |
| M12 | naive: a part looked at from the front | P1 241, P2 241, P6 241 |
| M14 | naive: only a repeat right after counted | P1 161, P2 161, P5 161, P6 161 |
| M16 | naive: a part's last number never counted | P1 377, P2 360, P4 377, P5 232, P6 377 |
| M17 | rec: the prefix counted at every number | P1 241, P2 241, P4 400, P5 241, P6 241 |
| M18 | rec: the suffix counted at every number | P1 201, P2 218, P4 353, P6 201 |
| M19 | rec: a number above 45 never fresh | P1 32, P2 32, P3 369, P5 32, P6 32 |
| M22 | iter: the prefix without the place's own number | P1 400, P2 400, P4 400, P5 232, P6 400 |
| M23 | iter: the suffix taken at most five long | P1 62, P2 85, P4 179, P5 12, P6 62 |
| M24 | iter: the prefix taken at most six long | P1 50, P2 62, P4 216, P5 50, P6 50 |
| M28 | solution: the set never cleared | P1 342, P2 342, P6 342 |
| M30 | solution: a number above 25 never in a suffix | P1 68, P2 70, P3 353, P6 68 |

P1, P2 and P6 kill all seventeen, P5 eleven, P4 nine and P3 three:
renaming keeps which numbers repeat, and only an edit that looks at a
number's value, as M3, M19 and M30 do, tells the two apart.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as a kept edit, because the same slip
fails alike in every arm. An edit that is off at every place fails on
all 400 arrays alike: the suffix less the prefix, the suffix holding the
place's own number, the prefix started at 1 and the empty suffix counted
as one (M5, M13, M20, M21, M29, as M1); and the prefix without the
place's own number (M8, M15, M31, as M22). The prefix or the suffix
counted at every number fails on the 241 arrays with a repeat (M2, M25,
as M17), and each number counted once in all, in the ★ arm, fails on
the same arrays but passes P4 and P5 (M6, as M12). The last number never in a suffix, or each suffix without the next place's
number (M26, M27, as M9), and the set never cleared (M11, as M28) make
the rest.

Seven edits were replaced before the merged run. Six failed like an
edit kept elsewhere and left their arm short of three distinct
failures: the ★ arm's suffix losing one at every number and entry taken
before the number leaves the suffix, the sets arm's suffix holding its
own place's number, the rec arm's prefix without its own place's number,
and the iter arm's suffix holding its own place's number and suffix
less the prefix. The seventh, the template's first number never in a
suffix, survived, and could not do otherwise: the suffix count of the
first place is never read, as every entry takes the count after it.
These arrays are short and most slips break every one, so the
replacements, M3, M4, M7, M19, M23, M24 and M30, look only at large
numbers or past the first few places, and fail on fewer arrays.

## Verification

Every arm prints the same output as `diff.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.24 to 0.52 s under every lane (compile included where there is one),
and the differential 0.63 to 1.4 s.

## Benchmarks

The bench builds 200000 numbers from 1 to 50 once from its own
generator, then makes 600 passes, each giving 100 places the generator
picks a new number and asking for the distinct difference array, and
folds its total, raised by 10^7 so that it is never negative, its
entries at every 1000th place and the pass into the checksum. It uses
the ★ arm's counts in all five languages. Every implementation prints
`600 passes over 200000 numbers: checksum 428533139`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
