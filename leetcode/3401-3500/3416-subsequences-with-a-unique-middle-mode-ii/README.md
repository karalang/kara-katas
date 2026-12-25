# 3416. Subsequences with a Unique Middle Mode II

Given an integer array `nums`, find the number of
subsequences of size 5 of `nums` with a unique middle mode.
A mode of a sequence is an element that appears the maximum
number of times in it; a sequence has a unique mode if it
has only one mode; and a sequence `seq` of size 5 has a
unique middle mode if its middle element `seq[2]` is a
unique mode. Since the answer may be very large, return it
modulo `10^9 + 7`.

```
nums = [1,1,1,1,1,1]       ->  6
nums = [1,2,2,3,3,4]       ->  4
nums = [0,1,2,3,4,5,6,7,8] ->  0
```

**Constraints:** `5 <= nums.length <= 10^5`;
`-10^9 <= nums[i] <= 10^9`. This is 3395 (Subsequences with
a Unique Middle Mode I) with the length cap raised from
1000 to `10^5`, and that cap is the load-bearing change:
scanning every distinct value at every middle was O(n d)
with both factors capped at 1000 there, and is up to `10^10`
here. The values are arbitrary, not a small range, so both
counting arms compress them to codes first. The arms also
honour `nums.length < 5` (no subsequence fits, so `0`),
which the harness and the differential both exercise. Each
arm is
`fn subsequences_with_middle_mode(nums: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.subsequences_with_middle_mode`; the brute arm as
`subsequences_with_middle_mode_brute`).

The larger cap also breaks the 3395 arms' arithmetic: a
pair count `choose2(10^5)` is about `5 * 10^9`, so a product
of two pair counts reaches about `2.5 * 10^19`, past i64.
Both counting arms therefore route every such product
through `mul_mod`, which reduces each factor modulo
`10^9 + 7` before multiplying (the product then stays under
`10^18`), and the star arm's subtraction terms through
`sub_mod`. What stays exact in i64 is the frequency
arithmetic: counts up to `10^5`, their squares up to `10^10`,
and the star arm's aggregate sums (below) up to about
`1.5 * 10^14`.

## Approaches

| file | mechanism |
|---|---|
| `subsequences_with_a_unique_middle_mode_ii.kara` ★ | fix the middle index and sweep it left to right, maintaining the value frequencies on each side (values compressed to codes by sorting a copy, deduplicating, and binary-searching) plus five aggregate sums over those frequencies: with p for the left (prefix) frequency of a value and s for the right (suffix), `pp = sum p^2`, `ss = sum s^2`, `ps = sum p*s`, `pss = sum p*s^2` and `spp = sum p^2*s`. With `x` the further copies of the middle value among the other four places: `x >= 2` is always valid (the middle value occurs at least 3 times, nothing else more than twice), `x == 0` never is, and `x == 1` is valid exactly when the three other values are pairwise distinct. So per middle, take all left-pair/right-pair combinations, remove the `x == 0` and `x == 1` combinations wholesale, and add back the distinct-other `x == 1` triples. The distinct-pair counts and both triple counts are read off the aggregates in O(1) (expanding the triple sum over the other values gives `lo * right_pairs - ro * (ps - la*ra) + (pss - la*ra^2)` and its mirror), and moving the middle updates each aggregate in O(1): adding a value to the left moves `pp` by `2l + 1`, `ps` by `r`, `pss` by `r^2`, `spp` by `(2l + 1) * r`; removing one from the right moves `ss` by `-2r + 1`, `ps` by `-l`, `pss` by `l * (-2r + 1)`, `spp` by `-l^2`. O(n log n) for the compression, then an O(n) sweep with no per-middle loop over distinct values, O(n + d) space |
| `subsequences_with_a_unique_middle_mode_ii_solution.kara` | the Solution template's arm: coordinate compression plus a per-middle loop over the distinct values present, the 3395-style counting. The middle is swept with the side frequencies maintained, and the count is split by the middle value's total occurrence count -- 5, 4 and 3 as products of choose-2 and side counts, and 2 via the distinct-other triples counted value by value from the side frequencies. O(n d) time for `d` distinct values (fine for the harness's small alphabets, and exactly what the star arm's aggregates remove), O(n + d) space |
| `subsequences_with_a_unique_middle_mode_ii_brute.kara` | every length-5 subsequence checked literally: five nested loops enumerate the index quintuples and each candidate is tested against the statement as written -- the middle value occurs strictly more often than every other value present -- O(n^5), so it only ever runs the harness's small cases |
| `differential.kara` | the three arms against a recursive choose/skip oracle, ten more properties, and constraint-scale cases for the two fast arms |

