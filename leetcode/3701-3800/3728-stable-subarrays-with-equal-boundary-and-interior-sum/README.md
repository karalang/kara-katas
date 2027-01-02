# 3728. Stable Subarrays With Equal Boundary and Interior Sum

Given an integer array `capacity`, a
subarray `capacity[l..r]` is stable
if its length is at least 3 and its
first and last elements are each
equal to the sum of all elements
strictly between them. Return the
number of stable subarrays.

```
capacity = [9,3,3,3,9] -> 2
capacity = [1,2,3,4,5] -> 0
capacity = [-4,4,0,0,-8,-4] -> 1
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`3 <= capacity.length <= 10^5` and
`-10^9 <= capacity[i] <= 10^9`. Each
arm takes `capacity: ref Vec[i64]` and
returns `i64` (Solution as
`Solution.count_stable_subarrays`,
brute as `count_stable_subarrays_brute`).

The traps are counting length-2 pairs
-- adjacent equal elements have an
empty interior, and `[0,0]` answers 0
-- folding a boundary into the
interior sum (with `pref[k]` the sum
of the first `k` elements the interior
is `pref[r] - pref[l + 1]`, not
`pref[r] - pref[l]`), and overflow:
prefix sums reach `10^14` and 100000
zeros are stable for every pair at
distance at least 2, answering
4999850001, past `i32`. Negative
values are ordinary: `[-4,4,0,0,-8,-4]`
answers 1, and a single interior
element equal to both boundaries
(`[5,5,5]`, `[2,2,2]`) is stable.

## Approaches

Stability rearranges to a pair match:
`capacity[l] == capacity[r]` and
`pref[r] - pref[l + 1] == capacity[l]`,
i.e. `(capacity[r], pref[r]) ==
(capacity[l], capacity[l] +
pref[l + 1])` with `l <= r - 2`. The
star arm sweeps `r` left to right
with a hash map of left-endpoint keys,
inserting `l = r - 2` just before
querying `r`; the two-step delay is
exactly the length-at-least-3 rule.
The Solution arm sorts instead of
hashing: it builds every left entry
`(key, l)` and right entry `(key, r)`,
sorts both, and merge-scans equal-key
runs with an advancing pointer that
counts left entries with `l <= r - 2`
for each `r`. The brute arm
transcribes the definition: for every
pair `(l, r)` with `r >= l + 2` it
re-sums the interior from scratch and
compares against both boundaries. The
differential oracle enumerates the
interior interval `[a..b]` itself,
accumulating its sum as `b` extends
and checking the flanking elements
`capacity[a - 1]` and `capacity[b + 1]`
-- no prefix table, no map, no sort,
no boundary-pair loop.

| file | mechanism |
|---|---|
| `stable_subarrays_with_equal_boundary_and_interior_sum.kara` ★ | prefix sums + delayed-insert hash map of `(value, value + pref[l + 1])` left keys; `O(n)` |
| `stable_subarrays_with_equal_boundary_and_interior_sum_solution.kara` | sort left/right `(key, index)` entries, merge equal-key runs with an `l <= r - 2` pointer; `O(n log n)` |
| `stable_subarrays_with_equal_boundary_and_interior_sum_brute.kara` | definition transcribed, interior re-summed per pair; `O(n^3)` |
| `differential.kara` | three arms against an interior-interval oracle; structured cases, every array of length <= 6 over {-1, 0, 1, 2}, every array of length <= 7 over {-1, 0, 1}, 200 big cases, 1000 random cases, `10^5`-scale cases |

Idiomatic probing notes.
`Map[(i64, i64), i64]` tuple keys with
`counts[key] = counts.get(key)
.unwrap_or(0) + 1`, `sort()` on a
`Vec[(i64, i64, i64)]` ordering
lexicographically, tuple fields
`e.0`/`e.1`/`e.2`, struct `Solution {}`
with `impl Solution`, nested indexed
loops over a `ref Vec[i64]`, and
`shown.join(" ")` were probed with
`karac check` and runs and work as
written. Two neighbouring spellings
also just work (probed in copies):
`Map<(i64, i64), i64>` with angle
brackets checks and runs identical,
and `*counts.entry(key).or_insert(0)
+= 1` counts correctly. The kata
needed no workaround
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in this karac
(kara-wt-bugs-a, checked `--help`
2027-01-01); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three probes were run.
(1) Python `len(capacity)` for
`capacity.len()`: `error[E0100]:
undefined name 'len': `len` is a
method: `v.len()`` with a
machine-applicable edit; `karac fix`
applied it and the copy checks and
runs byte-identical. (2) Python
two-argument dict get,
`counts.get((capacity[r], pref[r]), 0)`
spread over three lines as the star
arm wraps its query: `error[E0202]: a
map's `get` takes the key alone and
returns an `Option`; Python's
`d.get(k, default)` is Kāra's
`d.get(k) ?? default`` -- an exact
diagnosis, but the offered
machine-applicable edit is malformed
for the multiline call (its hint diff
drops the `ans += counts.` prefix),
and `karac fix` refuses: applying it
"would leave mend2.kara with MORE
parse errors than it started with",
file unchanged. The same mistake on
one line gets a correct edit that
`karac fix` applies and that runs
byte-identical, so the defect is in
the edit range for a multiline `get`
call. (3) `counts[key] += 1` for the
increment: checks clean with no
diagnostic, then panics at run time
with `runtime error: key not found`
on the first insert -- the compound
assignment reads the missing key
instead of defaulting it, and nothing
at check time warns or names the
`counts.get(key).unwrap_or(0) + 1`
spelling. Unfiled actionable gap
candidates (no duplicate found in the
prepared kata-gap rows
`ledger-kata-gaps-*.jsonl`, checked
2027-01-01; the nearest row,
B-2026-12-24-8, is about
`entry().or_insert` returning a
detached value, a different trap):
the E0202 fix edit should span the
whole multiline `get` call so
`karac fix` can apply its own
prescription, and `map[key] += 1`
should either default-insert or draw
a diagnostic naming the get-or-default
spelling instead of a bare runtime
panic. Gaps filed: none; duplicate:
none found; unfiled: the multiline
`get` fix-range and `map[key] += 1`
candidates in (2)-(3).

All three arms print the same 3 lines:
the structured cases `2 0 1 1 3 6 2 1
1 1 1 0 1 1 1 0 0 0 1 1`, a big case
of 200 generated length-60 arrays
(values -2..2; LCG seed 3728; answers
range 9..50) (`big case: checksum
758119439`), and 1000 random cases
(length 3..14, values -3..3, seed
fresh; 293 answers nonzero) (`1000
random cases: checksum 20676817`). The
checksum fold is `((check * 131 + ans)
% 1000000007 + 1000000007) %
1000000007`, so every language agrees.
`stable_subarrays_with_equal_boundary_and_interior_sum.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `0 <= answer <= (n - 1)(n - 2) / 2`, and the oracle count is unchanged under reversing the array |
| P6 | the LeetCode examples and structured cases: 2, 0, 1, 1, 3, 6, 2, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1 |
| P7 | every array of length <= 6 over {-1, 0, 1, 2}, and every array of length <= 7 over {-1, 0, 1} |
| P8 | the 200 big cases fold to 758119439, answers ranging 9..50 |
| P9 | the 1000 random cases fold to 20676817 |
| P10 | 293 of the random answers are nonzero |
| P11 | the star arm is deterministic |
| P12-P15 | constraint scale: 100000 zeros answer 4999850001 (star), the same through the Solution arm, 300 zeros answer 44551 (brute), and `[1000000000, 500000000, 500000000, 1000000000]` answers 1 (oracle through `check_case`) |

All 60,800 checks pass: `1000 cases:
checksum 20676817, 60800 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 5000
cases generated in the loop, each a
length-200 `capacity` with values
-3..3, LCG seeded 3728 continuing
across cases; generation is inside the
timed region. Every implementation
prints `5000 cases: checksum
229114336`, verified on Kara
(`karac check` and `karac run`), Rust
(with and without overflow checks), C
and Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2027-01-01 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~3 from parallel workers, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 418 ms |
| Rust (`rustc -O`) | 167 ms |
| Rust (`rustc -O`, overflow-checks) | 169 ms |
| C (`clang -O3`) | 68 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.28 s |
