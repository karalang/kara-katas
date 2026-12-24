# 2361. Minimum Costs Using the Train Line

A train line has two routes, the regular route and the express
route, through the same `n + 1` stops labelled `0` to `n`. You
start on the regular route at stop `0`. The **1-indexed** arrays
`regular` and `express`, both of length `n`, give the cost of
riding from stop `i - 1` to stop `i` on each route, and
`expressCost` is the cost of transferring from the regular
route to the express route. Transferring back from express to
regular is free, staying on the express route costs nothing
extra, and `expressCost` is paid **every** time you board the
express route. Return a **1-indexed** array `costs` of length
`n` where `costs[i]` is the minimum cost to reach stop `i` from
stop `0`; a stop counts as reached from either route.

```
regular = [1,6,9,5], express = [5,2,3,10], expressCost = 8
    ->  [1,7,14,19]
regular = [11,5,13], express = [7,10,6], expressCost = 3
    ->  [10,15,24]
```

In the first, the cheapest way to stop 4 rides regular to stop
1 (1), boards the express route (8 + 2 to stop 2, then 3 to
stop 3), and leaves it for free for the last regular segment
(5): 19 in all, though other stops are reached more cheaply
other ways. In the second, the fee is paid twice: board at
stop 0 (3 + 7), ride regular to stop 2 (5), board again
(3 + 6): 24. Only two numbers matter at each stop -- the
cheapest arrival on each route -- because the next segment's
price depends only on which route you are on, not how you got
there:

```
next_reg = min(reg, exp) + regular[i]          // leaving express is free
next_exp = min(reg + expressCost, exp) + express[i]
answer   = min(next_reg, next_exp)
```

Constraints: `n == regular.length == express.length`,
`1 <= n <= 10^5`, and `1 <= regular[i], express[i],
expressCost <= 10^5`, so an answer fits easily in `i64` (at
most `10^5` segments of `10^5` plus a fee per segment).

Each arm is `fn minimum_costs(regular: Vec[i64], express:
Vec[i64], express_cost: i64) -> Vec[i64]` (the solution arm as
`Solution.minimum_costs`; the brute arm as
`minimum_costs_brute`). The empty line, outside the stated
constraints, returns the empty array in all three arms so they
agree on it too.

## Approaches

| file | mechanism |
|---|---|
| `minimum_costs.kara` ★ | two-state DP as an iterator `scan`: the state threaded through `regular.iter().zip(express.iter())` is the `(reg, exp)` pair above, starting at `(0, 1 << 60)`, emitting the cheaper state per stop. O(n) |
| `minimum_costs_solution.kara` | Dijkstra over the `(stop, route)` graph, nodes encoded `stop * 2 + route`: ride edges on each route, a boarding edge costing `express_cost`, a free leaving edge, all in a `PriorityQueue` of `(cost, node)`. O(n log n) |
| `minimum_costs_brute.kara` | recursion over the route choice for every segment, carrying the cost spent and whether you are on the express route, recording the cheapest arrival at each stop; no state is ever merged. 2^n leaves, harness keeps n <= 10 |
| `differential.kara` | the three arms against a route-mask oracle (every mask simulated literally, boarding fee paid on each regular-to-express switch), seven more properties |

Probing notes: the iterator idiom mostly works as hoped --
`zip` over the two `iter()`s, `.min()` on `i64`, the closure
capturing `express_cost`, `Vec.filled`, `Vec` equality in the
differential, and `PriorityQueue` as a min-heap on
`(cost, node)` tuples with `while let Some(...) = queue.pop()`
all behave. Two frictions, both documented rather than worked
around silently. First, `scan` exists but its signature is not
Rust's: the closure receives the state **by value** (here
destructured as `|(reg, exp), (r, e)|`) and must return
`Option[(new_state, item)]`; the Rust-style form that mutates
a `&mut` state and returns `Some(item)` is rejected
(`E0209` on the `*reg = ...` assignment, `E0200` expecting
`Option[((i64, i64), _)]`). Threading the pair by value, as
the star arm does, reads fine, but anyone porting Rust scan
code will trip on it. Second, `i64.MAX` exists as the obvious
infinity, but arithmetic is checked: `i64.MAX + 5` passes
`karac check` and then traps at run time with `integer
overflow`, and the recurrence adds a segment cost to the
express state before taking the `min`. So the arms use
`1 << 60` as infinity, with the headroom argued from the
constraints in the star arm's header; a saturating-add or an
`Option`-state formulation would avoid the magic number, at
some readability cost. The `show` helper's
`map(...).collect()` still needs its typed binding (no
turbofish), as in neighbouring katas.

The three arms print the same 3 lines: the examples above plus
a single segment where boarding is not worth it and where it
is, boarding for one middle segment, boarding twice around
cheap regular segments, all-equal segments, staying regular
despite a cheap express segment, boarding at stop 0 and
staying on, and the empty line (`1,7,14,19 | 10,15,24 | 5 |
4 | 1,3,4 | 3,4,7,8,11 | 3,6,9 | 2,4,6,8 | 2,3 | -`); every
case of length 1..5 with segment costs in `{1, 4}` on both
routes and a boarding fee of 1 or 3, enumerated by decoding
the case number in base 2 (`big sweep: 2728 cases, 78494 in
all, checksum 429384523`); and 2000 random cases from the LCG
(length 1..10, segment costs and fee 1..10, regular and
express drawn per segment) (`2000 random cases: 210151 in all,
checksum 359373781`). Every checksum folds in each answer via
`(check * 131 + got) % 1000000007`. `minimum_costs.py` mirrors
the star arm (as a plain loop over `zip`, the same recurrence)
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
route-mask oracle. 1500 random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the route-mask oracle |
| P2 | one answer per stop, and each stop costs at least the previous answer plus the cheaper segment into it |
| P3 | never dearer than staying regular all the way, nor than boarding at stop 0 and staying on the express route |
| P4 | a dearer boarding fee never helps, and a fee no saving can repay leaves the all-regular prefix sums |
| P5 | a free boarding fee (outside the constraints) makes every segment independent: prefix sums of the cheaper segment |
| P6 | scaling every segment cost and the fee by 3 scales every answer by 3 |
| P7 | the first answer is `min(regular[0], expressCost + express[0])` |
| P8 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 939294887,
18000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the star arm on 20000 random cases from the LCG
(length 1..100, segment costs and boarding fee 1..100), folding
every answer into the checksum so the whole output vector is
forced. Every implementation prints `20000 random cases:
checksum 549218802`.

BENCHTAB

Measured by hand under the build lock (load average about
2.9-3.4 from sibling kata work; mins in parentheses), medians
of 15 runs after warmup: Kara 19.4 ms (min 18.8 ms), Rust
30.6 ms (min 29.7 ms; 30.6 ms with overflow checks on), C
13.3 ms (min 13.1 ms; its cases and answers live in fixed
stack arrays where the others allocate vectors per case), and
Python 1684 ms (min 1289 ms, median of 5). The Go mirror is
written but untested -- no Go toolchain on this machine.
