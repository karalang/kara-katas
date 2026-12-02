# 1985. Find the Kth Largest Integer in the Array

You are given an array of strings `nums` and an integer `k`. Each string
in `nums` represents an integer without leading zeros. Return the string
that represents the `k`th largest integer in `nums`. Duplicate numbers
should be counted distinctly. For example, if `nums` is `["1","2","2"]`,
`"2"` is the first largest integer, `"2"` is the second-largest integer,
and `"1"` is the third-largest integer.

```
nums = ["3","6","7","10"], k = 4   ->  "3"
nums = ["2","21","12","1"], k = 3  ->  "2"
nums = ["0","0"], k = 2            ->  "0"
```

**Constraints:** `1 <= k <= nums.length <= 10^4`; `1 <= nums[i].length
<= 100`; `nums[i]` consists of only digits; `nums[i]` will not have any
leading zeros.

The arms are `fn kth_largest_number(nums: Vec[String], k: i64) ->
String`.

## Approaches

| file | mechanism |
|---|---|
| `kth_largest_number.kara` ★ | the numbers sorted from the largest down without reading them as integers, which 100 digits would overflow: with no leading zeros a longer number is the larger, and two of one length compare as text, by `sort_by` with `cmp` and `then`. O(n log n) comparisons |
| `kth_largest_number_heap.kara` | the `k` largest kept in a `PriorityQueue`, smallest first, each number keyed by the tuple of its length and its text; a number pushed past `k` drops the smallest, and the smallest of the `k` left is the answer. O(n log k) comparisons |
| `kth_largest_number_select.kara` | quickselect: the numbers split about the middle one into the larger, the equal and the smaller, and the search goes on in the part that holds the answer. O(n) comparisons expected |
| `kth_largest_number_buckets.kara` | the numbers grouped by length in a `SortedMap`; the groups walked from the longest down, `k` counted off whole groups until it falls in one, and only that group sorted as text. O(n + g log g) comparisons, `g` that group's size |
| `kth_largest_number_solution.kara` | a Rust solution as LeetCode's Rust users write it (`mut nums` sorted in place by a `sort_by` closure that compares lengths, then text), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 2 0`);
five edges, one number, a longer number beating larger leading digits,
equal numbers counted apart, the smallest of several, and two numbers of
100 digits that differ only in the last, shown by length and their first
and last four digits (`0 100 5 4 100:9999..9998`); the constraints'
most, 10^4 numbers of 1 to 100 digits with `k` of 1, 5000 and 10^4, and
10^4 numbers of 1 to 3 digits, so that they repeat, with `k` of 5000
(`the most: 100:9955..8655 50:3679..1868 0 55`); and 3000 random cases
of 1 to 8 numbers of 1 to 3 digits (`3000 random cases: 91 of zero,
checksum 712098234`). `kth_largest_number.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, the numbers read as
Python's unbounded integers and sorted, agrees with it on 3000 random
cases of up to 30 digits. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four arms check clean as first written. The harness
took one machine fix, `brief(s: String)`, which returns its parameter,
to `brief(s: own String)` (E0200); and one hand fix, `got.parse_i64()`,
a method Kāra does not have, which check refuses with E0236 and names
the spelling for, `i64.parse(got)`, with no machine fix. Rust's own
spellings, `got.parse::<i64>()` and `let v: i64 = got.parse()`, each get
a machine fix to `i64.parse(got)`, so this is no gap a Rust author
meets. The Rust solution takes 7 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added; `mut nums: Vec<String>` to `nums:
own Vec[String]` with `let mut nums = nums;` as the body's first line;
`b.len().cmp(&a.len())` to `b.len().cmp(a.len())`; and in the adapter,
`Solution::` to `Solution.`. Every arm's output matches on the first
run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the numbers read as integers, which the draw keeps to 18
digits so that they fit an `i64`, sorted from the largest down, and the
`k`th written back as a string. It runs 2000 random cases of 1 to 9
numbers, of 1 or 2 digits in every other case, so that they repeat, and
of 1 to 18 in the rest, with `k` from 1 to `n`. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the numbers in another order give the same |
| P3 | every number ten times as large, a zero written after it, gives the answer ten times as large |
| P4 | a number of 20 digits, larger than all, added pushes the answer one place down |
| P5 | the answer is one of the numbers, fewer than `k` of them larger and at least `k` at least as large, counted by length and text |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 808780297,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. The
quickselect arm's edits were chosen so that the part searched never runs
out of numbers: a pivot taken from the front in place of the middle is
equivalent, and leaving the equal numbers out of the count, or sending
them to the smaller part, loops forever or indexes an empty part.

| | edit | failures by property |
|---|---|---|
| M1 | ★: two numbers of one length ordered smallest first | P1 838, P3 107, P5 838, P6 3352 |
| M2 | ★: the answer taken at half of k, less one | P1 963, P4 813, P5 963, P6 3852 |
| M3 | heap: each number keyed by its text alone | P1 1056, P4 1843, P5 1056, P6 1056 |
| M4 | heap: k + 1 numbers kept in place of k | P1 1293, P5 1293, P6 1293 |
| M5 | select: k equal to the count of larger numbers sent to the pivot | P1 673, P2 622, P4 642, P5 673, P6 673 |
| M6 | select: each larger number kept as a copy of the pivot | P1 944, P2 875, P4 902, P5 944, P6 944 |
| M7 | buckets: the groups walked from the shortest up | P1 1571, P3 123, P4 1939, P5 1571, P6 1571 |
| M8 | buckets: the largest of the group taken whatever k is left | P1 582, P3 38, P5 582, P6 582 |
| M9 | solution: shorter numbers put first | P1 1571, P3 123, P4 1939, P5 1571, P6 1571 |
| M10 | solution: two numbers of one length ordered smallest first | P1 838, P3 107, P5 838, P6 838 |

## Benchmarks

The bench draws ten arrays of 10^4 numbers of 1 to 100 digits once, and
makes 300 calls of the ★ arm, each on the array and with the `k` the
checksum so far picks, the answer's digits folded into the checksum.
Each language copies the strings on each call before sorting them, as
LeetCode's signature takes them by value: Kāra's `clone`, Rust's
`to_vec`, C a `malloc`'d copy of each string freed after the call,
sorted by `qsort` over records of each string's length and text; Go's
`slices.Clone` copies only the string headers, as Go's strings cannot
change, and Python's `sorted` a list of references. Every implementation
prints `300 calls: checksum 946333657`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.73 s against Rust's 0.86 s (0.66 s with overflow checks
on), C's 0.81 s and Go's 0.98 s; Python takes 5.9 s.
