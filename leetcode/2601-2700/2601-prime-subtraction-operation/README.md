# 2601. Prime Subtraction Operation

You are given a 0-indexed integer array `nums` of length `n`. You may
perform the following operation as many times as you want: pick an
index `i` that you have not picked before, and pick a prime `p`
strictly less than `nums[i]`, then subtract `p` from `nums[i]`. Return
true if you can make `nums` a strictly increasing array with these
operations, and false otherwise.

```
nums = [4,9,6,10]   ->  true   (4 - 3 = 1, 9 - 7 = 2: [1,2,6,10])
nums = [6,8,11,12]  ->  true   (already strictly increasing)
nums = [5,8,3]      ->  false
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= nums[i] <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `prime.kara` ★ | greedy from the left: each number should end as small as it can while staying above the one before, so it takes away the largest prime below x - prev. A sieve up to 1000 fills a table of the largest prime below every m. O(n + 1000 log log 1000) |
| `prime_search.kara` | the same greedy, with the primes up to 1000 in a sorted list and the largest one below x - prev found by `partition_point`. O(n log 168) |
| `prime_naive.kara` | the same greedy, but each number tries every amount to take away, from the largest that keeps it above the one before down to 2, testing each for a prime by trial division, and stays whole if none is prime. O(n x sqrt x) |
| `prime_rec.kara` | the greedy as recursion: the numbers from i on can rise above prev when the number at i is above prev and the rest can rise above it, lowered by the largest prime below x - prev (found by trial division). n deep |
| `prime_iter.kara` | iterators: the sieve, the largest prime below each m by a `scan` after a `once(0)`, and the greedy as a `try_fold` that carries the previous number and stops at the first one that cannot rise above it |
| `prime_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `bool` out, a sieve of `bool`s and, for each number, a downward scan for the largest prime that keeps it above the previous one; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more (a lone 1, two 2s, where no prime is below 2, a 1 after a number
that cannot drop below it, and 1000 then 999, where 1000 less 997 leaves
room for 999), then 2000 random arrays of 1 to 8 numbers up to 20, and
40 arrays of 150 numbers that climb by -3 to 10 at each step (kept
within 1 to 1000, so that some of them can be made to rise), each as how
many can rise and a checksum. `prime.py` mirrors the ★ arm and its
output is byte-identical. The mirror was checked against a brute force
that tries, for every number, leaving it whole or taking away each
prime below it, on 3000 random arrays of 1 to 5 numbers up to 20 and
the three examples, and the two agreed on all of them.

## Check and fix

`check` flagged none of the ★, search, naive and rec arms as first
written, and `karac fix` finds nothing on them.

