# 3470. Permutations IV

Given two integers `n` and `k`, an **alternating
permutation** is a permutation of the first `n`
positive integers such that no two adjacent elements
are both odd or both even. Return the `k`-th
alternating permutation sorted in lexicographical
order. If there are fewer than `k` valid alternating
permutations, return an empty list.

```
n = 4, k = 6  ->  [3,4,1,2]
n = 3, k = 2  ->  [3,2,1]
n = 2, k = 3  ->  []
```

For `n = 4` the alternating permutations in order are
`[1,2,3,4]`, `[1,4,3,2]`, `[2,1,4,3]`, `[2,3,4,1]`,
`[3,2,1,4]`, `[3,4,1,2]`, `[4,1,2,3]`, `[4,3,2,1]`;
for `n = 3` they are `[1,2,3]` and `[3,2,1]` (two
odds and one even forces an odd start and end); for
`n = 2` there are only `[1,2]` and `[2,1]`, so
`k = 3` is out of range.

**Constraints:** `1 <= n <= 100`;
`1 <= k <= 10^15`. Each arm is
`fn permute(n: i64, k: i64) -> Vec[i64]` (the
solution arm as `Solution.permute`; the brute arm as
`permute_brute`), keeping LeetCode's own method name
(`permute`) for the question. Outside the
constraints (`n < 1` or `k < 1`) every arm answers
the empty list.

With `o` odds and `e` evens in `1..n`, the first
element's parity fixes every position's parity, so an
alternating permutation is an ordering of the odds
interleaved with an ordering of the evens: `o! * e!`
of them for odd `n` (odd start forced) and
`2 * o! * e!` for even `n` (either start). At
`n = 100` that total is `2 * 50! * 50!`, far beyond
i64, while `k` is at most `10^15` -- so every count
in every arm is capped at `10^15 + 1`, one past the
largest rank. A capped block is still larger than
any rank that reaches it, which is all the
construction ever needs to know: a capped block is
never subtracted from the rank (subtraction happens
only when the rank exceeds the block), and dividing
or taking the rank modulo a capped block gives index
`0` and the rank unchanged, exactly as the true
block would. The cap is applied divide-before-
multiply (`if a > cap / b { cap } else { a * b }`),
so no intermediate ever exceeds the cap and nothing
overflows i64. The boundary is sharp at the top of
the `k` range: `n = 21` has `11! * 10! =
144850083840000` alternating permutations, fewer
than `10^15`, so `(21, 10^15)` answers `[]`, while
`n = 22` has `2 * 11! * 11! > 10^15` and answers a
full permutation.

## Approaches

| file | mechanism |
|---|---|
| `permutations_iv.kara` ★ | lexicographic construction with a capped factorial table (to `50!`, the most odds or evens there can be): at each position candidates are tried in increasing order, and fixing a candidate forces every later parity, so its completions are `0` when the remaining odd/even counts cannot fill the forced pattern (what kills an even first pick at odd `n`) and `(remaining odds)! * (remaining evens)!`, capped, otherwise; whole blocks are skipped by subtracting them from the rank until the block containing `k` is found, and no candidate at some position means `k` was past the total. O(n^2) time, O(n) space |
| `permutations_iv_solution.kara` | the Solution template's arm: parity pools with block-index division. The unused odds and evens sit in two sorted pools; after the first pick each position's parity is forced, so every candidate there heads a block of the same size `(pool - 1)! * (other)!` and the pick is read straight off the rank as `(k - 1) / block` into the pool, removed with `Vec.remove`, the rank descending as `(k - 1) % block + 1` -- no candidate scan, no subtraction loop. The first position is the one place the pools interleave (odd `n`: odds only; even `n`: every value, removed from its own pool at `idx / 2`), and by symmetry each first pick heads a block of `(odds - 1)! * evens!` either way. Factorials are recomputed per position with a capped `fold`. O(n^2) time, O(n) space |
| `permutations_iv_brute.kara` | count the completions by recursion instead of deriving them: `count_completions(o, e, next)` chooses any of the `o` odds or `e` evens the next position requires and recurses with the parity flipped, memoized in a flat table indexed by `(o, e, next)` and capped at `10^15 + 1`. No factorial formula and no feasibility test -- an even first pick at odd `n` simply recurses into counts that bottom out at zero (and the capped multiply guards that zero before its divide-before-multiply test). Construction walks the sorted remaining list, subtracting each candidate's recursive count from the rank. O(n^2) time, O(n^2) space for the memo table |
| `differential.kara` | the three arms against a literal enumeration oracle, fourteen more properties, and fixed example / out-of-constraint / capped-boundary cases |

