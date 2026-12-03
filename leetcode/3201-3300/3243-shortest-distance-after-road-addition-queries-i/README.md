# 3243. Shortest Distance After Road Addition Queries I

You are given an integer `n` and a 2D integer array `queries`. There
are `n` cities numbered from `0` to `n - 1`. Initially, there is a
**unidirectional** road from city `i` to city `i + 1` for all `0 <= i
< n - 1`. `queries[i] = [u_i, v_i]` represents the addition of a new
**unidirectional** road from city `u_i` to city `v_i`. After each
query, you need to find the **length** of the **shortest path** from
city `0` to city `n - 1`. Return an array `answer` where for each `i`
in the range `[0, queries.length - 1]`, `answer[i]` is the length of
the shortest path from city `0` to city `n - 1` after processing the
**first** `i + 1` queries.

```
n = 5, queries = [[2, 4], [0, 2], [0, 4]]  ->  [3, 2, 1]
n = 4, queries = [[0, 3], [0, 2]]          ->  [1, 1]
```

**Constraints:** `3 <= n <= 500`, `1 <= queries.length <= 500`,
`queries[i].length == 2`, `0 <= queries[i][0] < queries[i][1] < n`,
`1 < queries[i][1] - queries[i][0]`, there are no repeated roads among
the queries.

## Approaches

Every road runs from a city to a later one, so the cities in index
order are a topological order and every road is one unit long.

| file | mechanism |
|---|---|
| `roads.kara` ★ | after each query, a breadth-first search from city 0 over the roads so far, a queue kept as a `Vec` and a head index. O(q (n + q)) |
| `roads_relax.kara` | the distances kept between queries; a road `u -> v` that improves `v` sends one sweep over the cities after `v`, each taking the best over the roads into it. O(q (n + q)) |
| `roads_dp.kara` | the distances worked out afresh after each query, city by city in index order, each the least over the roads into it. O(q (n + q)) |
| `roads_dijkstra.kara` | Dijkstra's algorithm after each query, a max-first `PriorityQueue` keyed by the negated distance, stale entries skipped. O(q (n + q) log n) |
| `roads_solution.kara` | a Rust solution as LeetCode's Rust users write it: `usize` cities, a `VecDeque` breadth-first search that stops at city `n - 1`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's two examples and two more
(three cities and the one road that skips, and roads that each save
one step), one line each; 500 cities and 500 roads, the constraints'
most (roads of length 2 to 4, roads of any length, and 166 roads of
length 3 chained end to start), each folded to its last distance and a
checksum; then 3000 random cases of 3 to 40 cities and 1 to 40 roads,
of length up to 2 to 10, folded into a checksum. `roads.py` mirrors the
★ arm, and its output is byte-identical.

```
[3, 2, 1]
[1, 1]
[1]
[6, 5, 4, 4]
(186, 997830558) (3, 905448644) (167, 67301006)
3000 random cases: last-distance sum 25887, checksum 515016580
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: after each query every route from city 0 to city `n -
1` over the roads so far is walked out in turn, and the answer is the
fewest roads on any of them. It draws 2000 random cases of 3 to 10
cities and 1 to 8 distinct roads of length 2 to 5, all before any arm
answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | no answer longer than the one before it |
| P3 | every answer at most `n - 1`, and at least `n - 1` over the longest road so far, rounded up |
| P4 | the roads given in reverse order: the same last answer |
| P5 | the first answer is `n - 1` less what the first road skips |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, distance sum 18626: checksum
72317082, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each road counted twice | P1 2000, P3 1312, P5 2000, P6 2000 |
| M2 | ★: city 0 put one road from itself | P1 2000, P5 2000, P6 2000 |
| M3 | relax: the last city never swept | P1 1332, P4 325, P5 1187, P6 1332 |
| M4 | relax: a road saving one step ignored | P1 1235, P4 463, P5 917, P6 1235 |
| M5 | dp: the longest route taken | P1 2000, P5 2000, P6 2000 |
| M6 | dp: a new road stored at its start | P1 1939, P3 55, P5 1795, P6 1939 |
| M7 | dijkstra: a new road starting a city late | P1 2000, P5 2000, P6 2000 |
| M8 | dijkstra: the city relaxed from pushed in place of the one reached | P1 1628, P3 1628, P5 1628, P6 1628 |
| M9 | solution: no road out of city 0 to start with | P1 1236, P2 539, P3 1191, P5 1191, P6 1236 |
| M10 | solution: the queue used as a stack | P1 305, P2 164, P4 81, P6 305 |

One mutant of the first draft was replaced because it crashed rather
than answered: stopping the solution's search at city `n - 2` let city
`n - 1`, when a new road reached it first, be popped and its road list
read, and that list does not exist, `g` holding `n - 1` lists.

## Benchmarks

The bench runs the ★ arm on 100 cases of 500 cities and 500 roads, the
constraints' most, each road of length 2 to 40, all drawn before any is
answered, in all five languages. Every implementation prints `100 cases
of 500 cities and 500 roads: last-distance sum 2430, checksum
694695546`.

BENCHTAB

## Verification

All five arms print the same output as `roads.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three of the four arms of my own checked clean as written: a `Vec` of
growing road lists built by a `map` with an `if` expression, a sweep
`for w in v + 1..n` nested over each city's incoming roads,
`.map(..).min().unwrap()` over a city's incoming roads, and a `Set[(i64,
i64)]` in the harness to keep the roads distinct. The Dijkstra arm was
not: I wrote Rust's `BinaryHeap[(i64, i64)]` and `BinaryHeap.new()`,
which `karac check` refused with E0100 and E0104, naming Kāra's
`PriorityQueue`, which pops the smallest first. `karac fix` rewrote both
to `PriorityQueue[(i64, i64)]` and `PriorityQueue.max_first()`, keeping
the largest-first order the negated keys rely on.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 27 fixes; a second run found nothing left. `use
std::collections::VecDeque;` was replaced by `struct Solution {}`;
`Vec<..>` became `Vec[..]`; `let n = n as usize` became `n as i64` and
the `as usize` on the road ends were dropped; `vec![vec![]; n - 1]` and
`vec![-1; n]` became `Vec.filled`s; `Vec::with_capacity` and
`VecDeque::new` became `Vec.with_capacity` and `VecDeque.new`; `for q in
&queries` became `for q in ref queries` and `for &y in &g[x]` became
`for y in ref g[x]`; and in the glue `&Vec<Vec<i64>>` became `ref
Vec[Vec[i64]]`, `|&v|` lost its `&` and `Solution::` became `Solution.`.
`while let Some(x) = queue.pop_front()`, the early `break` at city `n -
1` and the glue's `.into_iter().map(|d| d as i64)` passed as written.
