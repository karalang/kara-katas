# 1850. Minimum Adjacent Swaps to Reach the Kth Smallest Number

You are given a string `num`, representing a large integer, and an
integer `k`. We call some integer wonderful if it is a permutation of
the digits in `num` and is greater in value than `num`. There can be
many wonderful integers. However, we only care about the smallest-valued
ones. Return the minimum number of adjacent digit swaps that needs to be
applied to `num` to reach the `k`th smallest wonderful integer. The
tests are generated in such a way that the `k`th smallest wonderful
integer exists.

```
num = "5489355142", k = 4    ->  2      (the 4th is "5489355421")
num = "11112", k = 4         ->  4      (the 4th is "21111")
num = "00123", k = 1         ->  1      (the 1st is "00132")
```

**Constraints:** `2 <= num.length <= 1000`, `1 <= k <= 1000`, `num` only
consists of digits.

The arms are `fn get_min_swaps(num: String, k: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `get_min_swaps.kara` ★ | the `k`th smallest wonderful integer made by stepping `k` times to the next arrangement, each step the usual one (the last digit below the one after it, swapped with the last digit above it, and the tail after it reversed with `[i + 1..].reverse()`), then `num` walked into it, each place taking the nearest matching digit and bubbling it left one swap at a time. O(k n + n^2) |
| `get_min_swaps_fenwick.kara` | the ★ arm's steps found with `rev().find()`, and the swaps counted without moving anything: each digit of the target matched to the first place of that digit in `num` not yet taken, from a `VecDeque` per digit, and the pairs of those places out of order counted with a Fenwick tree. O(k n + n log n) |
| `get_min_swaps_shift.kara` | each step's tail sorted rather than reversed, the same since it was falling; and each matching digit, found with `position`, moved into place by `remove` and `insert`, which costs as many swaps as it moves. O(k n + n^2) |
| `get_min_swaps_merge.kara` | the steps over the string's bytes, each found by a walk back from the end to the first digit below the one after it; the places matched as in the Fenwick arm, and the pairs out of order counted by a merge sort. O(k n + n log n) |
| `get_min_swaps_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `next_perm` helper on `Self`, and the same greedy walk with `swap`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 4 1`);
five edges, two digits, two equal digits two steps on, the last two
digits swapped, `"1234"` stepped to its last arrangement, and a `1`
moved from the end to the front (`1 2 1 6 1`); the constraints' most,
1000 random digits with `k` of 1000, and a 0 then 900 digits falling
from 9 to 1, with `k` of 1, which turns the whole tail round, and of
1000 (`the most: 14 360001 359947`); and 3000 random cases of 2 to 12
digits, mostly 0 to 3, each the digits sorted and stepped on up to 49
arrangements, with `k` up to 20 more and never past the last (`3000
random cases: checksum 158767911`). `get_min_swaps.py` mirrors the ★
arm, and its output is byte-identical. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, Fenwick and shift arms check clean as first
written. The harness first built each case's text as `d.iter().map(|x|
f"{x}").collect()` into a `String`; check refuses it with E0200, as a
Kāra `String` gathers `char`s, and says to collect a `Vec[String]` and
`join("")`, which the harness now does (by design, with no machine fix,
B-2026-11-10-34). The merge arm's `sort_counting(v: Vec[i64])` hands `v`
back in `return (v, 0)`, and check refuses giving away a borrowed
parameter with E0200; `karac fix` makes it `v: own Vec[i64]` and drops
four `as i64` casts on a `u8` that widens itself, 5 fixes. The Rust
solution takes 12 fixes by `karac fix`'s count, and its diff is: `struct
Solution {}` added; `Vec<u8>` to `Vec[u8]`, with `num.bytes().collect()`
to `num.bytes().iter().collect()`; `Self::next_perm(&mut a)` to
`Solution.next_perm(mut a)`; `a: &mut Vec<u8>` to `a: mut ref Vec[u8]`;
and in the harness, two `fall.clone()` to `fall` and an `as i64`
dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every arrangement of the digits gathered once each in a
`Set[String]` and sorted, the `k`th after `num` taken, and the fewest
swaps of neighbours that reach it found by a breadth-first search over
arrangements. It runs 2000 random cases of 2 to 7 digits, mostly 0 to 3,
each the digits sorted and stepped on up to 29 arrangements, with `k` up
to 10 more and never past the last. Each arm meets six properties on
each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | no more swaps than going by an arrangement part of the way, from 1 to `k - 1` steps on: the swaps to it, then from it on |
| P3 | no more than `n (n - 1) / 2`, every pair of places swapped once |
| P4 | the first digit put in front again gives the same answer |
| P5 | at least half the places where the target differs from `num`, as each swap moves two digits |
| P6 | the ★ arm's answer |

As first written it did not check: the literal reading gathers each
arrangement with `all.insert(d.iter().collect())` into its
`Set[String]`, and check refused that `collect` with E0516, "the method
call `.collect` with no resolved callee is not lowered yet", where
`Vec.push` takes the same `collect`'s target from its slot. That is
B-2026-12-02-220, fixed in the compiler, and the differential is unchanged. All
60,000 checks pass on every arm: `2000 cases: checksum 344852802, 60000
checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`. Python, over the same cases,
gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. Three first
choices were replaced because they crashed: the ★ arm's tail left
unreversed, the shift arm's tail sorted from one place too far, and the
solution's one step too many each make a larger arrangement than the
next, so the steps can run past the last and index out of bounds; they
now count each swap as the distance still to go, swap the matching digit
into place rather than shift it, and start the count at 1.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a digit equal to the one stepped on taken to swap with it | P1 541, P2 17, P5 296, P6 2164 |
| M2 | ★: each swap counted as the distance its digit still has to go | P1 1919, P2 367, P5 1400, P6 7676 |
| M3 | Fenwick: one swap too many for each place | P1 2000, P3 750, P4 2000, P6 2000 |
| M4 | Fenwick: each digit matched to the last place of it, not the first | P1 1422, P4 2000, P6 1422 |
| M5 | shift: each matching digit swapped into place, not shifted | P1 635, P2 55, P6 635 |
| M6 | shift: each digit moved counted as one swap however far | P1 1862, P3 280, P4 2000, P6 1862 |
| M7 | merge: each pair across a merge counted once, not once per digit left | P1 1651, P4 2000, P6 1651 |
| M8 | merge: one step too few | P1 1877, P2 599, P5 903, P6 1877 |
| M9 | solution: the count started at 1 | P1 2000, P3 318, P6 2000 |
| M10 | solution: each swap counted twice | P1 2000, P3 484, P6 2000 |

## Benchmarks

The bench builds ten strings of 1000 random digits once and makes 5 *
10^4 calls of the ★ arm, each call's string and `k`, from 1 to 1000,
drawn from the checksum so far. Each call is handed the string itself,
not a copy. It checks clean as first written. Every implementation
prints `50000 calls: checksum 921518730`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.21 s against Rust's 0.22 s (0.17 s with overflow checks
on), C's 0.13 s and Go's 0.34 s; Python takes 13.6 s.
