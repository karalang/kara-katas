# 2597. The Number of Beautiful Subsets

You are given an array `nums` of positive integers and a positive
integer `k`. A subset of `nums` is beautiful if it does not contain two
integers with an absolute difference equal to `k`. Return the number of
non-empty beautiful subsets of the array `nums`. Two subsets are
different if and only if the chosen indices to delete are different.

```
nums = [2,4,6], k = 2  ->  4    ([2], [4], [6], [2,6])
nums = [1], k = 1      ->  1
```

**Constraints:** `1 <= nums.length <= 18`; `1 <= nums[i], k <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `beautiful.kara` ★ | two numbers can only clash when they leave the same remainder mod k, so the numbers fall into groups (a `SortedMap` of remainder to a `SortedMap` of value to copies) that never clash with each other, and the answer is the product of each group's count of subsets, less the empty one. Within a group, walked in order of value, a value can be taken in 2^c - 1 ways for its c copies, unless the value k below it was taken: the house-robber recurrence. O(n log n) |
| `beautiful_back.kara` | backtracking: each number in turn left out, or taken when no number k above or below it is in the subset so far, with the count of each value taken kept in an array of 1001 as the subset grows and shrinks. O(2^n) |
| `beautiful_naive.kara` | every non-empty subset as a bitmask, each checked pair by pair for two numbers k apart. O(2^n n^2) |
| `beautiful_rec.kara` | recursion over the distinct values in order, carrying a `SortedSet` of the values barred so far: the subsets from value i on leave it out, or, when it is not barred, take one of the 2^c - 1 non-empty choices of its copies and bar value + k for the rest. At most 2^d calls for d distinct values |
| `beautiful_iter.kara` | iterators: each number's clashes as a bitmask, then a `fold` over the numbers growing the list of beautiful subsets (as bitmasks), each step `chain`ing every subset so far with the ones the number does not clash with, the number added. O(2^n) |
| `beautiful_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `i32` in, `i32` out, the backtracking as a nested `fn dfs` over a `&mut Vec<i32>` of counts; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (1 to 18, where every neighbour clashes; 18 copies of one number,
where nothing does; the largest k; and 1 and 1000 twice each with k =
999), then 300 random arrays of 1 to 10 numbers up to 10 with k from 1
to 4, and 3 of 18 numbers up to 30 with k from 1 to 5, each as a total
of the answers and a checksum. `beautiful.py` mirrors the ★ arm and its
output is byte-identical. The mirror was checked against a brute force
that tries every subset and every pair in it, on 3000 random arrays of
1 to 9 numbers up to 12 with k from 1 to 6 and on the four fixed cases
beyond LeetCode's, and the two agreed on all of them.

## Check and fix

