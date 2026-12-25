# 2524. Maximum Frequency Score of a Subarray

Given an integer array `nums` and a positive integer `k`,
consider every subarray of length exactly `k`. The
frequency score of a subarray is the sum over its distinct
values `x` of `x` raised to the frequency of `x` in the
subarray, taken modulo `10^9 + 7`. Return the maximum
frequency score over all length-`k` subarrays -- the maximum
of the scores after the modulo, not before it.
Constraints: `1 <= k <= nums.length <= 10^5`,
`1 <= nums[i] <= 10^6`.

```
nums = [1,1,1,2,1,2], k = 3   ->  5
nums = [1,1,1,1,1,1], k = 4   ->  1
nums = [498999,498999,1], k = 2  ->  499000
```

In the first, the windows score `1`, `3`, `3` and
`2^2 + 1 = 5`. In the second every window is four ones,
scoring `1^4 = 1`. The third is the modulo trap: the first
window scores `498999^2 mod (10^9 + 7) = 258`, so it loses
to the second window's `498999 + 1 = 499000` even though
its unreduced score is far larger. The statement's own
illustration, `[2,5,2,2,5]` scoring `2^3 + 5^2 = 33`, is
in the shown line too. No power is ever formed unreduced:
`x` up to `10^6` raised to a frequency up to `10^5`
overflows any fixed width immediately, so every arm
multiplies modulo `10^9 + 7` at each step, with both
factors below the modulus (the value is reduced first), so
each product stays under about `10^18`, inside `i64`. A
`k` outside `1..=n`, outside the stated constraints,
answers `0` in all arms so the harnesses can exercise it.

Each arm is `fn max_frequency_score(nums: Vec[i64],
k: i64) -> i64` (the solution arm as
`Solution.max_frequency_score`; the brute arm as
`max_frequency_score_brute`).

## Approaches

| file | mechanism |
|---|---|
| `max_frequency_score.kara` ★ | sliding window, score maintained incrementally: frequencies in a `Map`, each slide swaps the leaving and entering values' old contributions `x^old` for `x^new` (skipped when they are equal); powers cached in a `Map[(i64, i64), i64]` keyed by (value, frequency), each built from the cached `x^(f-1)` by one modular multiplication, at most `n` cache entries since a value's cached frequencies are bounded by its total count. O(n) amortized |
| `max_frequency_score_solution.kara` | the Solution template's arm: every window scored from scratch -- `nums.windows(k)`, a fold building the window's frequency `Map` via `entry(x).or_insert(0)`, a second fold over the map summing `x^f` by binary exponentiation, `ans.max(score)`. O(n * k * log k) |
| `max_frequency_score_brute.kara` | the definition literally: every window by its left end; a value is distinct at its first occurrence in the window, its frequency counted by scanning the window, its contribution multiplied out one factor at a time mod `10^9 + 7`. No map, no cache. O(n * k^2), harness keeps n <= 9 |
| `differential.kara` | the three arms against a distinct-list oracle (distinct values collected, counted and raised one multiplication at a time), seven more properties |

Probing notes: the one missing piece is modular
exponentiation sugar -- Kara has plain `pow` on `i64`
(`1000000.pow(2)` checks and runs) but no `pow_mod`, and
the unreduced power leaves `i64` range almost immediately
at these constraints, so every arm writes the modular
multiplication out. Repro: `println((2).pow_mod(10,
1000000007));` fails `karac check` with `error[E0236]: no
method 'pow_mod' on type 'i64'`. Ledger row
B-2026-12-24-11 cites this gap. Everything else
idiomatic works as written: `Map.new()` with a tuple key
`Map[(i64, i64), i64]`, `cache.get((x, f))` matched on
`Some`/`None`, `*m.entry(x).or_insert(0) += 1` inside a
`fold` that threads the map, `entry(..).and_modify(|v| {
*v += 1; }).or_insert(1)` (the closure body must be a
block, not a bare `+=`), `nums.windows(k)` with
`window.iter()`, `freq.iter().fold(0, |acc, (x, f)| ..)`,
`ans.max(score)`, `nums.iter().max()`,
`distinct.iter().any(|y| y == nums[i])`, a tuple return
`(Vec[i64], i64)` for the harness's random case, and the
harness's `map`/`collect`/`join` shown line. One borrow
friction, caught by the checker rather than worked around
silently: in the star arm's `bump`, `let old =
freq.get(x).unwrap_or(0);` holds a borrow of `freq`, so the
later `freq[x] = new;` fails with `error[E0516]: cannot
mutably borrow 'freq' while 'old' still holds a borrow of
it`; taking the copy up front, `let old =
*freq.get(x).unwrap_or(0);`, is the fix the error itself
suggests. The checker also flagged the harness's first
draft `nums.clone()` in the big sweep as a redundant clone
(the parameter only borrows), so the arms pass `nums`
directly.

The three arms print the same 3 lines: the examples above
plus the statement's `[2,5,2,2,5]` illustration, singletons
`1` and the constraint extreme `1000000`, that extreme
squared (wrapping to `999993007`), all-twos, `[3,1,3]` at
full length, a mixed full-length window, the empty array,
`k` past the end and `k = 0`, the extreme at both ends of
a length-2 window, `999999` squared, `k = 1` against
`k = 2` on `[2,3]`, and tens cubed beating a mixed window
(`5 1 499000 33 1 1000000 999993007 8 10 96 0 0 0 1000001
997993008 3 5 1000`); every array of length 1..6 over
`{1, 2, 3}` at every `k` in `1..=n` (`big sweep: 6015
combos, 75760 score in all, checksum 86152925`); and 2000
random cases from the LCG (1..9 elements, `k` in `1..=n`,
values mostly 1..6 with `1000000` and `498999` mixed in so
powers wrap the modulus) (`2000 random cases: 37338109615
score in all, checksum 375780317`). Every checksum folds
in the answer via `(check * 131 + got) % 1000000007`.
`max_frequency_score.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
distinct-list oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the distinct-list oracle |
| P2 | the answer always lands in `0..10^9 + 7` |
| P3 | reversing the array changes nothing |
| P4 | at `k = 1` the answer is the largest element mod `10^9 + 7` |
| P5 | at `k = n` the arms match the oracle on the single whole-array window |
| P6 | appending or prepending an element never lowers the maximum (windows are only added) |
| P7 | an all-ones array scores 1 at every `k` |
| P8 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 247964280,
18000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 random cases from the LCG
(1..32768 elements each, 372054 elements in all, `k`
1..1024 capped at `n` -- 73..1008 as drawn -- values
1..64, so frequencies run high and the power cache is
exercised). Every implementation prints `20 random cases:
checksum 296768263`; that sink was verified identical
across the Kara, Rust (including overflow-checks on), C
and Python mirrors. Generation is inside the timed region
for every implementation, so the numbers are as much about
building the workload from the LCG as about the sliding
window itself. BENCHTAB

Measured by hand under the build lock (load average about 1.8; mins in parentheses), medians of 5 runs after warmup, Python 3: Kara 132.1 ms (131.0), Rust 67.1 ms (66.6), C 35.9 ms (34.7), Python 763 ms -- the Map-heavy sliding window is about 2x Rust. The Go mirror is written but untested -- no Go toolchain on this machine.
