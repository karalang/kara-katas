# 1998. GCD Sort of an Array

You are given an integer array `nums`, and you can perform the following
operation any number of times on `nums`: swap the positions of two
elements `nums[i]` and `nums[j]` if `gcd(nums[i], nums[j]) > 1` where
`gcd(nums[i], nums[j])` is the greatest common divisor of `nums[i]` and
`nums[j]`. Return `true` if it is possible to sort `nums` in
non-decreasing order using the above swap method, or `false` otherwise.

```
nums = [7,21,3]        ->  true
nums = [5,2,6,2]       ->  false
nums = [10,5,9,3,15]   ->  true
```

**Constraints:** `1 <= nums.length <= 3 * 10^4`; `2 <= nums[i] <= 10^5`.

The arms are `fn gcd_sort(nums: Vec[i64]) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `gcd_sort.kara` ★ | a sieve of smallest prime factors up to the most value, then a union-find over the numbers up to it, each value joined with every prime that divides it, the find halving the path; two values that share a prime share a set, swaps within a set reach any order of it, so the array sorts when each value shares a set with the value the sorted array puts in its place. O(M log log M + n log M), `M` the most value |
| `gcd_sort_primes.kara` | a union-find over the indices, each value factored by trial division, each prime remembered in a `Map` with the first index that held it and later indices joined to that one; a `Map` from each set's root to its values sorted hands them out in order, and each place of the sorted array must get its own value. O(n √M) |
| `gcd_sort_bfs.kara` | a graph of the values and the primes that divide them, a breadth-first search on a `VecDeque` labelling each component, and `all` over the places asking that each value's component is that of the sorted array's value there. O(n √M + M) |
| `gcd_sort_multiples.kara` | sieve-like: for each number `p` from 2 up, every value present that `p` divides joined to the first such value, in a union-find over the values with full path compression by recursion. O(M log M) |
| `gcd_sort_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `Dsu` struct with `&mut self` methods, recursive `find` that writes `self.parent[x] = self.find(self.parent[x])`, `for &num in &nums`, `as usize`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`t f t`);
seven edges, one value, values already sorted that share no prime, two
that share none out of order, two that share 2, a 5 that must trade
places with a 3 it shares no prime with, 5 and 3 swapped through 15,
which shares a prime with each, and five values joined through 2, 3, 5
and 7 (`t t f t f t t`); the constraints' most, 3 times 10^4 values:
even numbers from the top down, all sharing 2, the 7500 greatest primes
up to 10^5 from the top down, sharing nothing, and random values from 2
to 32769, the most the generator draws (`the most: t f f`); and 3000
random cases of 1 to 10 values from 2 to 30 (`3000 random cases: 1133
sortable, checksum 618845977`). `gcd_sort.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every order
reachable by such swaps searched breadth first from the array, agrees
with it on all of 1500 random cases of 1 to 6 values from 2 to 30. Every
arm gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 14 fixes by `karac fix`'s count, and
its diff is: `struct Solution;` to `struct Solution {}`; `Vec<usize>`
and `Vec<i32>` to `Vec[usize]` and `Vec[i32]`; `&mut self` to `mut ref
self` on `find` and `union`; `Dsu::new` to `Dsu.new`; `for &num in
&nums` to `for num in ref nums`; and in the adapter, `Vec<i64>` to
`Vec[i64]`, `|&x|` to `|x|` and `Solution::` to `Solution.`. The
recursive `self.parent[x] = self.find(self.parent[x])` stands as
written. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every order reachable by swaps of two values whose greatest
common divisor is above 1, searched breadth first from the array with a
`SortedSet` of the orders seen, the array sortable when the sorted order
is among them. It runs 2000 random cases of 1 to 6 values from 2 to 30.
Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | every value times 31 shares 31 with every other, so any array sorts |
| P3 | an array already sorted sorts |
| P4 | 31, a prime above every value, put last changes nothing |
| P5 | every value squared keeps both the order and which values share a prime, so the answer |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 831356196,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Two first
edits survived as equivalent, and the table holds the edit tried in
their place: the multiples arm's first value present, `first = m`, as
`first = p`, since `p` is itself a node of the union-find and joins
every multiple of it just as well; and the solution's `x > 1` after the
trial division as `x > 2`, since a 2 left over means the value was 2,
which joining with itself does not change.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each number's smallest prime factor left as the number itself | P1 435, P2 1399, P6 1740 |
| M2 | ★: each value asked against its own set in place of the sorted value's | P1 964, P6 3856 |
| M3 | primes: every prime remembered as held first by index 0 | P1 141, P6 141 |
| M4 | primes: each set's values handed out from the most down | P1 567, P2 1660, P3 1312, P6 567 |
| M5 | bfs: each node labelled with itself in place of the component's first value | P1 435, P2 1399, P6 435 |
| M6 | bfs: a value joined to itself in place of a prime joined to the value | P1 435, P2 1399, P6 435 |
| M7 | multiples: the multiples of 2 never joined | P1 250, P5 250, P6 250 |
| M8 | multiples: every other multiple of `p` skipped | P1 379, P2 1218, P6 379 |
| M9 | solution: each value joined to what is left of it in place of the prime found | P1 403, P6 403 |
| M10 | solution: trial division stopped while `p * p` equals what is left, so a prime's square is joined as if it were prime | P1 130, P5 126, P6 130 |

## Benchmarks

The bench draws ten arrays of 30000 values from 2 to 32769 once, half of
them with every value even so that they sort, and makes 100 calls of the
★ arm, each on the array the checksum so far picks, each answer folded
into the checksum. Every call builds its own sieve and union-find and
copies and sorts the array: Kāra's `sort`, Rust's `sort`, C's `qsort`,
Go's `slices.Sort` and Python's `sorted`. Every implementation prints
`100 calls: checksum 613824794`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.33 s against Rust's 0.34 s (0.43 s with
overflow checks on), C's 0.67 s and Go's 0.59 s; Python takes 6.0 s.
