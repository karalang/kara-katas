# 2459. Sort Array by Moving Items to Empty Space

`nums` is a permutation of `0..n-1`. The element `0` is an
empty space and `1..n-1` are items. In one operation, move
any item into the empty space (swap it with `0`). The array
is sorted when the items are in ascending order and the
empty space is at the beginning or the end -- the only
sorted arrays are `[0, 1, ..., n-1]` and
`[1, 2, ..., n-1, 0]`. Return the minimum number of
operations. Constraints: `nums` contains each element from
`0` to `n-1` exactly once. The empty array is outside the
constraints; the arms answer `0` for it so the harnesses
can exercise it alongside `[0]`.

```
nums = [4,2,0,3,1]  ->  3
nums = [1,2,3,4,0]  ->  0
```

In the first, swapping the empty space successively with
`2`, `1`, and `4` gives `[4,0,2,3,1]`, `[4,1,2,3,0]`,
`[0,1,2,3,4]`, and no shorter sequence sorts it. The
second is already sorted, with the empty space at the end.

Fix one sorted target and read the permutation as "the
value at position `i` belongs at position `p[i]`": for
`[0, 1, ..., n-1]`, `p[i] = nums[i]`; for
`[1, 2, ..., n-1, 0]`, item `v` belongs at `v-1` and the
empty space at `n-1`, so `p[i] = nums[i] - 1 (mod n)`. The
misplaced positions split into cycles. A cycle of length
`m > 1` containing the empty space's target position costs
`m - 1` moves: each move puts the item that belongs in the
empty space home, and the last brings the empty space
itself home. A cycle not containing it costs `m + 1`: one
move to bring the empty space into the cycle, `m - 1` to
rotate the items home, one to take the empty space back
out -- and no sequence can do better, since every item in
the cycle must move at least once and the empty space must
enter and leave. Fixed points cost nothing. Price both
targets and take the cheaper.

Each arm is `fn sort_array(nums: Vec[i64]) -> i64` (the
solution arm as `Solution.sort_array`; the brute arm as
`sort_array_brute`).

## Approaches

| file | mechanism |
|---|---|
| `sort_array.kara` ★ | cycle decomposition against both targets: `m - 1` for the cycle containing the empty space's target, `m + 1` for each other cycle, minimum over the two targets. O(n) |
| `sort_array_solution.kara` | the Solution template's arm: simulate the greedy placement against each target, actually making the moves -- home the item that belongs in the empty space, or, when the empty space is home, move the first misplaced item into it to open its cycle -- and count them. O(n) moves per target |
| `sort_array_brute.kara` | the definition literally: BFS over the permutation state space (states as Lehmer-code ranks), every move swapping the empty space with one item, stopping at the first sorted state. Factorial, harness keeps n <= 6 |
| `differential.kara` | the three arms against a reverse-BFS oracle (BFS outward from both sorted arrays), seven more properties |

Probing notes: no language gap was hit. `Vec.swap(i, j)`
and `Vec.remove(idx)` (returning the removed element, used
to decode Lehmer codes in the harness, brute arm, and
oracle) work as written, as do `Vec.filled(n, false)` for
the visited flags, `nums.clone()` for the simulation's
working copy, iterating an array of two `Vec[i64]` targets
in the oracle, and comparing booleans with `==` in the
differential properties. The BFS queues are plain vectors
consumed through a head index rather than popped from the
front.

The three arms print the same 3 lines: the examples above
plus the other sorted target, `[0]`, the empty array, both
length-2 states, a single swap away, a 3-cycle, the empty
space one move from the end target, a disjoint pair of
swaps, the reversed length-4 and length-6 arrays, two
2-cycles, and a mixed case
(`3 0 0 0 0 0 1 2 1 1 3 3 3 1 6 3`); every permutation of
`0..n-1` for n in 0..6, decoded from Lehmer codes
(`big sweep: 874 permutations, 3315 moves in all, checksum
151055052`); and 2000 random cases from the LCG
(permutations of `0..n-1`, n in 1..6, Fisher-Yates from the
back) (`2000 random cases: 3189 moves in all, checksum
181056247`). Every checksum folds in the answer via
`(check * 131 + got) % 1000000007`. `sort_array.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
reverse-BFS oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the reverse-BFS oracle |
| P2 | `0` exactly on the two sorted arrays |
| P3 | the answer is between `0` and `2n` |
| P4 | reversing positions and complementing items (`v -> n - v`, empty space fixed) changes nothing -- it exchanges the two targets |
| P5 | one legal move changes the answer by at most one, and by exactly one when n is odd (both targets then have the same permutation parity; for even n they differ and the answer can stay put) |
| P6 | answer `1` exactly when one move sorts it (n >= 3; below that every state is sorted) |
| P7 | at least half the smaller misplaced count, rounded up -- one move fixes at most two positions against a fixed target |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 751815827,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random cases from the LCG
(permutations of `0..n-1`, n in 1..1000, Fisher-Yates from
the back). Every implementation prints `2000 random cases:
checksum 373878611`.

BENCHTAB

Measured by hand under the build lock (load average about
3.1 from sibling kata work; mins in parentheses), medians
of 15 runs after 3 warmup runs: Kāra 28.8 ms (min
26.6 ms), Rust 28.4 ms (min 27.6 ms; 27.4 ms with overflow
checks on), C 26.5 ms (min 25.8 ms; its array and visited
flags are fixed stack buffers where the others allocate a
vector per case), and Python 800 ms (min 780 ms, median of
5 after 1 warmup). The compiled implementations are
indistinguishable at this load: generation is inside the
timed region for every implementation, so these numbers
are as much about shuffling a million-element workload as
about the cycle walk itself. The Go mirror is written but
untested -- no Go toolchain on this machine.
