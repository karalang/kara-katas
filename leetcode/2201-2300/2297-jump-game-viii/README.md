# 2297. Jump Game VIII

Given a 0-indexed integer array `nums` of length `n`, start at
index 0. You can jump from index `i` to index `j` where `i < j` if:

- `nums[i] <= nums[j]` and `nums[k] < nums[i]` for every `k` with
  `i < k < j`, or
- `nums[i] > nums[j]` and `nums[k] >= nums[i]` for every `k` with
  `i < k < j`.

Given also `costs` of length `n`, where `costs[i]` is the cost of
jumping **to** index `i`, return the minimum cost to reach index
`n - 1`.

```
nums = [3,2,4,4,1], costs = [3,7,6,4,2]  ->  8
nums = [0,1,2],     costs = [1,1,1]      ->  2
```

**Constraints:** `1 <= n <= 10^5`; `0 <= nums[i], costs[i] <= 10^5`.
The answer can reach about `10^10`, so it needs a 64-bit integer.
`costs[0]` is never paid (you start there), a single index answers
0, and adjacent jumps are always legal (there is nothing between),
so the destination is always reachable.

Each arm is `fn min_cost(nums: Vec[i64], costs: Vec[i64]) -> i64`
(the solution arm as `Solution.min_cost`; the brute arm as
`min_cost_brute`). The whole problem is that each index has at most
two outgoing jumps. An ascending jump from `i` must land on the
first index to the right whose value is at least `nums[i]`: any
farther landing would have that index in between, and it is not
below `nums[i]`. A descending jump must land on the first index
whose value is below `nums[i]`, by the mirror argument. Note the
comparison in the middle is against `nums[i]`, not `nums[j]`, and
equal values belong to the ascending side: from a 4 you can jump
over smaller values onto the next 4-or-more, but never over a 4
onto something smaller.

## Approaches

| file | mechanism |
|---|---|
| `jump_game_viii.kara` ★ | monotonic stacks build the graph, Dijkstra runs it: one right-to-left pass with a stack popped while its top is below `nums[i]` (leaving the next greater-or-equal) and one popped while its top is at least `nums[i]` (leaving the next smaller), then a `PriorityQueue` of `(dist, index)` with edge `i -> j` costing `costs[j]`, stopping when `n - 1` leaves the queue. O(n log n) |
| `jump_game_viii_solution.kara` | the Solution template's arm: one left-to-right DP pass where two stacks do the relaxation -- `i` pops every `p` with `nums[p] <= nums[i]` off the decreasing max stack and every `p` with `nums[p] > nums[i]` off the increasing min stack, and exactly those `p` can jump to `i`, so each pop relaxes `dp[i]` with `dp[p] + costs[i]`. O(n) |
| `jump_game_viii_brute.kara` | check every pair `(i, j)` against the jump condition literally, scanning every index between them, and relax `dp[j]` in index order. O(n^3) as written, no stack insight |
| `differential.kara` | the three arms against a literal Bellman-Ford oracle over all pairs, eight more properties |

No language gap shaped these arms: `PriorityQueue` of `(i64, i64)`
tuples pops smallest-first as written, `Vec.filled`, `Vec` pop
returning an `Option`, `clone`, and index assignment all work, and
a helper that only reads a `Vec` parameter (the brute arm's
`can_jump`) can be called with the same vector repeatedly. The one
piece of care is the infinity sentinel: `10^14` sits far above the
largest possible answer (`10^10`) and far below `i64` overflow, so
relaxing from an unreached index could never wrap -- in fact every
index is reached, by adjacent jumps if nothing else.

The star and solution arms print the same 3 lines: the examples
above plus `([5], [9])`, `([2,1], [5,7])`, `([3,4,2], [0,100,5])`
(a descending jump over a larger value), `([3,2,4], [0,100,5])`
(an ascending jump over a smaller one), `([4,4,4], [0,10,3])`
(equal values block the long jump, so it steps) and
`([1,3,2,4], [0,5,1,6])` (`8 2 0 7 5 5 13 11`); a big case at
`n = 100000` with values and costs up to 100000 from the LCG
(`big n=100000: 2872054`); and 2000 random cases from the LCG
(`n` in 1..12, values in 0..5 so ties are common, costs in 0..20)
(`2000 random cases: checksum 513361512`). The seed is reset
before the random line so the brute arm, which cannot take the big
case at O(n^3), prints the same first and last lines.
`jump_game_viii.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a literal
oracle (Bellman-Ford: `n` rounds over every pair, each pair checked
by scanning everything between them -- no index-order DP and no
stacks, so it shares no mechanism with any arm). 1500 random cases
from the LCG, `n` in 1..12, values in 0..5, costs in 0..20.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between 0 and the step-by-step walk |
| P3 | a legal direct jump `0 -> n - 1` caps the answer at its cost |
| P4 | tripling every cost triples the answer |
| P5 | changing `costs[0]` changes nothing |
| P6 | all-zero costs answer 0 |
| P7 | a single index answers 0 |
| P8 | raising `costs[n - 1]` by 10 raises the answer by exactly 10 |
| P9 | the arms agree |

All 16,572 checks pass: `1500 cases: checksum 247352933, 16572
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 500 random cases from the LCG
(`n = 2000`, values and costs in 0..999, interleaved draws).
Every implementation prints `500 random cases: checksum 690028051`.

BENCHTAB

Measured by hand under the build lock (load average about 4.1-4.6,
so these are inflated), medians of 15 runs: Kāra 194.3 ms, Rust
194.8 ms (190.0 ms with overflow checks on), C 200.7 ms (its stacks
and heap are fixed arrays where the others allocate per case), and
Python 3.99 s (median of 5). The Go mirror is written but untested
-- no Go toolchain on this machine.
