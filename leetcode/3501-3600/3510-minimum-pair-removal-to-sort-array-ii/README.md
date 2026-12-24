# 3510. Minimum Pair Removal to Sort Array II

You are given an array `nums`. You can
repeatedly perform the following operation
while the array is not non-decreasing:

- select the adjacent pair with the minimum
  sum in `nums`; if multiple such pairs
  exist, choose the leftmost one;
- replace the pair with its sum.

Return the **minimum** number of operations
needed to make the array non-decreasing.

```
nums = [5,2,3,1] -> 2
nums = [1,2,2]   -> 0
```

**Constraints:** `1 <= n == nums.length <=
10^5`; `-10^9 <= nums[i] <= 10^9`; merged
block sums need `i64` (a block can sum to
`n * 10^9` in magnitude). Each arm is
`fn minimum_pair_removal(nums: ref Vec[i64])
-> i64` (the solution arm as
`Solution.minimum_pair_removal`; the brute
arm as `minimum_pair_removal_brute`),
keeping LeetCode's own method name
(`minimumPairRemoval`) for the question. The
arms also handle the out-of-constraint empty
array (answer 0).

## Approaches

There is no choice to optimize: the process
is forced, and "minimum" in the title is
just the count of forced steps. The whole
problem is simulating it fast at
`n = 10^5` -- finding the minimum-sum
adjacent pair (leftmost on a tie) after
every merge, and knowing when the array has
become non-decreasing. Two observations
make that cheap. First, a merge only
disturbs the pairs touching it: the pair
before it, the merged pair itself, and the
pair after it. Second, sortedness can be
tracked incrementally as a descent count --
the number of live adjacent pairs with
`left > right` -- adjusted for exactly
those touching pairs, so the simulation
stops the moment the count reaches zero
without ever rescanning. Live elements keep
their original indices, threaded in order
by `prev`/`next` arrays, so index order is
sequence order and a `(sum, left index)`
key breaks sum ties to the leftmost pair
for free. The three arms differ in how they
find the next pair: the brute arm does not
use either observation.

