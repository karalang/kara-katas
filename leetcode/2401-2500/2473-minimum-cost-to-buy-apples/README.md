# 2473. Minimum Cost to Buy Apples

There are `n` cities numbered `1` to `n` and bidirectional
roads `[a, b, cost]`. City `i` sells an apple for
`appleCost[i]`. Starting from a city, travel to any city,
buy exactly one apple there, and return to the start; the
roads on the way back cost `k` times their usual price.
Return `answer[i]`, the minimum total cost starting from
city `i`, for every `i`. Constraints: `2 <= n <= 1000`,
`1 <= roads.length <= 2000`, `1 <= a, b <= n`, `a != b`,
`1 <= cost <= 10^5`, `appleCost.length == n`,
`1 <= appleCost[i] <= 10^5`, `1 <= k <= 100`, no repeated
edges.

```
n = 4, roads = [[1,2,4],[2,3,2],[2,4,5],[3,4,1],[1,3,4]],
appleCost = [56,42,102,301], k = 2  ->  [54,42,48,51]
n = 3, roads = [[1,2,5],[2,3,1],[3,1,2]],
appleCost = [2,3,1], k = 3          ->  [2,3,1]
```

Buying at city `j` from start `i` costs
`appleCost[j] + (k + 1) * dist(i, j)`: the road prices
once on the way out and `k` times on the way back, and
the cheapest round trip reuses a shortest path in both
directions, so the whole problem is that formula
minimised over `j`. In the first example everyone buys at
city 2 (42): city 1 pays `42 + 3 * 4 = 54`, city 3 pays
`42 + 3 * 2 = 48`, and city 4, three away via city 3,
pays `42 + 3 * 3 = 51`. In the second, apples are so
cheap at home that travelling never pays. Buying at home
is always an option, so `answer[i] <= appleCost[i]`, and
a city with no roads to anywhere cheaper -- disconnected
cities included, though the constraints' road count does
not promise connectivity -- keeps its own price. Answers
need 64 bits: `(k + 1) * dist` alone reaches about
`101 * 999 * 10^5`, past `i32`. One city with no roads,
outside the stated constraints, answers its own price in
all arms so the harnesses can exercise it.

The star arm never runs a search per start. The formula
is a shortest-path label in disguise: seed every city at
its own apple price, price each road at `(k + 1)` times
its cost, and one multi-source Dijkstra settles every
city at the cheapest apple reachable from it, itself
included. The solution arm is the template's per-start
Dijkstra, and the brute arm tabulates all-pairs distances
and prices the formula literally.

Each arm is `fn min_cost(n: i64, roads: Vec[Vec[i64]],
apple_cost: Vec[i64], k: i64) -> Vec[i64]` (the solution
arm as `Solution.min_cost`; the brute arm as
`min_cost_brute`).

## Approaches

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | one multi-source Dijkstra: every city seeded in a `PriorityQueue` at its apple price, roads relaxed at `(k + 1)` times their cost; the settled label is the answer. O((n + m) log n) |
| `min_cost_solution.kara` | the Solution template's arm: a Dijkstra over road costs from each start in turn, pricing `apple_cost[u] + (k + 1) * dist[u]` at every settled city. O(n (n + m) log n) |
| `min_cost_brute.kara` | Floyd-Warshall all-pairs distances (flat table, unreachable pairs at a sentinel), then each answer is a scan of `apple_cost[j] + (k + 1) * dist[i][j]` over every `j`. O(n^3), harness keeps n <= 150 |
| `differential.kara` | the three arms against a Bellman-Ford oracle (relax every road both ways at `(k + 1)` times its cost, n rounds), seven more properties |

Probing notes: no gaps found. Everything idiomatic works
as written: a smallest-first `PriorityQueue[(i64, i64)]`
of `(label, city)` with stale entries skipped by comparing
against the settled label, `Vec.filled(n, Vec.new())` for
the adjacency lists (each slot its own vector),
`apple_cost.clone()` for the seeded labels, nested
`Vec[Vec[i64]]` literals passed straight where one is
expected, a tuple return for the harness's random case,
and `break` out of the differential's vector comparison.
The solution arm marks unreached cities with a `-1`
distance rather than an infinity sentinel, since road
costs are positive and `-1` can never be a real distance.
No silent workaround was needed anywhere.

The three arms print the same 3 lines: the examples above
plus travelling to a cheap apple, a disconnected city, a
lone city, a `k` so large travel never pays, a chain to
one cheap apple, a maximum-cost road beside a maximum
apple price, equal apples on a triangle, and an indirect
road beating a direct one
(`54 42 48 51 2 3 1 21 1 5 6 7 7 10 1 7 5 3 1 100000 1 5 5 5 5 1 3`);
a big line of 150 cities in a chain (road costs cycling
1..9) with a cost-3 shortcut seven cities ahead, apple
prices `(37i mod 1000) + 1` and `k = 10`
(`big n=150 chain+shortcuts: sum 15709, first 1, last 121, checksum 573130802`);
and 2000 random cases from the LCG (2..8 cities, up to
2n road attempts with self-loops skipped and repeats
allowed, road costs 1..20, apple prices 1..50, `k` 1..5,
so some cities are disconnected and travelling sometimes
wins) (`2000 random cases: 239691 total cost, checksum
608518395`). Every checksum folds in each answer via
`(check * 131 + got) % 1000000007`. `min_cost.py` mirrors
the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
Bellman-Ford oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the Bellman-Ford oracle |
| P2 | every answer is at most the home apple price and at least the cheapest apple anywhere |
| P3 | reversing the road list and flipping every road's endpoints changes nothing |
| P4 | relabelling city `i` as `n + 1 - i` reverses the answers |
| P5 | tripling every apple price and road cost triples every answer |
| P6 | a larger `k` never lowers any answer |
| P7 | adding a road priced far beyond any apple present changes nothing |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 273201863,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 300 random cases from the LCG
at the constraint limits: 1000 cities and 2000 road
attempts each (self-loops skipped, repeats allowed), road
costs and apple prices 1..32768, `k` 1..100. Every
implementation prints `300 random cases: checksum
350737174`.

BENCHTAB

Measured by hand under the build lock (load average about
2.9 from sibling kata work; mins in parentheses), medians
of 5 runs after warmup: Kara 106.6 ms (min 104.0 ms),
Rust 107.2 ms (min 106.1 ms; 116.8 ms with overflow
checks on), C 59.5 ms (min 58.3 ms; its arrays are fixed
buffers where the others allocate a vector per case, and
its heap is written out by hand), and Python 1549 ms
(median of 3 runs, min 1548 ms). Generation is inside the
timed region for every implementation, so these numbers
are as much about building 300 thousand-city workloads --
600k road attempts and 300k apple prices -- as about the
Dijkstra itself. The Go mirror is written but untested --
no Go toolchain on this machine.