Idiomatic probing notes. Coordinate compression is written
the Rust way and works as written: `vals.sort()`,
`vals.dedup()`, and
`nums.iter().map(|x| vals.binary_search(x).unwrap()).collect()`
-- `binary_search` returns an `Option` here (`Some(2)` on a
hit), not Rust's `Result`, and `partition_point(|v| v < x)`
also works as the code lookup. The frequency alternative, a
`Map[i64, i64]` swept with `*m.entry(v).or_insert(0) += 1`
and read back with `m.get(v).cloned().unwrap_or(0)`, also
works as written, as does assigning codes through a map
(`codes.get(x).is_none()` then `codes.insert(x, next)`);
the arms use code-indexed arrays instead so the C mirror
stays the same algorithm without a hash table. The aggregate
updates also check bundled in a struct with a
`fn bump(mut ref self, ...)` method, tuple destructuring
`let (x, y) = (a.pp, a.ss)`, `left.iter().enumerate()`,
`sort_by_key(|p| p.0)`, `x.pow(2)`,
`v.iter().map(|y| y * y).sum()` with an `i64` annotation,
and `x.checked_mul(x)` returning `Some(10000000000)`; the
star arm keeps the aggregates as plain locals so the bench
mirrors stay line-for-line. The gaps are the same two as in
3413: there is still no index-built vector constructor --
`Vec.filled_with` does not exist (probed:
`error[E0236]: no associated function 'filled_with' on type
'Vec'`), so index-built vectors go through
`(0..n).map(...).collect()` (ledger row
B-2026-12-24-12) -- and there is no
`Vec.reversed()` (probed: `error[E0236]: no method
'reversed' on type 'Vec', did you mean 'reverse'?`), so the
differential's reversal is `nums.iter().rev().collect()`.
`karac fmt --check` would collapse the harness's shown-case
list onto a single line, drop the explicit parentheses in
`mul_mod`, and expand the differential's `Tally` struct,
exactly as it would for the neighbouring katas; all three
stay in the pattern's shape. No new feature gap
found beyond those two.

All three arms print the same 3 lines: the examples above
plus `[1,1,1,1,1]`, `[1,2,3,4,5]`, seven `2`s,
`[1,1,2,3,4]`, `[1,2,1,3,4]`, `[1,2,2,2,3]`,
`[2,1,2,1,2]`, `[1,1,2,2,3]`, `[5,5,5,1,1,1]`,
`[1000000000,-1000000000,1000000000,0,1]`, and the
too-short `[1,1,1,1]` and `[1,1]`
(`6 4 0 1 0 21 0 1 1 1 0 6 1 0 0`);
a big case, `[1,1,2,3,2]` repeated 12 times (60 values)
(`big case: 2373206`); and 2000 random cases from the LCG
(5..16 values over 1..4 distinct values drawn from -1
upward) (`2000 random cases: checksum 131543639`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`subsequences_with_a_unique_middle_mode_ii.py` mirrors the
★ arm, compression and aggregates and all, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
recursive choose/skip oracle: walk the array deciding take
or skip for each value, and whenever five have been taken
test the statement literally. No arm recurses or builds
subsequences element by element. 1500 random cases from the
same LCG generation as the harness, plus constraint-scale
cases for the two fast arms before the loop: a constant
array of 100000 (`choose5(100000)` mod `10^9 + 7` =
502061291), the alternating `[1,2]` pattern at 100000
(417687440) and the `[1,2,3]` pattern at 99999
(637633262) on both fast arms -- the pair-count products
there are the ones that overflow i64 unreduced -- and an
all-distinct array of 100000 answering 0 on the star arm
(the solution arm's per-middle scan over 100000 distinct
values is deliberately not run).

| | property |
|---|---|
| P1 | the three arms equal the choose/skip oracle |
| P2 | reversing the array preserves the count |
| P3 | shifting every value by a constant preserves the count |
| P4 | relabelling by an injective map preserves the count |
| P5 | with fewer than five values every arm answers `0` |
| P6 | a constant array answers `choose5(n)` |
| P7 | an all-distinct array answers `0` |
| P8 | appending a value never drops the count |
| P9 | the arms agree |
| P10 | the count never exceeds `choose5(n)` |
| P11 | constraint scale: the fast arms answer the precomputed counts at n = 100000 / 99999 |

All 22,507 checks pass: `1500 cases: checksum 713552489,
22507 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10 random arrays from the LCG
(80000..100000 values over `0..7`, so eight distinct values
at the constraint scale and the O(n) aggregate sweep is the
work), folding each case's answer into the checksum. Every
implementation prints `10 random cases: checksum
698083654`; that sink was verified identical across the
Kara, Rust, C and Python mirrors. Generation is inside the
timed region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go toolchain on
this machine.

Measured by hand under the build lock (load average about 1.1-1.5, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 100 ms, Rust 102 ms, C 223 ms, Python 5.10 s. The Go mirror is written but untested -- no Go toolchain on this machine.
