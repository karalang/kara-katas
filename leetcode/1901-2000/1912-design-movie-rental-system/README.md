# 1912. Design Movie Rental System

A movie renting company has `n` shops. Each shop holds at most one copy
of a movie, given as `entries[i] = [shop, movie, price]`: shop `shop`
has a copy of `movie` at rental price `price`. Implement the
`MovieRentingSystem` class:

- `MovieRentingSystem(n, entries)` builds the system from the `n` shops
  and their copies.
- `search(movie)` returns the shops that have an unrented copy of
  `movie`, at most five of them, cheapest first and the smaller shop
  first on a tie of price.
- `rent(shop, movie)` rents out the unrented copy of `movie` from
  `shop`.
- `drop(shop, movie)` brings back the rented copy of `movie` to `shop`.
- `report()` returns the rented copies as `[shop, movie]`, at most five
  of them, cheapest first, then the smaller shop, then the smaller
  movie.

```
MovieRentingSystem(3, [[0,1,5],[0,2,6],[0,3,7],[1,1,4],[1,2,7],[2,1,5]])
search(1), rent(0, 1), rent(1, 2), report(), drop(1, 2), search(2)
->  [1,0,2], [[0,1],[1,2]], [0,1]
```

**Constraints:** `1 <= n <= 3 * 10^5`, `1 <= entries.length <= 10^5`, `0
<= shop < n`, `1 <= movie, price <= 10^4`, each shop holds at most one
copy of a movie, at most `10^5` calls to `search`, `rent`, `drop` and
`report` in all, and `rent` and `drop` only ever name a copy that can be
rented or dropped.

Each arm is a `struct MovieRentingSystem` with `fn new(n: i64, entries:
Vec[Vec[i64]]) -> MovieRentingSystem`, `fn search(ref self, movie: i64)
-> Vec[i64]`, `fn rent(mut ref self, shop: i64, movie: i64)`, `fn
drop(mut ref self, shop: i64, movie: i64)` and `fn report(ref self) ->
Vec[Vec[i64]]`; the heap arm's `search` and `report` take `mut ref
self`.

## Approaches

| file | mechanism |
|---|---|
| `movie_renting_system.kara` ★ | each movie's copies in stock in a `SortedSet` of (price, shop), the copies out in one `SortedSet` of (price, shop, movie), and each copy's price in a `Map`; a search or a report takes the first five. O(log n) a rent or a drop |
| `movie_renting_system_walk.kara` | each movie's copies and every copy sorted once, and a `Set` of the copies out; a search or a report walks from the cheapest, passing the copies it cannot take, until it has five. O(1) a rent or a drop, O(n) a search or a report |
| `movie_renting_system_heap.kara` | `PriorityQueue`s of the copies in stock and of the copies out, a `Set` of the copies out; a search or a report pops until it has five live copies, throwing away the stale ones and the repeats, and pushes the five back. O(log n) a rent or a drop, amortized |
| `movie_renting_system_vec.kara` | each movie's copies in stock and the copies out in lists kept sorted, each place found by `partition_point`. O(n) a rent or a drop, O(1) a search or a report |
| `movie_renting_system_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ sets as `BTreeSet`s, the prices in a `HashMap`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

