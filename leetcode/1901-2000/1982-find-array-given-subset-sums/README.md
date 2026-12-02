# 1982. Find Array Given Subset Sums

You are given an integer `n` representing the length of an unknown array
that you are trying to recover. You are also given an array `sums`
containing the values of all `2^n` subset sums of the unknown array (in
no particular order). Return the array `ans` of length `n` representing
the unknown array. If multiple answers exist, return any of them. An
array `sub` is a subset of an array `arr` if `sub` can be obtained from
`arr` by deleting some (possibly zero or all) elements of `arr`. The sum
of the elements in `sub` is one possible subset sum of `arr`. The sum of
an empty array is considered to be 0. Test cases are generated such that
there will always be at least one correct answer.

```
n = 3, sums = [-3,-2,-1,0,0,1,2,3]                      ->  [1,2,-3]
n = 2, sums = [0,0,0,0]                                 ->  [0,0]
n = 4, sums = [0,0,5,5,4,-1,4,9,9,-1,4,3,4,8,3,8]      ->  [0,-1,4,5]
```

**Constraints:** `1 <= n <= 15`; `sums.length == 2^n`; `-10^4 <= sums[i]
<= 10^4`.

The arms are `fn recover_array(n: i64, sums: Vec[i64]) -> Vec[i64]`. As
any answer may be returned, the harness checks each one: it must hold
`n` values whose subset sums, sorted, are the given sums sorted.

## Approaches

| file | mechanism |
|---|---|
| `recover_array.kara` ★ | the two smallest sums differ by the smallest magnitude `d` among the values; the sorted sums split into the half without that value and the half with it, paired off from the smallest up by two pointers and a list of the sums already used; the value is `d` when the half without it holds a zero, `-d` otherwise, and the search goes on in that half. O(2^n n) |
| `recover_array_queue.kara` | the same split in one pass with a `VecDeque` of the partners still owed: a sum some earlier sum waits for joins the half with the value, and any other starts a pair, its partner `d` above it queued. O(2^n n) |
| `recover_array_counts.kara` | the sums as a multiset, a `SortedMap` from each sum to how often it comes; each round the smallest left is paired with the sum `d` above it, both taken out, until the map is empty. O(2^n n log 2^n) |
| `recover_array_shift.kara` | every sum raised by minus the smallest, the sum of the negative values, which gives the subset sums of the values' magnitudes; those peeled off from the smallest up, each the second smallest sum left; then the magnitudes whose subset sums to minus the smallest made negative, found by trying every subset. O(2^n n) |
| `recover_array_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `BTreeMap` of counts each round, `for &s in &sums`, and `get_mut(&s).unwrap()` to take one out), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`examples:
ok ok ok`); six edges, one value positive, negative and zero, two equal
values, a value and its negative, and 10^4 with -10^4 (`edges: ok ok ok
ok ok ok`); the constraints' most, 15 values whose sums stay within
10^4, every one 666, every one -714 but one 0, and random values from
-666 to 666 (`the most: ok ok ok`); and 3000 random cases of 1 to 8
values from -6 to 6, so that values repeat and cancel, their subset sums
shuffled (`3000 random cases: 3000 valid`). `recover_array.py` mirrors
the ★ arm, and its output is byte-identical; Python's literal reading,
every array of up to 3 values from -6 to 6 tried, finds the ★ arm's
answer among those allowed on all of 1500 random cases. Every arm gives
the same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the ★, queue and shift arms and the harness check clean
as first written. The counts arm's first version read the smallest sum
as `match counts.keys().next()`, a reference into the map, which the
round then changes; check refuses it with E0516, as it should, and
`karac fix` adds `.cloned()`, 1 fix. The Rust solution takes 30 fixes by
`karac fix`'s count, and its diff is: the `use` line dropped and `struct
Solution {}` added; `sums: Vec<i32>`, which the body rebinds as `let mut
sums = sums`, to `own Vec[i32]`, and `Vec<i32>` to `Vec[i32]`;
`Vec::new()` to `Vec.new()`; `BTreeMap<i32, i32>` and `BTreeMap::new()`
to `SortedMap[i32, i32]` and `SortedMap.new()`; `for &s in &sums` to
`for s in ref sums`; `cnt[&s]`, `get_mut(&s)`, `get_mut(&(s + d))` and
`contains(&0)` to the bare key; and in the adapter, `|&x|` to `|x|` and
`Solution::` to `Solution.`. Every arm's output matches on the first
run.

The harness's first draw of the most took every value 10^4, whose sums
run to 150000, outside the constraints; the values now keep every sum
within 10^4, and the bench likewise.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the sums of every subset of an answer, each bit mask of its
values in turn, which sorted must equal the given sums sorted. It runs
2000 random cases of 1 to 6 values from -6 to 6, their subset sums
shuffled. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the sums in another order still give an answer |
| P3 | every sum negated still gives an answer |
| P4 | every sum doubled still gives an answer |
| P5 | the sums of one more value added still give an answer |
| P6 | the magnitudes of the answer, which the sums fix whatever the signs, are the ★ arm's |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 774756737,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Two first
edits survived as equivalent and one crashed, and the table holds the
edit tried in their place: the ★ arm's reset of `j` to `i + 1` dropped,
since `used[j]` already skips every sum before it; the shift arm's
`taken[j] == s` as `taken[j] <= s`, since the sums taken out come in
order and never fall behind; and the queue arm's `owed.front()` as
`owed.back()`, which ran past the end of the sums.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the half with the value given the smaller sum of each pair | P1 750, P2 750, P3 745, P4 750, P5 1003 |
| M2 | ★: the value taken as `d` whether or not the half without it holds a zero | P1 1604, P2 1604, P3 1614, P4 1604, P5 1790 |
| M3 | queue: each partner owed `d` below its sum in place of above | P1 1760, P2 1760, P3 1779, P4 1760, P5 1941, P6 1518 |
| M4 | queue: each sum in the half with the value raised by `d` more | P1 881, P2 881, P3 889, P4 881, P5 1178 |
| M5 | counts: the half with the value counted at the smaller sum of each pair | P1 750, P2 750, P3 745, P4 750, P5 1003 |
| M6 | counts: the zero looked for in the half with the value | P1 1972, P2 1972, P3 1972, P4 1972, P5 1997 |
| M7 | shift: the magnitudes made negative those that sum to the smallest sum, not to minus it | P1 1604, P2 1604, P3 1614, P4 1604, P5 1790 |
| M8 | shift: the pointer into the sums taken out stepped two places at a time | P1 891, P2 891, P3 891, P4 891, P5 1190, P6 891 |
| M9 | solution: the half with the value given the smaller sum of each pair | P1 750, P2 750, P3 745, P4 750, P5 1003 |
| M10 | solution: the half without the value asked for `d` in place of a zero | P1 1614, P2 1614, P3 1604, P4 1614, P5 1785 |

## Benchmarks

The bench draws ten arrays of 15 values from -666 to 666 once, each
array's 32768 subset sums shuffled, and makes 300 calls of the ★ arm,
each on the sums the checksum so far picks, the values it finds folded
into the checksum in the order found. Every language copies and sorts
the sums on each call: Kāra's `sort`, Rust's `sort`, C's `qsort`, Go's
`slices.Sort` and Python's `sorted`. Every implementation prints `300
calls: checksum 916255448`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.34 s against Rust's 0.40 s (0.40 s with
overflow checks on), C's 1.4 s and Go's 1.2 s; Python takes 5.7 s.
