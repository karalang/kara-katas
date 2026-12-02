# 2588. Count the Number of Beautiful Subarrays

You are given a 0-indexed integer array `nums`. In one operation you
choose two different indices `i` and `j` and a non-negative integer `k`
such that the `k`th bit (0-indexed) of both `nums[i]` and `nums[j]` is
1, and subtract `2^k` from each of them. A subarray is beautiful if all
of its elements can be made 0 after any number of operations. Return
the number of beautiful subarrays of `nums`. A subarray is a contiguous
non-empty sequence of elements.

```
nums = [4,3,1,2,4]  ->  2    ([3,1,2] and [4,3,1,2,4])
nums = [1,10,4]     ->  0
```

**Constraints:** `1 <= nums.length <= 10^5`; `0 <= nums[i] <= 10^6`.

## Approaches

One operation clears bit `k` in two numbers at once, so it lowers that
bit's count across the subarray by two. A subarray can be cleared
exactly when every bit is set an even number of times, which is when
its XOR is 0, which is when the prefix XORs at its two ends are equal.
Every arm counts the subarrays whose XOR is 0.

| file | mechanism |
|---|---|
| `beautiful.kara` ★ | the prefix XOR carried along, and for each one the earlier prefixes with the same value looked up and counted in a `Map[i64, i64]` seeded with the empty prefix. O(n) |
| `beautiful_sorted.kara` | no Map: all n + 1 prefix XORs written down and sorted, so equal ones sit together, and each run of c equal prefixes gives c(c - 1)/2 pairs of ends. O(n log n) |
| `beautiful_naive.kara` | every subarray tried: from each start the XOR grown one number at a time, and each end where it comes back to 0 counted. O(n^2) |
| `beautiful_rec.kara` | recursion: each call takes the next number into the prefix XOR it is handed, counts the earlier equal prefixes from a `mut ref Map` shared by every call, records the new one, and goes on. n deep |
| `beautiful_iter.kara` | iterators: the prefix XORs made by `scan` behind a leading `once(0)`, `fold`ed into a Map of how often each occurs, and c(c - 1)/2 summed over the Map's `values()` |
| `beautiful_solution.kara` | LeetCode's Rust template: `Vec<i32>` in and `i64` out, a `HashMap<i32, i64>` bumped through `entry(..).or_insert(0)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and four
more (a lone zero, three zeros, four equal numbers, a lone non-zero
number), then 3000 copies of 10^6, where every even-length subarray is
beautiful, then 2000 random arrays of 1 to 12 values below 8 and 20 of
1 to 300 values below 16, each as a total of the answers and a
checksum. The values are small so that beautiful subarrays are common.
The long array is 3000, not the constraint's 10^5, so that the O(n^2)
naive arm stays near two seconds under the MIR interpreter.
`beautiful.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that applies the operation
itself, searching every state it reaches from each subarray for all
zeros, on 3000 random arrays of 1 to 8 values below 8; the two agreed
on all of them.

## Check and fix

`check` flagged two of the five Kāra arms as first written, and `karac
fix` carried each in one call. The ★, sorted and naive arms were clean.

- The rec arm wrote `let earlier = seen.get(next).unwrap_or(0);`, as
  the ★ arm does, but then wrote `seen[next]` and handed `mut seen` to
  the next call while `earlier` was still to be read. `get` hands out a
  `ref i64` into the Map, and `unwrap_or(0)` keeps it a reference, so
  E0516 reports both writes as a mutable borrow of `seen` while
  `earlier` still holds one. The fix copies the value out: `let earlier
  = *seen.get(next).unwrap_or(0);`. The ★ arm reads `earlier` only
  before its one write, so the same line is clean there.
- The iter arm wrote three Rust habits. E0001 says a `mut m` closure
  parameter is Rust syntax, and the fix drops the `mut` and rebinds
  `let mut m = m;` in the body (two edits). With that parsed, the fix
  also writes `std.iter.once(0)` as the prelude's `once(0)`, and the
  `scan` that wrote `*acc ^= x; Some(*acc)` through the state's
  reference as Kāra's by-value form `let acc = acc ^ x; Some((acc,
  acc))`. Four edits in all.

A second call finds nothing on any of them.

The template wrote `use std::collections::HashMap;`, `Vec<i32>`,
`HashMap<i32, i64>`, `HashMap::new()`, `0i64`, `struct Solution;` and a
`Solution::` call. `check` reports 6 errors and `karac fix` carries the
arm in one call, reporting 11 edits: the `use` line goes, since `Map`
is in the prelude; the generic brackets and `::` paths take Kāra's
spelling and `HashMap` becomes `Map`; `0i64` becomes `0`; and the
struct gets its braces. The `entry(x).or_insert(0)` handle, read with
`*e` and bumped with `*e += 1`, stands. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every subarray tried, and each one searched, state by state,
for a way to reach all zeros by the operation itself, the states seen
kept in a `Set` with each state written as one base-8 number. It checks
400 random arrays of 1 to 6 numbers below 8, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answer |
| P3 | every number doubled: the same answer |
| P4 | a 0 put in front: one more, and one more again for each prefix whose XOR is 0 |
| P5 | a bit no number has (64) put at both ends: one more when the whole array's XOR is 0, else the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 433: checksum 326549143,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python count of the subarrays with XOR 0. On a failure it prints the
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
| M3 | ★: each end counted once more | P1 400, P4 400, P5 400, P6 400 |
| M4 | ★: a prefix count reset each time | P1 48, P4 148, P6 48 |
| M5 | ★: each number taken for the prefix | P1 125, P4 137, P5 346, P6 125 |
| M9 | sorted: a run of c counted as c * c / 2 | P1 239, P4 278, P5 54, P6 239 |
| M10 | sorted: the last run never closed | P1 79, P2 91, P4 9, P6 79 |
| M11 | sorted: the prefix ORed | P1 220, P2 210, P4 106, P5 400, P6 220 |
| M13 | naive: the start number read at every end | P1 315, P2 81, P4 391, P5 400, P6 315 |
| M14 | naive: a XOR of 1 counted | P1 231, P3 231, P4 151, P5 66, P6 231 |
| M16 | naive: only the last number read | P1 190, P2 101, P4 137, P5 131, P6 190 |
| M17 | rec: the last number never taken | P1 138, P2 139, P4 54, P5 98, P6 138 |
| M18 | rec: the prefix summed, not XORed | P1 164, P4 106, P5 54, P6 164 |
| M21 | rec: a prefix never recorded | P1 171, P2 139, P4 148, P5 148, P6 171 |
| M22 | iter: the leading prefix 1 | P1 207, P2 163, P3 151, P4 400, P5 151, P6 207 |
| M23 | iter: each number with its low bit flipped | P1 204, P3 181, P4 337, P5 60, P6 204 |
| M26 | iter: the prefix cut to its low three bits | P3 218, P5 400 |
| M27 | solution: the empty prefix not recorded | P1 148, P2 139, P4 400, P5 108, P6 148 |
| M30 | solution: the answer reset to the last count | P1 174, P2 139, P4 400, P5 138, P6 174 |

P1, P4 and P6 kill sixteen, P5 fifteen, P2 nine and P3 four. The one
P1 misses is M26, the iter arm's prefix cut to its low three bits: the
random arrays hold only values below 8, so the cut changes nothing
there, and only P3 (every number doubled, up to 14) and P5 (64 at both
ends) reach a value it loses.

One first edit was replaced. The iter arm's each number taken for the
prefix, `let acc = x;`, does not compile: `x` is the reference the walk
hands out, so the `scan` closure would return `Option[(ref i64, ref
i64)]` where the state is an `i64`, and the typechecker says so. Its
replacement, each number with its low bit flipped (M23), is kept. None
of the edits that ran crashed or failed differently under the two
backends.

Fourteen are not kept, and none survives. All fourteen fail with the
same counts as a kept edit, since the same slip fails alike in every
arm: the empty prefix not recorded in the ★ and rec arms, the leading 0
left out of the sorted arm, each lone number or the first start skipped
in the naive arm, and the template's first number skipped (M1, M20, M7,
M12, M15, M31, as M27), all of which lose some subarrays at the front;
the prefix summed in the ★ arm and the template, and the sorted arm's
prefixes left unsorted (M2, M29, M8, as M18); each prefix recorded
twice in the ★ arm and the template (M6, M28, as M21); the rec arm's
prefix not carried (M19, as M5); and a prefix paired with itself or a
new prefix counted twice in the iter arm (M24, M25, as M3).

## Verification

Every arm prints the same output as `beautiful.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the ★ arm takes 0.4 s, the naive arm 1.8 s, and the
differential 1.9 s; under `karac __mir-llvm-asan` (compile included)
the ★ arm takes 0.5 s, the naive arm 0.7 s and the differential 1.1 s.

## Benchmarks

The bench builds 4 arrays of 100000 values below 1024 once from its own
generator, so that the 1024 possible prefix XORs repeat often, then
makes 30 passes. Each pass sets one value of every array (picked by the
generator) to a new one, then asks every array, starting at an offset
the checksum so far picks, and folds each count plus the pass into the
checksum. Every ask builds a fresh map, so the bench measures 100000
map lookups and writes per ask. The bench uses the ★ arm in all five
languages: Rust's `HashMap` (SipHash, as Kāra's `Map`), Go's built-in
map, Python's dict, and in C, which has no map, a 4096-slot
open-addressing table with linear probing and a multiplicative hash,
cleared per ask. The C table hashes far more cheaply than SipHash and
never grows, so its row measures a lighter map, not the same one. Every
implementation prints `30 passes over 4 arrays of 100000 values:
checksum 702335054`, under both a `KARAC_AUTO_PAR=0` build and a
default one.

BENCHTAB