Idiomatic probing notes. Everything probed worked as
written, with no diagnostics to report: the star
arm's capped factorial table built by `push` with an
if-expression cap test, `Vec.filled(n + 1, false)`
for the used flags, and the sentinel `prev_parity =
2` that forbids nothing at the first position; the
solution arm's `(1..n + 1).filter(|v| v % 2 ==
1).collect()` parity pools, the capped factorial as
`(1..m + 1).fold(1, |acc, i| ...)`, `Vec.remove(idx)`
pool removal (including the first pick's `idx / 2`
removal from its own pool), and selecting the pool
to remove from as a conditional borrow,
`let pool: mut ref Vec[i64] = if required == 1 { mut
ref odds } else { mut ref evens };`; the brute arm's
recursion threading a `mut ref Vec[i64]` memo table;
the harness's tuple return `(i64, i64)` from
`random_case` with destructuring at the call site,
and `show` taking a `ref Vec[i64]` and answering
`[]` for the empty result; and the differential's
`Vec[i64]` lexicographic `<` and equality, `sort()`
on a clone, `iter().rev().collect()`,
`iter().filter(...).count()` and `iter().sum()`.
Also probed and working, though the arms do not need
them: `(1..=10).collect()`, `5.min(9)` / `5.max(9)`,
`(1..=5).product()`, `contains` and
`iter().position(...)`. The one spelling that was
rejected was `{ mut odds }` for the conditional pool
borrow -- `mut place` is the call-argument marker, and
the diagnostic itself named the fix, `mut ref odds`,
which then checked and ran as written. `karac fmt`
reformats the one-line if-expressions; all five
`.kara` files are fmt-clean after applying it. No
feature gap found; nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus `(1,1)`, `(1,2)`, `(2,1)`, `(2,2)`,
`(3,1)`, `(3,3)`, `(4,1)`, `(4,8)`, `(4,9)`, `(5,6)`,
`(5,12)`, `(6,36)`, `(6,72)`, `(10,28800)` (the last
of `2 * 5! * 5!`), `(10,28801)` and `(21,10^15)`,
each result space-joined (the empty answer as `[]`)
and the cases separated by ` | `; a big case at both
constraint maxima, `n = 100`, `k = 10^15`, where the
capped blocks keep the smallest candidate for the
first 78 positions before the rank starts to bite;
and 2000 random cases from the LCG (`n` in `1..100`,
`k` drawn at one of four scales -- up to `20`, `10^6`,
`10^12` or `10^15` -- so small `n` often has a valid
answer and large `n` exercises the capped counts;
the four draws behind `k` combine into a raw value
below `2^60`, inside i64). The checksum folds in each
result's length (so an empty answer still moves it)
and then each element, as
`check = (check * 131 + x) % 1000000007`.

```
3 4 1 2 | 3 2 1 | [] | 1 | [] | 1 2 | 2 1 | 1 2 3 | [] | 1 2 3 4 | 4 3 2 1 | [] | 3 2 5 4 1 | 5 4 3 2 1 | 3 6 5 4 1 2 | 6 5 4 3 2 1 | 10 9 8 7 6 5 4 3 2 1 | [] | []
big case: 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 91 98 99 88 79 90 93 96 97 82 89 80 85 86 81 92 95 84 87 100 83 94
2000 random cases: checksum 438065332
```

`permutations_iv.py` mirrors the ★ arm (cap and all,
so the two agree step for step even though Python
ints would not overflow) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: enumerate every alternating
permutation by backtracking in lexicographic order
(candidates in increasing order, only the parity the
position requires after the first), then take the
`k`-th, or the empty list past the end -- no
counting, no factorials, no rank arithmetic. 1500
random cases from the LCG (`n` in `1..8`, `k` in
`1..total + 2` where `total` is the exact
alternating-permutation count, so most cases have an
answer and the top two ranks are empty), plus fixed
cases before the loop: the three examples on every
arm, out-of-constraint inputs, the capped boundary
at `k = 10^15` (`n = 21` empty on every arm;
`n = 22`, `99` and `100` answered, arms agreeing and
each answer verified an alternating permutation),
rank `1` at `n = 100` the identity, and the big
case's first-78 identity prefix.

| | property |
|---|---|
| P1 | the three arms equal the enumeration oracle |
| P2 | shape: empty exactly when `k` exceeds the total, else an alternating permutation of `1..n` |
| P3 | a valid answer sums to `n * (n + 1) / 2` |
| P4 | the parity pattern is the first element's parity flipped once per position |
| P5 | rank `1` is the identity `[1..n]` |
| P6 | the last rank is the reverse `[n..1]` |
| P7 | one past the last rank is empty |
| P8 | complement symmetry: rank `total + 1 - k` is rank `k` with every element mapped `x -> n + 1 - x` |
| P9 | consecutive ranks increase lexicographically |
| P10 | consecutive ranks' first elements are non-decreasing |
| P11 | starting parity: odd `n` forces an odd start; even `n` splits the ranks evenly, the first half starting at or below `n / 2` |
| P12 | a valid answer holds the odds and evens of `1..n` counted by parity |
| P13 | the arms agree |
| P14 | reversing a valid answer is still an alternating permutation |
| P15 | complementing a valid answer is still an alternating permutation |

All 27,026 checks pass: `1500 cases: checksum
872794468, 27026 checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer's length and
then each element, as in the harness.

## Benchmarks

The bench runs the ★ arm on 2000 queries from the
LCG, `n` in `90..100` and `k` in `1..10^15`, at the
top of the constraint range so the capped counts are
the work (every query has a full-length answer),
folding each result's length and every element into
the checksum. Every implementation prints
`2000 queries: checksum 480068146`; that sink was
verified identical across the Kara, C and Python
mirrors, and `bench.sh` checks the compiled Kara sink
against the mirrors before timing. Generation is
inside the timed region for every implementation; per
query it is five LCG draws against the arm's O(n^2)
candidate scan and factorial table.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 2.2-2.6, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python median of 3): Kara 18 ms, Rust 23 ms (19 ms overflow-checks), C 20 ms, Python 540 ms. Sink verified identical across Kara, Rust, C and Python mirrors. Go mirror written but untested -- no Go toolchain on this machine.
