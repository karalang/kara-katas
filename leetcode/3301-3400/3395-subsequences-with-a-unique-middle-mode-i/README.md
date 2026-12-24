# 3395. Subsequences with a Unique Middle Mode I

Given an integer array `nums`, find the number of
subsequences of size 5 of `nums` with a unique middle mode.
A mode of a sequence is an element that appears the maximum
number of times in it; a sequence has a unique mode if it
has only one mode; and a sequence `seq` of size 5 has a
unique middle mode if its middle element `seq[2]` is a
unique mode. Since the answer may be very large, return it
modulo `10^9 + 7`.

```
nums = [1,1,1,1,1,1]      ->  6
nums = [1,2,2,3,3,4]      ->  4
nums = [0,1,2,3,4,5,6,7,8] -> 0
```

**Constraints:** `5 <= nums.length <= 1000`;
`-10^9 <= nums[i] <= 10^9`. The values are arbitrary, not a
small range, so both counting arms compress them to codes
first. The arms also honour `nums.length < 5` (no
subsequence fits, so `0`), which the harness and the
differential both exercise. Each arm is
`fn subsequences_with_middle_mode(nums: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.subsequences_with_middle_mode`; the brute arm as
`subsequences_with_middle_mode_brute`).

## Approaches

| file | mechanism |
|---|---|
| `subsequences_with_a_unique_middle_mode_i.kara` ★ | fix the middle index and sweep it left to right, maintaining the value frequencies on each side (values compressed to codes by sorting a copy, deduplicating, and binary-searching). With `x` the further copies of the middle value among the other four places: `x >= 2` is always valid (the middle value occurs at least 3 times, nothing else more than twice), `x == 0` never is, and `x == 1` is valid exactly when the three other values are pairwise distinct. So per middle, take all left-pair/right-pair combinations, remove the `x == 0` and `x == 1` combinations wholesale, and add back the distinct-other `x == 1` triples, counted value by value from the side frequencies |
| `subsequences_with_a_unique_middle_mode_i_solution.kara` | the Solution template's arm: prefix and suffix frequency tables over the compressed codes (`pref[i]` for `nums[0..i]`, `suff[i]` for `nums[i..n]`), with the count split by the middle value's total occurrence count -- 5, 4 and 3 as products of choose-2 and side counts, and 2 via the distinct-other triples read off the tables |
| `subsequences_with_a_unique_middle_mode_i_brute.kara` | every length-5 subsequence checked literally: five nested loops enumerate the index quintuples and each candidate is tested against the statement as written -- the middle value occurs strictly more often than every other value present -- O(n^5) where the other arms do O(n d) for `d` distinct values |
| `differential.kara` | the three arms against a recursive choose/skip oracle, nine more properties |

Idiomatic probing notes. Coordinate compression is written
the Rust way and works as written: `vals.sort()`,
`vals.dedup()`, and
`nums.iter().map(|x| vals.binary_search(x).unwrap()).collect()`
-- `binary_search` returns an `Option` here (`Some(2)` on a
hit), not Rust's `Result`, and `partition_point(|v| v < x)`
also works as the code lookup. The frequency alternative,
a `Map[i64, i64]` swept with
`*m.entry(v).or_insert(0) += 1` and read back with
`m.get(v).cloned().unwrap_or(0)`, also works as written;
the arms use code-indexed arrays instead so the C mirror
stays the same algorithm without a hash table. The solution
arm's tables are `Vec.filled(n + 1, Vec.filled(d, 0))` rows
cloned forward (`pref[i + 1] = pref[i].clone()`, then
`pref[i + 1][codes[i]] += 1`) and backward over
`(0..n).rev()`; binding a row for reading needs
`let left = ref pref[i];` -- the bare `let left = pref[i];`
is rejected with a machine-applicable suggestion to borrow
it, which is the form used. The differential's oracle
recurses with the taken-so-far vector as `chosen: own
Vec[i64]` (a bare parameter borrows, so `taken.push(...)`
on a copy of it is rejected until `own` is declared, again
with the fix spelled out in the diagnostic), and its
`nums.iter().rev().collect()`, value-shift and relabel
`map`s, and `Vec.filled(n, 42)` also work as written. No
feature gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus `[1,1,1,1,1]`, `[1,2,3,4,5]`, seven `2`s,
`[1,1,2,3,4]`, `[1,2,1,3,4]`, `[1,2,2,2,3]`,
`[2,1,2,1,2]`, `[1,1,2,2,3]`, `[5,5,5,1,1,1]`,
`[1000000000,-1000000000,1000000000,0,1]`, and the
too-short `[1,1,1,1]` and `[1,1]`
(`6 4 0 1 0 21 0 1 1 1 0 6 1 0 0`);
a big case, `[1,2,1,3]` repeated 15 times (60 values)
(`big case: 2484188`); and 2000 random cases from the LCG
(5..16 values over 1..4 distinct values drawn from -1
upward) (`2000 random cases: checksum 692886490`). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`subsequences_with_a_unique_middle_mode_i.py` mirrors the ★
arm, compression and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
recursive choose/skip oracle: walk the array deciding take
or skip for each value, and whenever five have been taken
test the statement literally. No arm recurses or builds
subsequences element by element. 1500 random cases from the
same LCG generation as the harness.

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

All 22,500 checks pass: `1500 cases: checksum 182901044,
22500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 40 random arrays from the LCG
(8000..12000 values over `0..7`, so eight distinct values
and the per-middle frequency scan over the codes is the
work), folding each case's answer into the checksum. Every
implementation prints `40 random cases: checksum
391345867`; that sink was verified identical across the
Kara, Rust, C and Python mirrors. Generation is inside the
timed region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average about
3.0 at the start and about 2.9 at the end with sibling
katas benching on the same VM, so the medians are soft),
one warmup run then medians of 5 runs: Kara 33.5 ms, Rust
25.3 ms (56.7 ms with overflow checks on), C 97.7 ms, and
Python 3.16 s (median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
