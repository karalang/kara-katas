# 2557. Maximum Number of Integers to Choose From a Range II

You are given an integer array `banned` and two integers
`n` and `maxSum`. You are choosing some number of
integers following the below rules:

- The chosen integers have to be in the range `[1, n]`.
- Each integer can be chosen **at most once**.
- The chosen integers should not be in the array
  `banned`.
- The sum of the chosen integers should not exceed
  `maxSum`.

Return the **maximum** number of integers you can choose
following the mentioned rules.
Constraints: `1 <= banned.length <= 10^5`,
`1 <= banned[i] <= n <= 10^9`, `1 <= maxSum <= 10^15`.

```
banned = [1,4,6],     n = 6, maxSum = 4   ->  1
banned = [4,3,5,6],   n = 7, maxSum = 18  ->  3
```

In the first, the allowed integers are 2, 3, 5, 6 and
only one of them fits in 4 (the statement picks 3). In
the second the allowed integers are 1, 2, 7, summing to
10, so all three are chosen. This is the range-I problem
(2554) with `n` and `maxSum` scaled past walking: to fit
the most integers, take the smallest allowed ones, so
the chosen set is every allowed integer up to some
threshold, and the work is finding that threshold
without visiting the range. An empty `banned` list,
banned values outside `[1, n]`, duplicates, `n <= 0` and
`maxSum <= 0` all answer as the rules read in every arm,
outside the stated constraints, so the harnesses can
exercise them.

Each arm is `fn max_count(banned: Vec[i64], n: i64,
max_sum: i64) -> i64` (the solution arm as
`Solution.max_count`; the brute arm as
`max_count_brute`).

## Approaches

| file | mechanism |
|---|---|
| `max_count.kara` ★ | binary search the largest threshold `t` in `[0, n]` whose allowed sum fits: the arithmetic series `t(t + 1) / 2` minus the banned values up to `t`, read off the sorted, deduplicated banned list and its prefix sums with `partition_point`; the answer is `t` minus the banned count up to `t`. O(b log b + log n log b) |
| `max_count_solution.kara` | the Solution template's arm: greedy over the gaps between consecutive sorted banned values (0 and `n + 1` as sentinels), each gap taken whole when its series sum fits the remaining budget, otherwise binary-searched for how many of its smallest integers fit, which ends the walk. O(b log b + b) |
| `max_count_brute.kara` | the statement read literally: walk `i` from 1 to `n`, skip banned values by linear `contains` on the list as given, take each allowed integer while the sum allows, stop at the first `i` past the remaining budget. O(min(n, answer) * b), harness keeps large-`maxSum` cases' `n` small |
| `differential.kara` | the three arms against the statement read literally (subset enumeration), six more properties, and fixed extreme cases at `n = 10^9` |

Probing notes: the idiomatic forms all work as written --
filtering the banned list with
`banned.iter().filter(|b| b >= 1 and b <= n).collect()`,
`barred.sort()` then `barred.dedup()`, prefix sums by
`.scan(0, |s, b| Some((s + b, s + b)))` (the functional
scan form; a Rust-style `|s, b| { *s += b; *s }` is
rejected with `error[E0209]: unary '*' requires 'ref T'
... found 'i64'`, since the state is passed by value),
`barred.partition_point(|b| b <= mid)` for the banned
prefix at a threshold, `banned.contains(i)` on a
`Vec[i64]`, and destructuring
`for (banned, n, max_sum, want) in extremes.iter()` over
a `Vec[(Vec[i64], i64, i64, i64)]` in the differential.
The arithmetic stays in i64 at the stated constraints:
`t(t + 1) / 2` under `5 * 10^17` for `t <= 10^9`, banned
prefix sums under `10^14`, and the solution arm's gap
sums under `10^18`; the differential's extreme cases
exercise `maxSum = 10^15` (answer 44721359 with nothing
banned) and a budget past the constraints that takes
the whole range. No feature gap found; nothing here
needs a ledger row.