The iter arm was first written with Rust's `scan`, whose closure writes
its state through `*last = m - 1` and returns `Some(*last)`. `check`
reports it (E0200: the closure writes the state through `*last`, as
Rust's `scan` does), with a follow-on E0238 that the output type cannot
be inferred. `karac fix` carries it in one edit: the closure takes the
state by value as `let mut last = last;`, assigns it, and returns
`Some((last, last))`, the new state and the value out, as Kāra's `scan`
does. The fix writes the closure on one line; the arm keeps it laid out
as `karac fmt` would.

The template wrote `Vec<i32>`, `vec![true; 1001]`, `for &x in &nums`,
`&&` and `!`, `|&x|` in a closure, `struct Solution;` and a
`Solution::` call. `check` reports 8 errors and `karac fix` carries the
arm in one call, reporting 10 edits: the generic brackets take Kāra's
spelling, the `vec!` becomes `Vec.filled(1001, true)`, the loop becomes
`for x in ref nums`, `&&` and `!` become `and` and `not`, the `&`
leaves the closure pattern, the struct gets its braces and the `::`
path becomes `.`. The `p as usize` index stands. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way of leaving each number whole or taking one prime
below it away is tried, and the answer is whether any of them rises
strictly. It checks 400 random arrays of 1 to 4 numbers from 1 to 16,
all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | 1000 put on the end: the same answer |
| P3 | 1 put in front: the same answer as every number 1 smaller (when every number is 2 or more) |
| P4 | a 1 put on the end: false |
| P5 | the distinct numbers in rising order: true |
| P6 | each arm agrees with at least three of the other five |

P3 was first "the last number dropped: true whenever the answer was",
which killed none of the thirty-one edits below: every arm's greedy
decides each prefix on its own, so a slip that answers wrongly for the
whole array answers wrongly for a prefix too. It was replaced by the
property above, which ties an array that must start above 1 to the same
array lowered by 1.

The differential prints `400 arrays, 295 can rise: checksum 175790577,
14400 checks over 6 arms: 0 failures` under every lane in
Verification; the count and checksum of the literal answers were
checked against a Python reading of the statement. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: the prime chosen without the number before | P1 29, P3 32, P6 29 |
| M5 | ★: one less room for the prime | P1 42, P6 42 |
| M6 | ★: even numbers left prime | P1 31, P6 31 |
| M7 | search: a prime up to x - prev allowed | P1 47, P4 54, P6 47 |
| M8 | search: the smallest prime always taken | P1 115, P6 115 |
| M9 | search: 1 taken away when no prime fits | P1 5, P3 26, P4 4, P6 5 |
| M12 | naive: prime squares counted prime | P1 15, P6 15 |
| M13 | naive: a prime leaving the number equal to the one before | P1 181, P2 32, P5 262, P6 181 |
| M14 | naive: 2 never tried | P1 7, P6 7 |
| M17 | rec: 1 counted a prime | P1 1, P6 1 |
| M19 | rec: a number equal to the one before let through | P1 36, P4 35, P6 36 |
| M20 | rec: no prime ever taken away | P1 144, P6 144 |
| M22 | iter: the largest prime up to m, not below | P1 55, P4 44, P6 55 |
| M23 | iter: m itself given as the prime below m | P1 105, P4 400, P6 105 |
| M26 | iter: the first number held above 1 | P1 54, P3 212, P5 67, P6 54 |
| M28 | solution: the scan stopping at composites | P1 50, P6 50 |
| M31 | solution: every other multiple struck | P1 22, P6 22 |

P1 and P6 kill all seventeen, P4 five, P3 three, P5 two and P2 one.
P2 sees only the naive arm's prime that may leave a number equal to
the one before (M13): with 1000 put on the end, its answer changes for
32 arrays.

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and each
fails with the same counts as a kept edit, because the same slip fails
alike in every arm: a number equal to the one before let through in the ★, search, naive and iter arms (M3, M10, M15, M24,
as M19); 1 counted a prime in the ★ and iter arms (M1, M25, as M17);
prime squares counted prime in the ★ and search arms (M2, M11, as M12);
the largest prime up to x - prev in the rec arm (M18, as M7); 1 taken
away when no prime fits in the rec and template arms (M21, M29, as M9);
the smallest prime that fits taken in the naive arm (M16, as M8); and
the scan starting below x in the template (M30, as M4). M27, the
template's sieve starting at 3, fails as M6 does, since both leave the
even numbers prime. M27 replaced a first edit that counted 1 a prime
in the template's sieve: the template's scan stops at 2, so it never
reads 1, and that edit survived as an equivalent.

## Verification

Every arm prints the same output as `prime.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.24 to 1.5 s under every lane (compile included where there is one),
except the search arm, at 11 s under `karac __mir-run` and 4.4 s under
`karac __mir-llvm-asan`, and the iter arm, at 5 s under `karac
__mir-run`; the differential, which tries every prime below every
number by trial division in the literal reading, takes 20 s under
`karac __mir-run` and 6.9 s under `karac __mir-llvm-asan`.

## Benchmarks

The bench builds 150 numbers that climb by -3 to 10 at each step
(within 1 to 1000) once from its own generator, then makes 200000
passes, each moving one number the generator picks by -3 to 3 (kept
within 1 to 1000) and asking the question again, and folds every answer
plus the pass into the checksum. It uses the ★ arm's sieve, table of
the largest prime below every m, and greedy in all five languages.
Every implementation prints `200000 passes over 150 numbers: checksum
978364039`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