The harness drives each arm through a list of calls, `[0, movie]` a
search, `[1, shop, movie]` a rent, `[2, shop, movie]` a drop and `[3]` a
report, and prints the answers of the searches and reports in order,
each report's pairs flattened. Every arm prints the same 4 lines:
LeetCode's example (`[[1, 0, 2], [0, 1, 1, 2], [0, 1]]`); the edges, a
movie no shop holds and a report with nothing out, a movie at four shops
with two tied on price, three copies out with two tied on price and the
cheapest brought back, every copy of a movie out, a movie at seven shops
of which five are shown, and one shop's two movies tied on price,
reported by movie (`[[], [], [1, 3, 0, 2], [1, 7, 0, 8, 1, 8], [0, 8, 1,
8], [1, 3, 0, 2], [], [3, 1, 5, 6, 4], [0, 7, 2, 7, 5, 10, 5, 11]]`);
the constraints' most, 3 * 10^5 shops, 10^5 copies of 100 movies priced
up to 10^4, and 10^5 calls, two in five a search, one a report and the
rest a copy rented or brought back (`the most: 59776 answers, 39412 of
five, checksum 768845420`); and 3000 random cases of 1 to 4 shops,
movies 1 to 3 priced from 1 to 5, and 1 to 20 calls (`3000 random cases:
8889 empty answers, checksum 875791699`). `movie_renting_system.py`
mirrors the ★ arm, each sorted set a list kept in order with `bisect`,
and its output is byte-identical; a Python model that keeps the copies
as given and sorts the ones a search or a report may take agrees with it
on 20,000 more random cases. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm checks clean as first written. The harness
takes one fix, from an error: `p.iter().copied()` to
`p.iter().cloned()`, as Kāra's iterators have no `copied` (`E0236`). The
Rust solution takes 67 fixes by `karac fix`'s count, and its diff is:
`use std::collections::{BTreeSet, HashMap};` deleted; `HashMap<..>` to
`Map[..]`, `BTreeSet<..>` to `SortedSet[..]` and `Vec<..>` to `Vec[..]`,
`HashMap::new()` to `Map.new()` and `BTreeSet::new()` to
`SortedSet.new()`; `entry(movie).or_default()` to
`entry(movie).or_insert(SortedSet.new())`; `&self` to `self` and `&mut
self` to `mut ref self`; every `&` on an argument, an index key and a
closure's pattern dropped (`get(&movie)` to `get(movie)`,
`self.prices[&(shop, movie)]` to `self.prices[(shop, movie)]`, `|&(_,
shop)|` to `|(_, shop)|`); `vec![]` to `Vec.new()` and `vec![shop,
movie]` to `[shop, movie]`; and in the harness, the same spellings and
`MovieRentingSystem::new` to `MovieRentingSystem.new`. The solution
takes `i32`s, so its harness narrows the calls and widens the answers.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the copies kept as they were given, each with whether it is
out, and a search or a report picking the cheapest copy it may take,
then the next, up to five times. It runs 2000 random cases of 1 to 6
shops, movies 1 to 3 priced from 1 to 4, so that prices tie often, and 1
to 30 calls drawn as the harness draws them. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the entries given in reverse order give the same answers |
| P3 | every price raised by the same amount gives the same answers |
| P4 | each answer holds as many shops or pairs as it can, up to five, none twice, the copies in stock and out counted as the calls go |
| P5 | a search or a report changes nothing: with each made twice running, each answer comes twice |
| P6 | the ★ arm's answers |

It takes three fixes, from errors: the literal reading's `let (e, b) =
(entries[k], entries[best]);` to `(ref entries[k], ref entries[best])`,
and P4's `let answer = got[at];` to `ref got[at]`, as an element of a
`Vec` of `Vec`s is borrowed, not moved out (`E0515`,
`E_INDEX_MOVE_NON_COPY`). All 60,000 checks pass on every arm: `2000
cases: checksum 348946558, 60000 checks over 5 arms: 0 failures`, under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The first M7
tried, the vec arm's dropped copy put at the end of its movie's list,
left the list out of order, so a later rent's binary search found no
place for its copy and the run stopped with an index out of bounds, a
crash; it was replaced by the edit below.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a search showing six copies | P1 41, P4 41, P5 164, P6 164 |
| M2 | ★: a rented copy filed by shop before price | P1 1503, P3 1569, P4 1022, P5 6012, P6 6012 |
| M3 | walk: a copy looked up as out by movie and shop the wrong way round | P1 1274, P4 1252, P5 1274, P6 1274 |
| M4 | walk: the copies never sorted, so a report walks them as given | P1 759, P2 1013, P5 759, P6 759 |
| M5 | heap: a copy put back in stock more than once shown more than once | P1 653, P4 653, P5 653, P6 653 |
| M6 | heap: a report's copies not pushed back, so later reports lose them | P1 1069, P4 1067, P5 1501, P6 1069 |
| M7 | vec: a search showing the five dearest copies, not the cheapest | P1 41, P5 41, P6 41 |
| M8 | vec: a report showing four copies | P1 177, P4 177, P5 177, P6 177 |
| M9 | solution: a search passing the cheapest copy | P1 1643, P4 1637, P5 1643, P6 1643 |
| M10 | solution: a rented copy filed by movie before shop | P1 1516, P4 893, P5 1516, P6 1516 |

## Benchmarks

The bench builds four workloads once, each 10^5 copies of 100 movies at
3 * 10^5 shops priced up to 10^4 and 10^5 calls drawn as the harness's
most, and makes 12 rounds, each a system built from one workload's
copies and driven through its calls, the workload drawn from the
checksum so far. C and Go, which have no ordered set, write each set out
as a treap, its key the tuple packed into one integer, and C keeps the
prices in a hash table written out and each movie's set by its number;
Python keeps each set as a list in order with `bisect`. It checks clean
as first written. Every implementation prints `12 rounds: checksum
488415724`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.99 s against Rust's 0.64 s (0.65 s with overflow checks
on), C's 0.82 s and Go's 1.8 s; Python takes 7.8 s. Most of Kāra's gap
to Rust is in the rents and drops, which move tuples between sorted
sets: with the searches and reports taken out, they cost 0.33 s against
Rust's 0.10 s. Removing and re-inserting 10^5 (`i64`, `i64`) keys 20
times takes a `SortedSet` about 2.9x Rust's `BTreeSet`, and about 2x the
same keys packed into one `i64`; by its code, the set compares an `i64`
key in place but calls a tuple's compare through a pointer at every
step, which is the likely cause. This is ledger row B-2026-12-02-214.
