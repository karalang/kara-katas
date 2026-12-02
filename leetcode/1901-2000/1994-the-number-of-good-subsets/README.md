# 1994. The Number of Good Subsets

You are given an integer array `nums`. We call a subset of `nums` good
if its product can be represented as a product of one or more distinct
prime numbers. For example, if `nums = [1, 2, 3, 4]`: `[2, 3]`, `[1, 2,
3]`, and `[1, 3]` are good subsets with products `6 = 2*3`, `6 = 2*3`,
and `3 = 3` respectively; `[1, 4]` and `[4]` are not good subsets with
products `4 = 2*2` and `4 = 2*2` respectively. Return the number of
different good subsets in `nums` modulo `10^9 + 7`. A subset of `nums`
is any array that can be obtained by deleting some (possibly none or
all) elements from `nums`. Two subsets are different if and only if the
chosen indices to delete are different.

```
nums = [1,2,3,4]   ->  6
nums = [4,2,3,15]  ->  5
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 30`.

The arms are `fn number_of_good_subsets(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `number_of_good_subsets.kara` ★ | each value from 2 to 30 that no square divides read as the set of its primes, a bit mask over the ten primes below 30; the ways to reach each set counted by a knapsack over the values, each value's copies stepping from every set it does not meet, the sets walked from the top so that no value is used twice; the 1s then double the count once each, as each may join any good subset or not. O(n + 30 · 2^10) |
| `number_of_good_subsets_subsets.kara` | every choice of the values present, each skipped, or taken in one of its copies when it meets none of the primes taken so far, by a recursion over the values; the 1s double the count. O(n + 2^18) at most, as 18 values up to 30 are square-free |
| `number_of_good_subsets_memo.kara` | the ways to pick from the values `v` to 30 without the primes used, by a recursion memoized on `v` and the primes used in a `Vec` of 31 rows of 1024; the 1s as a power of 2 by squaring. O(n + 30 · 2^10) |
| `number_of_good_subsets_counts.kara` | the values counted in a `SortedMap`, and the sets of primes reached kept in a `SortedMap` from set to ways, which a copy taken for each value keeps from using the value twice. O(n + 30 · 2^10 log 2^10) |
| `number_of_good_subsets_solution.kara` | a Rust solution as LeetCode's Rust users write it (the counts in an array, a `vec!` of 1024 ways, each value's primes found by `primes.iter().enumerate()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`6 5`); six
edges, a lone 1, whose product is no product of primes, two 1s doubling
the one good subset of a 2, only values a square divides, 30, which
holds the most primes one value can, a value twice, taken either way,
and three values each two of which share a prime (`0 4 0 1 2 3`); the
constraints' most, 10^5 values, every one 1, the values 1 to 30 in turn,
and random values from 1 to 30 (`the most: 0 746394879 163559624`); and
3000 random cases of 1 to 12 values from 1 to 30 (`3000 random cases:
2833 with a good subset, checksum 996864572`).
`number_of_good_subsets.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, every subset's product tested
for a square, agrees with it on 1500 random cases. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the subsets, memo and counts arms check clean as first
written. The ★ arm and the harness took two errors between them, both
Rust's spellings: the ★ arm's `const PRIMES: [i64; 10]`, which `karac
fix` writes `Array[i64, 10]`, and the harness's
`.collect::<Vec[String]>().join(" ")`, a turbofish, which it writes
`Vec[String].from_iter(...).join(" ")`, 4 fixes by its count. The Rust
solution takes 16 fixes, and its diff is: `struct Solution;` to `struct
Solution {}`; `Vec<i32>` to `Vec[i32]`; `[0i64; 31]` to `[0; 31]` and
`vec![0i64; 1 << 10]` to `Vec.filled(1 << 10, 0)`; `for &x in &nums` to
`for x in ref nums`, `for (i, &p) in` to `for (i, p) in`, and `|a, &b|`
to `|a, b|`; `!ok` to `not ok`; and in the adapter, `Vec<i64>` to
`Vec[i64]`, `|&x|` to `|x|`, `Solution::` to `Solution.`, and the `as
i64` on the `i32` it returns dropped, as an `i32` widens to `i64` by
itself. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every subset by a bit mask of its indices, good when its
product is more than 1 and no square of a number from 2 up divides it.
It runs 2000 random cases of 1 to 10 values from 1 to 30. Each arm meets
six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the values in another order give the same count |
| P3 | one more 1 doubles the count |
| P4 | a value a square divides changes nothing |
| P5 | a prime above 15 that no value holds (29, 23, 19 or 17, none of which has another multiple up to 30) gives each good subset again with it, and the prime with any of the 1s: twice the count plus 2 to the number of 1s |
| P6 | the ★ arm's count |

As first written, check gave it one error: `let lone = [29, 23, 19,
17].iter().find(..).unwrap_or(0)` keeps a reference into the array, a
temporary dropped at the `;`, and `karac fix` binds the array to
`lone_src` first, 2 fixes by its count. All 60,000 checks pass on every
arm: `2000 cases: checksum 743354811, 60000 checks over 5 arms: 0
failures`, under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`. Python, over the same cases, gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash; none of
the ten first written survived, so none was set aside.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the tenth prime, 29, given the first prime's bit, so 29 and 2 read as sharing a prime | P1 248, P5 1132, P6 992 |
| M2 | ★: the empty subset counted among the good ones | P1 2000, P5 1999, P6 8000 |
| M3 | subsets: the empty choice counted as a good subset | P1 2000, P5 1999, P6 2000 |
| M4 | subsets: each value taken in one way only, whatever its copies | P1 471, P6 471 |
| M5 | memo: the empty pick left in the count | P1 2000, P5 1999, P6 2000 |
| M6 | memo: the power of 2 for the 1s built from the wrong bits of their count | P1 317, P3 1598, P5 330, P6 317 |
| M7 | counts: the 1s taken as a value with no primes, as well as doubling the count | P1 317, P3 1888, P5 330, P6 317 |
| M8 | counts: each value's copies counted once | P1 471, P6 471 |
| M9 | solution: values a square divides kept, with the primes found before the square | P1 1577, P4 1910, P5 1604, P6 1577 |
| M10 | solution: the count doubled once fewer than there are 1s | P1 317, P3 1571, P5 330, P6 317 |

## Benchmarks

The bench draws ten lists of 20000 values from 1 to 30 once and makes
2000 calls of the ★ arm, each on the list the checksum so far picks,
each count folded into the checksum. Every call counts the values afresh
and allocates its 1024 ways: a `Vec[i64]`, a `Vec<i64>`, `calloc`'s
array freed after it, a Go slice and a Python list. Every implementation
prints `2000 calls: checksum 878289149`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.13 s against Rust's 0.09 s (0.08 s with overflow checks
on), C's 0.10 s and Go's 0.11 s; Python takes 5.0 s.
