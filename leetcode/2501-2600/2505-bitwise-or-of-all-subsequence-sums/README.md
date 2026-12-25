# 2505. Bitwise OR of All Subsequence Sums

Given an integer array `nums`, return the value of the
bitwise OR of the sum of all possible subsequences in the
array. A subsequence is derived by removing zero or more
elements without changing the order of the remaining
elements, so the empty subsequence, sum `0`, is included.
Constraints: `1 <= nums.length <= 10^5`,
`0 <= nums[i] <= 10^9`.

```
nums = [2,1,0,3]  ->  7
nums = [0,0,0]    ->  0
```

In the first, the subsequence sums are `0, 1, 2, 3, 4, 5, 6`
and their OR is `7`; in the second `0` is the only sum.
There are `2^n` subsequences, far too many to list at the
constraint size, but a bit of the answer only asks whether
*some* subsequence sum has that bit set, and that question
has a counting answer. The largest sum, `10^5 * 10^9 =
10^14`, is below `2^47`, so the answer fits comfortably in
`i64` even though no single element exceeds `2^30`. The
empty array, outside the stated constraints, answers `0` in
all arms so the harnesses can exercise it.

The star arm counts set bits per position and lets pairs
carry: two tokens at bit `b` are worth one at bit `b + 1`,
so scanning upward, `counts[b + 1]` gains `counts[b] / 2`,
and bit `b` is in the answer exactly when `counts[b]` is
positive at its turn. After the carries, `counts[b]` equals
`floor((sum over x of (x mod 2^(b+1))) / 2^b)`. If some
subsequence sum has bit `b`, its elements' truncated values
already add to at least `2^b`, so the count is positive.
Conversely, if all truncated values add to at least `2^b`,
take elements until their truncated sum first reaches
`2^b`: either it stays below `2^(b+1)` and that
subsequence's sum has bit `b`, or the last element alone
jumps over `2^(b+1)`, putting its own truncated value
strictly between `2^b` and `2^(b+1)`, so the singleton has
bit `b`. The solution arm instead keeps the set of distinct
achievable sums and ORs it at the end -- at most
`min(2^n, total + 1)` sums, so a lone `10^9` stays trivial
while dense small inputs are bounded by their total.

Each arm is `fn subsequence_sum_or(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.subsequence_sum_or`; the
brute arm as `subsequence_sum_or_brute`).

## Approaches

| file | mechanism |
|---|---|
| `subsequence_sum_or.kara` ★ | bit-count carry rule: count set bits per position, scan upward carrying `counts[b] / 2` into `counts[b + 1]`, set answer bit `b` exactly when its count is positive at its turn. O(n * set bits + 64) |
| `subsequence_sum_or_solution.kara` | the Solution template's arm: DP over achievable sums, a `Set[i64]` of distinct subsequence sums grown element by element (keep, or add `x`), OR of the set at the end. O(n * distinct sums) |
| `subsequence_sum_or_brute.kara` | the definition literally: every mask `0..2^n`, its subsequence summed element by element, all sums OR'd. O(n * 2^n), harness keeps n <= 9 |
| `differential.kara` | the three arms against a literal oracle (all `2^n` sums listed by doubling, duplicates kept), seven more properties |

Probing notes: the only gap is `bit_length` -- Kara has no
`bit_length` on `i64`, so sizing anything by an element's
width would go through `ilog2` (which exists, as do
`count_ones` and `trailing_zeros`). Repro:
`println(f"{x.bit_length()}")` with `x: i64` fails
`karac check` with `error[E0236]: no method 'bit_length' on
type 'i64'`. Nothing in the arms needs it: the star arm
walks set bits directly with `v.trailing_zeros()` and
`v &= v - 1`, indexing `counts` (a `Vec.filled(64, 0)`) by
the result. Everything else idiomatic works as written:
`Set[i64]` with `Set.new()`, `insert`, and `iter().fold(0,
|acc, s| acc | s)` in the solution arm, the snapshot
`reachable.iter().map(|s| s + x).collect()` before
inserting, mask shifts `(mask >> i) & 1` and `1 << n` in the
brute arm, `nums.clone()` then `push` for the append
property, bool equality `(a0 == 0) == (total == 0)` in P2,
and the harness's `map`/`collect`/`join` shown line. Probes
beyond the arms also check and run: `nums.iter().sum()`,
`x.count_ones()`, `x.ilog2()`, a `Vec[bool]` table grown
with `(0..total + 1 - x).rev()`, and
`reachable.iter().enumerate().filter(|pair| pair.1)
.map(|pair| pair.0).fold(0, |acc, s| acc | s)`. No silent
workaround was needed anywhere; the only gap is the missing
`bit_length`. Ledger row B-2026-12-24-9 cites this
gap.

The three arms print the same 3 lines: the examples above
plus a zero, a one and a five alone, the empty array, pairs
whose carry makes a new bit (`[1, 1]`, `[2, 2]`, `[3, 3]`),
`[1, 2, 4]` and `[8, 8, 8]`, the constraint extreme
`1000000000` alone, `999999999`, two copies of `1000000000`,
two copies of `536870912` (2^29, whose sum is 2^30), and
three longer cases (`63 126 31`); every array of length
0..6 over `{0, 1, 2, 3}` (`big sweep: 5461 combos,
answer-sum 65380, checksum 173382585`); and 2000 random
cases from the LCG (1..9 elements, values 0..15) (`2000
random cases: answer-sum 107998, checksum 5753727`). Every
checksum folds in the answer via `(check * 131 + got) %
1000000007`. `subsequence_sum_or.py` mirrors the ★ arm, and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
literal oracle. 1500 random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the bits of every element (singletons) and of the total (the whole array) survive into the answer, and the answer is 0 exactly when the total is |
| P3 | reversing the array changes nothing |
| P4 | appending a zero changes nothing |
| P5 | scaling every element by 4 scales the answer by 4 |
| P6 | each half's answer has its bits inside the whole array's |
| P7 | deleting the zeros changes nothing |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 272266145,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 random cases from the LCG
(1..32768 elements each, values 0..1000000000 built from two
LCG draws -- the high draw shifted up 15 bits, OR the low
draw, modulo 1000000001 -- about 1.7 million elements in
all). Every implementation prints `100 random cases:
checksum 325106870`.

BENCHTAB

Measured by hand under the build lock (load average about 1.5; mins in parentheses), medians of 5 runs after warmup, Python 3: Kara 63.2 ms (61.4), Rust 60.0 ms (57.9), C 69.4 ms (66.2), Python 5338 ms. Generation is inside the timed region for every implementation.

The Go mirror is written but untested -- no Go toolchain on
this machine.