| file | mechanism |
|---|---|
| `minimum_pair_removal.kara` ★ | a smallest-first `PriorityQueue` of `(sum, left index)` tuples over `prev`/`next`/`alive` linked-list arrays, plus a descent count; pair entries are pushed when a pair forms and never deleted, so a popped entry is validated lazily (left alive, right neighbour present, stored sum still the pair's current sum) and stale entries are skipped; O((n + ops) log n) time, O(n) space |
| `minimum_pair_removal_solution.kara` | the Solution template's arm: a `SortedSet` of `(sum, left index)` tuples holding exactly the live adjacent pairs over the same linked list and descent count; `pop_first()` takes the minimum pair, the two neighbouring pairs are deleted with `remove(...)` before the merge and the pairs it creates are inserted, so nothing stale ever accumulates; O((n + ops) log n) time, O(n) space |
| `minimum_pair_removal_brute.kara` | the statement literally: a plain vector, rescanned for sortedness and for the minimum-sum pair (strict `<` keeps the leftmost minimum) before every step, then spliced -- add into the left slot, `remove` the right slot, shifting the tail; no heap, no linked list, no descent bookkeeping; O(n^2) time, O(n) space |
| `differential.kara` | the three arms against an independent oracle (the forced process on a plain vector, choosing the pair by a right-to-left scan with `<=` -- opposite scan direction and tie handling from the brute arm, no heap, set, linked list or descent count), thirteen more properties |

Idiomatic probing notes. The tuple priority
queue works exactly as written:
`PriorityQueue[(i64, i64)]` with
`PriorityQueue.new()`, `heap.push((sum,
left))` and `let (sum, left) =
heap.pop().unwrap()` type-check and run,
and pops are lexicographic -- `(3, 1)` pops
before `(3, 9)` before `(5, 2)` -- so the
leftmost tie-break needs no extra key
machinery; no gap there. The gaps found
were in the `SortedSet` spelling: the
natural `s.first()` is rejected with
``error[E0236]: no method 'first' on type
'SortedSet': Kāra's is `min()`
(library/collections.md)``, and `s.delete(x)`
is rejected with ``error[E0236]: no method
'delete' on type 'SortedSet'`` -- the
solution arm therefore uses the spellings
that exist, `pop_first()` for the minimum
pair and `remove(...)` for the neighbouring
pairs, as written above; no silent
workaround is hidden anywhere else.
(`min()` itself returns a borrow:
mutating the set while holding it is
``error[E0516]: cannot mutably borrow `s`
while `m` still holds a borrow of it``,
which `pop_first()` sidesteps by handing
over an owned tuple.) Everything else
probed worked as written:
`Vec.filled(n, true)` for the alive flags,
`(0..n).map(|i| i - 1).collect()` for the
link arrays, `continue` for skipping stale
heap entries, `a.remove(best + 1)` for the
brute splice, `sorted.sort()` for the
sorted-copy property, and elementwise
`map(|x| *x * 3)` for the scaling property.

All three arms print the same 3 lines: the
two examples above plus `[1]`, `[2,1]`,
`[1,2]`, `[2,2]`, `[3,2,1]`, `[-1,-2,-3]`,
`[-3,-2,-1]`, `[1,3,2,2]`, `[10,-10,10,-10]`,
`[10^9,10^9]`, `[10^9,-10^9,10^9]`,
`[-10^9,10^9,-10^9]` and `[4,3,2,1]`, in
order (`2 0 0 1 0 0 1 2 0 2 2 0 1 2 2`); a
big case, 60 values in `-10^9..=10^9` from
the LCG (seed 1234567; each value combining
two LCG outputs), which answers `big case:
checksum 58` (58 of a possible 59 merges);
and 1000 random cases from the LCG (seed
3510: length in `1..=9` drawn first, then
values in `-10..=10`) (`1000 random cases:
checksum 791616180`). Small `n` in both
lines keeps the brute arm's quadratic
scan-and-splice feasible on the identical
generation. The checksums fold in each
answer as `check = (check * 131 + got %
1000000007) % 1000000007`.
`minimum_pair_removal.py` mirrors the ★ arm
(`heapq` min-heap of `(sum, left)` pairs)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle: the forced
process simulated on a plain vector, but
choosing each pair by a right-to-left scan
with `<=`, so the leftmost minimum is the
last one the scan settles on -- the opposite
scan direction and tie handling from the
brute arm, and no heap, set, linked list or
descent count anywhere. 1000 random cases
from the LCG (seed 3510, the same generation
as the harness: length in `1..=9`, values in
`-10..=10`).

| | property |
|---|---|
| P1 | the three arms equal the right-to-left-scan oracle |
| P2 | bounds: between 0 and `n - 1` operations |
| P3 | 0 operations exactly when already non-decreasing |
| P4 | scaling every value by 3 leaves the count unchanged |
| P5 | appending `10^9` leaves the count unchanged (its pair sum dwarfs every internal one, so it is never chosen) |
| P6 | the same values sorted ascending need 0 operations |
| P7 | one element needs 0 operations; no elements need 0 |
| P8 | two elements: 1 operation exactly when they descend |
| P9 | one forced step first, then the oracle, costs one less |
| P10 | the final array is non-decreasing, one element per operation fewer, same total sum |
| P11 | a strictly increasing array needs 0 operations |
| P12 | a constant array (all `-7`) needs 0 operations |
| P13 | `-1, -2, ..., -n` merges all the way down: `n - 1` operations |
| P14 | the arms agree |

All 18,000 checks pass: `1000 cases: checksum
791616180, 18000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 5 random cases
of 100000 values in `-10^9..=10^9` from the
LCG (seed 3510; each value combining two
LCG outputs), folding every answer into the
checksum. Random signed values at this size
merge essentially all the way down to one
element -- 99998 to 99999 merges per case --
so the workload is about 500000 merges with
their heap pushes, pops and stale-entry
skips. Every implementation prints `5 random
cases: checksum 233526832`; that sink was
verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for
every implementation; per case it draws
100000 values and then runs about 100000
merges over them, so the merges dominate.
The Go mirror is written but untested -- no
Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.6--3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 115 ms, Rust 138 ms (141 ms overflow-checks), C 158 ms, Python 3.12 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