`check` flagged one of the five Kāra arms as first written. The rec arm
merged runs of equal values through Rust's `match values.last_mut() {
Some(last) if last.0 == x => last.1 += 1, _ => values.push((x, 1)) }`;
E0236 says Kāra has no `last_mut` and to write through an index after
checking the vector is not empty, and `karac fix` rewrites it in one
call as `if values.len() > 0 and values[values.len() - 1].0 == x {
values[values.len() - 1].1 += 1; } else { values.push((x, 1)); }`. The
fix leaves the `else` block on one line; it is written out here as
`karac fmt` lays it out. The ★, backtracking, naive and iter arms were
clean. A second call finds nothing on any of them.

The template wrote its backtracking as a `fn dfs` nested inside the
method, with `&Vec<i32>` and `&mut Vec<i32>` parameters, `&nums` and
`&mut cnt` arguments, `usize` index casts, `vec![0; 1001]`, `||` and
`&&`, `struct Solution;`, a `Solution::` call and a `|&x|` closure
pattern. `check` reports 14 errors and `karac fix` carries the arm in
one call, reporting 27 edits. The nested `fn` moves above the `impl`,
since a nested function captures nothing and means the same at the top
level. The parameters become `ref Vec[i32]` and `mut ref Vec[i32]`, the
`&` leaves the first argument, and `&mut cnt` becomes `mut cnt`. The
`as usize` casts go and `vec![0; 1001]` becomes `Vec.filled(1001, 0)`.
The operators take Kāra's spelling, the struct gets its braces, the
`::` path becomes `.`, the `&` leaves the closure pattern, and the
adapter's `as i64` on the `i32` result goes, since Kāra widens it on its
own. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every subset built as a list, one number at a time taken or
not, and the non-empty ones with no two numbers k apart counted. It
checks 400 random arrays of 1 to 8 numbers from 1 to 10 with k from 1
to 4, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answer |
| P3 | every number 3 larger: the same answer |
| P4 | a number put on further than k from every other: twice the answer and one more |
| P5 | every number and k doubled: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 10912: checksum 767204182,
14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were
checked against a Python brute force over the same arrays. On a failure
it prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: values 2k apart clashing | P1 236, P4 143, P6 236 |
| M3 | ★: a clash forgetting the taken ways | P1 205, P6 205 |
| M6 | ★: a group starting with one taken way | P1 400, P4 86, P6 400 |
| M7 | back: a clash with 1 below missed | P1 21, P2 36, P3 21, P5 21, P6 21 |
| M10 | back: the first number skipped | P1 400, P2 127, P6 400 |
| M11 | back: copies counted as one | P1 69, P2 52, P6 69 |
| M12 | naive: neighbouring indices never compared | P1 140, P6 140 |
| M13 | naive: only the larger first compared | P1 142, P2 179, P6 142 |
| M16 | naive: a pair with the second number left out compared | P1 72, P6 72 |
| M17 | rec: the value k + 1 above barred | P1 224, P4 133, P5 199, P6 224 |
| M19 | rec: a barred value taken when it has copies | P1 73, P6 73 |
| M21 | rec: only the latest value barred | P1 85, P6 85 |
| M22 | iter: numbers k or more apart clashing | P1 280, P4 400, P6 280 |
| M24 | iter: the empty subset counted | P1 400, P4 400, P6 400 |
| M25 | iter: each clash marked one place up | P1 156, P6 156 |
| M28 | solution: a number put back twice | P1 205, P2 61, P6 205 |
| M31 | solution: the last number never offered | P1 400, P2 127, P4 144, P6 400 |

P1 and P6 kill all seventeen, P2 and P4 six each, P5 two and P3 one.
P3 and P5 move every number, and only a slip tied to where the numbers
sit catches on them: the backtracking arm's clash with 1 below missed
(M7), which turns on the number 1, and the rec arm's barring value + k +
1 (M17), whose wrong pair stops lining up once everything is doubled.

All thirty-one edits ran, and none crashed or failed differently under
the two backends. The ★ arm's second edit was first values up to k
apart clashing (`value - last <= k`); within one remainder group the
values differ by a multiple of k, so no gap is below k and the edit is
equivalent. It survived, and was replaced by values 2k apart clashing
(M2). Fourteen are not kept, and none survives. Ten fail with the same
counts as a kept edit: the ★ arm's grouping by the remainder mod k + 1
and the naive arm's clash marked beautiful (M4, M15, as M3); the empty
subset counted in the ★, naive and template arms, the rec arm's empty
choice of copies counted, and the iter arm's number added only where it
clashes and first grown subset dropped (M5, M14, M29, M18, M23, M26, as
M24); the template's clash with 1 below missed (M27, as M7); and the
backtracking arm's number never put back (M9, as M28). Four fail alike
in pairs that no kept edit matches, and each would have taken a place
from an arm's own edits: copies counted in c ways in the ★ arm and as
one in the rec arm (M1, M20), and only the numbers below looked at in
the backtracking arm and the template (M8, M30).

## Verification

Every arm prints the same output as `beautiful.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 2 s, except the naive arm, which walks
2^18 subsets for each of five 18-number arrays and takes 50 s; the
differential takes 2.3 s. Under `karac __mir-llvm-asan` (compile
included) the arms take 0.3 to 0.7 s, the naive arm 6.4 s, and the
differential 1.0 s.

## Benchmarks

The bench builds 18 numbers from 1 to 30 once from its own generator,
then makes 2000000 passes, each setting one number the generator picks
to a new one and folding the answer for a k from 1 to 5, plus the pass,
into the checksum. It uses the ★ arm's grouping in all five languages:
ordered maps in Kāra (`SortedMap`) and Rust (`BTreeMap`), dicts walked
in sorted order in Python, and in C and Go, which have no ordered map,
the numbers sorted by (remainder, value) and each run of one remainder
walked in order, which visits the groups and values in the same order.
Every implementation prints `2000000 passes over 18 numbers: checksum
920622004`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
