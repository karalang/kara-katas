# 2681. Power of Heroes

You are given a 0-indexed integer array `nums` representing the
strength of some heroes. The power of a group of heroes is `max(nums[i0],
..., nums[ik])^2 * min(nums[i0], ..., nums[ik])`. Return the sum of the
power of all non-empty groups of heroes possible, modulo 10^9 + 7.

```
nums = [2,1,4]  ->  141
nums = [1,1,1]  ->  7
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `power.kara` ★ | with the strengths sorted, a group whose strongest is x has power x^2 times its weakest; the weakest is x alone or an earlier strength with every one between free to join, so the sum of those weakest is carried as s, doubled at each step and the strength just passed added. O(n log n) |
| `power_pairs.kara` | with the strengths sorted, every pair j <= i is the weakest and the strongest of 2^(i - j - 1) groups, or of the one group {i} when j == i, from a table of powers of two. O(n^2) |
| `power_naive.kara` | every non-empty group formed from the bits of a mask, its strongest and weakest found, and its power added. O(2^n n) |
| `power_rec.kara` | recursion: a recursion over the sorted strengths carries s and adds the power of the groups whose strongest is the strength at i. Depth: n |
| `power_iter.kara` | iterators: the strengths sorted, then one `fold` carrying the total and s |
| `power_solution.kara` | LeetCode's Rust template: `mut nums: Vec<i32>` in, `i32` out, a `const MOD: i64` inside the method, `nums.sort_unstable()`, and `for &x in &nums` with `let x = x as i64`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one hero, one hero as strong as can be, ties in pairs, and the strongest
and weakest together), then 2000 random arrays of 1 to 10 strengths from
1 to 50, and 3 of 16 strengths up to 10^9, as a total of the answers and
a checksum. The big cases are 16 strengths, not 10^5, because the naive
arm forms every group; at up to 10^9 they still take every product
through the modulus. `power.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every group summed
exactly and then reduced, on 3000 random arrays of 1 to 8 strengths, a
third of them up to 10^9, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `mut nums: Vec<i32>`, `nums.sort_unstable()`, `for
&x in &nums`, `struct Solution;`, and an adapter with `Vec<i32>`, a
`|&x|` closure, a `Solution::` call and `as i64`. `check` reports 8
errors and `karac fix` carries the arm in one call, reporting 13 edits.
The `mut` parameter becomes `nums: own Vec[i32]` with `let mut nums =
nums;` at the body's start; `sort_unstable` becomes `sort`; `for &x in
&nums` becomes `for x in ref nums`, a Kāra pattern already matching
through the reference; and the generic brackets, the struct, the
closure's `&` and the `::` path take Kāra's spelling, the adapter's
`as i64` going as the `i32` result widens. The `const` inside the
method, `1_000_000_007`, `let x = x as i64` and `ans as i32` stand as
Rust wrote them. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every non-empty group formed from the bits of a number, its
members collected, its strongest and weakest found with `max` and
`min`, the powers summed exactly and the sum reduced modulo 10^9 + 7.
It checks 400 random arrays of 1 to 6 strengths from 1 to 50, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the strengths in reverse order: the same answer |
| P3 | every strength doubled: the answer times 8 |
| P4 | every strength 1: 2^n - 1 |
| P5 | at least the sum of the strengths cubed, and at most 2^n - 1 times the largest cubed |
| P6 | each arm agrees with at least three of the other five |

With at most 6 strengths of at most 50, no sum reaches the modulus, so
P5's bounds hold on the answer as it is.

The differential prints `400 arrays, total 211896150: checksum
310323095, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were
checked against every group summed in Python. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: s never doubled | P1 280, P4 280, P6 280 |
| M5 | ★: s moved on before the power is added | P1 337, P4 337, P5 40, P6 337 |
| M6 | ★: sorted strongest first | P1 335, P6 335 |
| M9 | pairs: the hero alone left out | P1 400, P4 400, P5 163, P6 400 |
| M10 | pairs: the strongest not squared | P1 399, P3 400, P5 399, P6 399 |
| M11 | pairs: the strengths never sorted | P1 292, P2 334, P6 292 |
| M12 | naive: the whole team never formed | P1 400, P4 400, P5 63, P6 400 |
| M13 | naive: the first hero never in a group | P1 400, P2 327, P4 400, P5 113, P6 400 |
| M15 | naive: the weakest started at 30 | P1 295, P3 364, P5 27, P6 295 |
| M17 | rec: the end adding 1 | P1 400, P3 400, P4 400, P5 65, P6 400 |
| M18 | rec: the strength never added to s | P1 337, P4 337, P6 337 |
| M19 | rec: the weakest hero skipped | P1 400, P4 400, P5 120, P6 400 |
| M22 | iter: the hero alone counted by its square | P1 399, P3 400, P5 391, P6 399 |
| M25 | iter: s tripled | P1 280, P4 280, P5 32, P6 280 |
| M26 | iter: the strongest doubled, not squared | P1 399, P3 400, P4 400, P5 399, P6 399 |
| M27 | solution: s given the square | P1 333, P3 337, P5 293, P6 333 |
| M29 | solution: the first hero dropped | P1 400, P2 327, P4 400, P5 163, P6 400 |

P1 and P6 kill all seventeen, P5 thirteen, P4 eleven, P3 six and P2
three.

M22 was first the iter arm's total started at 1, then its groups with a
weaker hero counted twice, `x + 2 s`. Both failed with the same counts
as kept edits, the first as M17 and the second as M5, and the edit was
replaced.

All thirty-one edits in the table's run were killed, and none crashed or
failed differently under the two backends. Fourteen are not kept.
Twelve fail with the same counts as a kept edit, because the same slip
fails alike in every arm: the strengths never sorted, or the naive
arm's strongest taken as the last member (M1, M16, M20, M24, as M11);
the hero alone left out (M3, as M9); the strongest not squared (M4, as
M10); every pair one group, which is s never doubled (M7, as M2); one
doubling too many (M8, as M5); the weakest squared rather than the
strongest, which is what sorting strongest first computes (M14, as M6);
one too many at the end, s started at 1, or one more for every hero
(M21, M28, as M17); and the iter arm's heroes alone only (M23, as M18).
The template's strengths one less and its modulus 10^6 + 7 (M30, M31)
fail in ways of their own but were left over once the arm had its
share.

## Verification

Every arm prints the same output as `power.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.25 to 0.84 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run`, 4.3 s; the differential
takes 0.53 to 0.73 s.

## Benchmarks

The bench builds 200000 strengths from 1 to 10^9 once from its own
generator, then makes 40 passes, each setting 1000 places the generator
picks to new strengths and asking for the sum, and folds every answer
plus the pass into the checksum. It uses the ★ arm's sorted copy and one
pass carrying s in all five languages, each with its own library sort:
`sort` in Kāra and Rust, `qsort` in C, `sort.Slice` in Go and
`sorted` in Python. Every implementation prints `40 passes over 200000
strengths: checksum 112989494`, under both a `KARAC_AUTO_PAR=0` build and
a default one.

BENCHTAB
