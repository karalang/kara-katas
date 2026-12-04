# 1434. Number of Ways to Wear Different Hats to Each Other

There are `n` people and `40` types of hats labeled from `1` to `40`. Given a 2D integer array `hats`, where `hats[i]` is a list of all hats preferred by the `i`th person. Return the number of ways that the `n` people wear different hats to each other. Since the answer may be too large, return it modulo `10^9 + 7`.

```
hats = [[3,4],[4,5],[5]]                                ->  1
hats = [[3,5,1],[3,5]]                                  ->  4
hats = [[1,2,3,4],[1,2,3,4],[1,2,3,4],[1,2,3,4]]        ->  24
hats = [[1,2,3],[2,3,5,6],[1,3,7,9],[1,8,9],[2,5,7]]    ->  111
```

**Constraints:** `n == hats.length`, `1 <= n <= 10`, `1 <= hats[i].length <= 40`, `1 <= hats[i][j] <= 40`, `hats[i]` contains a list of unique integers.

Each arm is `fn number_ways(hats: Vec[Vec[i32]]) -> i32`.

## Approaches

| file | mechanism |
|---|---|
| `number_ways.kara` ★ | the hats in turn, and for each set of people already wearing one, a bitmask, the ways they can: each hat given to a person who likes it and has none, or to no one, the sets walked from the largest down so a hat goes to at most one person. O(40 · 2^n · n) |
| `number_ways_memo.kara` | top down over the hats with the set of people wearing one, each answer kept in a table of 41 rows of 2^n, the table passed down as a `mut ref`. O(40 · 2^n · n) |
| `number_ways_table.kara` | a full table, a row for the first h hats, each set built from the row before: hat h given to no one, or to one person in the set who likes it. O(40 · 2^n · n) |
| `number_ways_sparse.kara` | only the sets reached so far, each with its ways, in a `SortedMap`, each hat that someone likes making the next map from this one through `entry().or_insert`. O(40 · s · n log s) for s sets reached |
| `number_ways_solution.kara` | a Rust solution as LeetCode's Rust users write it (`const MOD`, the people who like each hat in `vec![vec![]; 41]`, `vec![0i64; 1 << n]` walked from the top down, `for &p in &people[h]`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 3 lines: LeetCode's four examples and four more (`1 4 24 111 1 0 1 0`); the constraints' most, 10 people each liking all 40 hats, each liking the same 10, and each liking drawn hats (`10 people: 502474470 3628800 895190403`); and 2000 random cases of 1 to 10 people, each liking up to 1 to 40 of the first 1 to 40 hats (`2000 random cases: 59659183604 in all, checksum 908016796`). `number_ways.py` mirrors the ★ arm, and its output is byte-identical. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, memo, table and sparse arms check clean as first written. The harness first listed its cases as `[[3, 4].to_vec(), [4, 5].to_vec(), [5].to_vec()].to_vec()` and so on, and handed each to the arm through `iter().map(|hats| .. number_ways(hats.clone()))`, which is refused, "expected 'ref Vec[Vec[i32]]', found 'Vec[Vec[i64]]'", with no fix: the numbers in a `.to_vec()` list keep the default `i64`, as in [B-2026-11-26-6](https://github.com/karalang/kara/blob/main/docs/bugs-v2.jsonl). It lists them as one nested list under a `Vec[Vec[Vec[i32]]]` annotation, which checks clean. The Rust solution takes one round of 21 fixes by `karac fix`'s count: `struct Solution;` to `struct Solution {}`, `Vec<..>` to `Vec[..]` and `usize` to `i64`, `vec![vec![]; 41]` to `Vec.filled(41, Vec.new())` and `vec![0i64; 1 << n]` to `Vec.filled(1 << n, 0)`, `h as usize` to `h`, the `&h` and `&p` patterns to `h` and `p`, `&people[h]` to `ref people[h]`, and `Solution::` to `Solution.`; its `const MOD: i64 = 1_000_000_007;` is taken as written. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: each person in turn puts on a hat they like that no one before them wears, every such choice tried, and each way everyone ends up in a different hat counted, while the choices to try are at most 20,000. LeetCode's examples, six edge cases (one person and one hat, two people and one hat, the last two hats, three people and two hats, one person liking every hat, and ten people a hat each), the constraints' most three ways (10 people each liking all 40 hats, each liking the same 10, and each liking drawn hats), and 1990 random cases, 1 to 10 people a quarter of the time and 1 to 6 otherwise, each liking up to 1 to 40 of the first 1 to 40 hats.

ROWSENT

| | property |
|---|---|
| P1 | the statement read literally, while the choices are few |
| P2 | the people in the other order give the same answer |
| P3 | the hats numbered the other way, h to 41 - h, give the same answer |
| P4 | a person more who alone likes a hat no one else likes gives the same answer, while there is room for one |
| P5 | everyone liking the first person's m hats gives m (m - 1) ... (m - n + 1) |
| P6 | the ★ arm's answer |

All 57,645 checks pass on every arm: `2003 cases: checksum 434073745, 57645 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, top down over the hats with `lru_cache`, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the sets taken from the smallest up, so a hat can go to two people | P1 1138, P5 1698, P6 6260 |
| M2 | ★: the ways started from 2, not 1 | P1 1387, P5 1311, P6 7224 |
| M3 | memo: the last hat never given | P1 19, P3 1305, P4 2, P5 16, P6 30 |
| M4 | memo: every hat given to someone, never to no one | P1 1337, P3 652, P4 631, P5 1276, P6 1750 |
| M5 | table: a hat given to a person who does not like it | P1 1575, P4 1941, P5 1999, P6 2001 |
| M6 | table: the first person never given a hat | P1 1387, P5 1311, P6 1806 |
| M7 | sparse: each hat a person likes given to someone, never to no one | P1 1254, P5 1113, P6 1667 |
| M8 | sparse: a hat only one person likes never given | P1 1303, P4 1048, P5 305, P6 1566 |
| M9 | solution: the sets taken from the smallest up, so a hat can go to two people | P1 1138, P5 1698, P6 1565 |
| M10 | solution: everyone counted as wearing a hat from the start | P1 1463, P5 1947, P6 1890 |

## Benchmarks

The bench runs the ★ arm on 1000 cases of 10 people, each liking 10 to 40 drawn hats of the 40, folding the answers to a checksum. The C bench keeps each hat's likers and the table of ways in fresh arrays, as the ★ arm makes a `Vec` of each. Every implementation prints `1000 cases of 10 people: checksum 91385701`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.55 s against Rust's 0.48 s (0.55 s with overflow checks on), C's 0.43 s and Go's 0.62 s; Python takes 18.7 s.