The three arms print the same 3 lines: the two examples
above plus the range-I examples (`[1,6,5]` at `n = 5`,
`maxSum = 6` answering 2; `[1..7]` at `n = 8`,
`maxSum = 1` answering 0; `[11]` at `n = 7`,
`maxSum = 50` answering 7), the empty banned list, the
single-integer range banned and allowed, duplicates, a
reversed banned prefix, banned `10^9` itself at
`n = 10^9`, a small budget at `n = 10^9`, the exact
series boundary `maxSum = 5000050000` answering 100000
at `n = 10^9`, `maxSum` 0 and negative, `n = 0`, even
integers banned, and both top values banned at a budget
of 3 (`1 3 2 0 7 7 0 1 3 5 4 1410 100000 0 0 0 4 2`);
every banned subset of `[1, n]` for `n` of 1..9 at eight
`maxSum` values (`big sweep: 8176 combos, 17030 chosen
in all, checksum 48757951`); and 2000 random cases from
the LCG (usually `n` of 1..30 with up to 12 banned
values, duplicates and values past `n` included, and a
`maxSum` under 200 or wide up to about `10^9`; one case
in 64 has `n = 10^9` with a `maxSum` under 100000)
(`2000 random cases: 26559 chosen in all, checksum
119392857`). `max_count.py` mirrors the ★ arm, and its
output is byte-identical. The mirror was also checked
against subset enumeration on every `n` to 9 with every
banned subset and every `maxSum` to `n(n + 1) / 2 + 1`
(39932 cases), agreeing on all of them.

## Differential

`differential.kara` holds copies of the three arms and
the statement read literally: every subset of `[1, n]`
as a bitmask, kept when it holds no banned value and
sums to at most `maxSum`, and the largest one's size --
it assumes neither that the smallest allowed integers
are optimal nor any arithmetic series. 600 random cases
with `n` of 1..11, up to 9 banned values in `1..n + 3`,
and a `maxSum` under 80 or wide up to about `10^9`,
then six fixed extreme cases at `n = 10^9` (nothing
banned, 1 banned, the threshold integer 44721359 itself
banned, and `[1..5]` banned, all at `maxSum = 10^15`;
and budgets past the constraints taking the whole range
or all but banned `10^9`) checked on the star and
Solution arms only, since the brute arm's walk there
would be tens of millions of steps.

| | property |
|---|---|
| P1 | the three arms equal the literal subset oracle |
| P2 | reversing the banned list changes nothing |
| P3 | duplicates and banned values outside `[1, n]` change nothing |
| P4 | at the sum of the first `answer` allowed integers the answer holds, and one below it drops by one |
| P5 | a larger `maxSum` or a larger `n` never lowers the answer |
| P6 | banning the smallest allowed integer drops the answer by at most one |
| P7 | the arms agree |

All 7,212 checks pass: `600 cases + 6 extreme cases:
checksum 281994438, 7212 checks over 3 arms: 0
failures`.

## Benchmarks

The bench runs the ★ arm on 20 random cases from the LCG
(1..32768 banned values in `[1, 10^9]` each, 309182 in
all, `n = 10^9`, `maxSum` from `10^9` to `10^15` in
steps of `10^9`, so the sort of the banned list is the
work and the answers run into the tens of millions).
Every implementation prints `20 random cases: checksum
29718997`; that sink was verified identical across the
Kara, Rust, C and Python mirrors. Generation is inside
the timed region for every implementation, so the
numbers are as much about building the workload from
the LCG as about the sort itself. BENCHTAB

Measured by hand under the build lock (load average
about 1.3; mins in parentheses), whole-process medians
of 5 runs after warmup, Python 3 runs: Kara 12.0 ms
(11.7), Rust 10.9 ms (10.7), C 55.2 ms (53.5), Python
819.0 ms -- the Kara sort over `Vec[i64]` is within
about 10% of Rust at the median here, and C's `qsort`
comparator callbacks cost it about 5x both. The Go
mirror is written but untested -- no Go toolchain on
this machine.
