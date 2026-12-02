# 2611. Mice and Cheese

There are two mice and `n` different types of cheese, and each type
must be eaten by exactly one mouse. A cheese at index `i` is worth
`reward1[i]` points if the first mouse eats it and `reward2[i]` if the
second does. Given `reward1`, `reward2` and a non-negative integer
`k`, return the maximum points the mice can achieve if the first mouse
eats exactly `k` types of cheese.

```
reward1 = [1,1,3,4], reward2 = [4,4,1,1], k = 2  ->  15
reward1 = [1,1],     reward2 = [1,1],     k = 2  ->  2
```

**Constraints:** `1 <= n == reward1.length == reward2.length <= 10^5`;
`1 <= reward1[i], reward2[i] <= 1000`; `0 <= k <= n`.

## Approaches

| file | mechanism |
|---|---|
| `cheese.kara` ★ | every cheese goes to the second mouse, then k move to the first: moving cheese i gains `reward1[i] - reward2[i]`, so the gains are sorted and the k largest moved. O(n log n) |
| `cheese_heap.kara` | a heap: the k largest gains kept in a smallest-first `PriorityQueue` of at most k, the smallest popped whenever there are more. O(n log k) |
| `cheese_naive.kara` | a table over the cheeses: the most points with j cheeses so far eaten by the first mouse, each cheese going to one mouse or the other. No gains and no sorting. O(n k) |
| `cheese_rec.kara` | recursion: the most the cheeses from i on can give with some still owed to the first mouse, each cheese to one mouse or the other, remembered by place and count owed. Depth: n |
| `cheese_iter.kara` | iterators: `zip` and `map` make the gains, sorted largest first, and `take` and `sum` add the k largest to the second mouse's `sum` |
| `cheese_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `i32` in, `i32` out, the gains sorted with `sort_unstable_by(\|a, b\| b.cmp(a))`, and `iter().sum::<i32>()` with `as usize` on k; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one cheese, k of 0, the first mouse better at every cheese, and
ties), then 2000 random pairs of 1 to 10 rewards up to 20 and 3 of 1000
rewards up to 1000, each with a random k from 0 to the length, as a
total of the answers and a checksum. `cheese.py` mirrors the ★ arm and
its output is byte-identical. The mirror was checked against a brute
force that tries every set of k cheeses for the first mouse, on 5000
random pairs of 1 to 9 rewards up to 20, and the two agreed on all of
them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<i32>` five times, `sum::<i32>()` twice,
`sort_unstable_by`, `take(k as usize)`, `struct Solution;`, two
`|&x|` closures and a `Solution::` call. `check` first reports 11
errors and `karac fix` carries the arm in one call, reporting 20 edits:
the generic brackets take Kāra's spelling, the turbofishes go (both sums
are of `i32`s, so the sum's type is known without them),
`sort_unstable_by` becomes `sort_by`, `as usize` goes from k, the `&`
leaves the closures, the struct gets its braces, the `::` path becomes
`.`, and the adapter's `as i64` on the `i32` result goes, as it
widens. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way to hand each cheese to one mouse or the other,
kept when the first mouse eats exactly k, and the most points of those.
It checks 400 random pairs of 1 to 8 rewards from 1 to 9 with k from 0
to the length, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the cheeses in reverse order: the same answer |
| P3 | every reward 5 larger: the answer and 5 for each cheese |
| P4 | the mice swapped and k written n - k: the same answer |
| P5 | every reward doubled: twice the answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 pairs, total 9546: checksum 887904365,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python brute force. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the gains left unsorted | P1 146, P2 171, P4 171, P6 146 |
| M3 | ★: one gain too many moved | P1 259, P4 382, P6 259 |
| M6 | ★: the first cheese left out | P1 400, P2 304, P3 400, P4 161, P6 400 |
| M7 | heap: one gain too few kept | P1 273, P4 382, P6 273 |
| M10 | heap: only the smallest kept gain added | P1 204, P4 316, P6 204 |
| M11 | heap: each cheese's better reward as the base | P1 339, P4 375, P6 339 |
| M13 | naive: the k-th cheese never given | P1 296, P3 296, P4 218, P5 296, P6 296 |
| M15 | naive: unreachable counts carried on | P1 119, P4 241, P5 149, P6 119 |
| M16 | naive: no count reachable at the start | P1 400, P3 400, P5 400, P6 400 |
| M18 | rec: every result remembered as nothing owed | P1 97, P2 92, P4 164, P6 97 |
| M20 | rec: at most one cheese owed | P1 200, P4 311, P6 200 |
| M21 | rec: a point for running out | P1 400, P5 400, P6 400 |
| M22 | iter: the gains sorted smallest first | P1 179, P6 179 |
| M23 | iter: the gains taken the wrong way round | P1 276, P4 375, P6 276 |
| M25 | iter: the largest gain skipped | P1 280, P4 360, P6 280 |
| M28 | solution: half the gains moved | P1 278, P4 383, P6 278 |
| M29 | solution: the first cheese left out of the base | P1 400, P2 310, P3 400, P4 355, P6 400 |

P1 and P6 kill all seventeen, P4 fourteen, and P2, P3 and P5 four each.

All thirty-one edits were killed, and none crashed or failed
differently under the two backends. Fourteen are not kept. Fifteen fall
in six groups that fail with the same counts, because the same slip
fails alike in every arm: the smallest gains moved, the largest popped, or the
gains sorted smallest first (M2, M8, M22); the first mouse's rewards as
the base (M4, M24); the gains taken the wrong way round (M5, M23); a
negative gain counted as 0 or dropped, the best over any count, or the
second mouse given a cheese still owed, all of which let the first
mouse eat fewer than k when that pays (M9, M14, M17, M26); the second
mouse given the first's reward, or the first's rewards given to both
(M12, M31); and the first mouse always chosen when owed, or the
template's gains left unsorted (M19, M27). At most one of each group is
kept, M22 and M23, so thirteen of them are not. The fourteenth, the rewards added for the gain in the
template (M30), fails in a way of its own but would give the template a
third.

## Verification

Every arm prints the same output as `cheese.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output
for every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.31 to 0.61 s under every lane (compile included where there is one),
except the naive and rec arms under `karac __mir-run`, whose tables of
up to 1000 by 1000 take 1.8 and 2.4 s; the differential takes 0.54 to
0.82 s.

## Benchmarks

The bench builds 100000 pairs of rewards up to 1000 once from its own
generator, then makes 100 passes, each giving 10 cheeses the generator
picks new rewards and asking with a new k from 0 to 100000, and folds
every answer plus the pass into the checksum. It uses the ★ arm's sort
of the gains in all five languages: `sort` in Kāra and Rust, `qsort`
in C, `sort.Slice` in Go and `list.sort` in Python. Every
implementation prints `100 passes over 100000 cheeses: checksum
572863563`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
