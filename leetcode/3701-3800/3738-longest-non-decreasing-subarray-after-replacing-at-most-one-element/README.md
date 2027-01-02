# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

Given an integer array `nums`, replace at most one
element with any integer, then return the length
of the longest non-decreasing subarray of the
modified array.

```
nums = [1, 2, 3, 1, 2] -> 4
  (replace the 1 at index 3, e.g. with 3)
nums = [2, 2, 2, 2, 2] -> 5
  (already non-decreasing; replace nothing)
```

This is a public problem (Medium, per the kata
assignment). The statement, examples and
constraints above are as supplied with the kata
assignment on 2027-01-02: `n <= 10^5`, `|nums[i]|
<= 10^9`. The official statement page was not read
directly here, so nothing beyond those supplied
facts is claimed; in particular no other examples
are asserted. Each arm takes `nums: ref Vec[i64]`
and returns `i64` (the Solution arm as `Solution.l
ongest_non_decreasing_after_replacement`, the
brute arm as
`longest_non_decreasing_after_replacement_brute`).
Outside the constraints, an empty array answers 0
in every arm.

The replacement is best thought of as sitting
inside the subarray it helps: a subarray that can
be made non-decreasing by replacing one of its
elements. The trap is counting descents. One
descent is not always fixable: `[2, 3, 1, 2]` has
a single descent yet answers 3, not 4, because
replacing the 3 needs a value at most 1 and at
least 2, and replacing the 1 needs a value at
least 3 and at most 2. Joining the runs on both
sides of the replaced slot is possible exactly
when the neighbours around the slot are compatible
(`nums[i - 1] <= nums[i + 1]`); otherwise the
replacement extends only one side, which still
matters (`[1, 2, 3, 0]` answers 4 by replacing the
last element). Equal neighbours join, since the
subarray only needs to be non-decreasing.

## Approaches

The star arm builds prefix and suffix non-
decreasing runs (`left[i]`, the run ending at `i`;
`right[i]`, the run starting at `i`) and tries
every index as the replaced element: join both
neighbouring runs plus the slot when the
neighbours are compatible, else extend the longer
side by the slot. The Solution arm is a rolling DP
over subarrays ending at `i` with three states --
`keep0` (replacement unused), `keep1` (replacement
used before `i`, last value fixed at `nums[i]`)
and `replaced` (replacement spent exactly at `i`,
last value still free) -- because a free last
value and a fixed last value extend differently:
extending yesterday's `replaced` state needs
`nums[i - 2] <= nums[i]`. The brute arm
transcribes the definition: for every replaced
index and every candidate value taken from the
array itself, build the modified array and measure
its longest non-decreasing run; candidate values
from the array suffice, since an optimal
replacement can always be moved to a neighbour's
value (the left neighbour for an interior slot,
the sole neighbour at a subarray end, its own
value when the replacement goes unused). The
differential oracle enumerates every subarray and
every choice of replaced index inside it (plus a
sentinel for no replacement), accepting the
subarray when every adjacent pair not touching the
replaced index is non-decreasing and the
neighbours around an interior replaced index are
compatible.

| file | mechanism |
|---|---|
| `longest_non_decreasing_subarray_after_replacing_at_most_one_element.kara` ★ | prefix/suffix non-decreasing runs, every index tried as the replaced slot, join both sides when neighbours are compatible else extend one side; `O(n)` time, `O(n)` space |
| `longest_non_decreasing_subarray_after_replacing_at_most_one_element_solution.kara` | rolling DP with keep0 / keep1 / replaced-here states ending at each index; `O(n)` time, `O(1)` space |
| `longest_non_decreasing_subarray_after_replacing_at_most_one_element_brute.kara` | literal: every replaced index and candidate value from the array, longest run of the modified array; `O(n^3)` |
| `differential.kara` | three arms against a subarray-enumeration oracle; structured cases, every array of length 0..6 over {0, 1, 2, 3}, every array of length 0..7 over {-1, 0, 2}, 200 big cases, 1000 random cases, scale cases |

Idiomatic probing notes. Short-circuit `or` with
index guards (`i == 0 or i == n - 1 or nums[i - 1]
<= nums[i + 1]` does not evaluate the out-of-range
side), `Vec` push and indexed assignment, `while`
loops, `struct Solution {}` with `impl Solution`,
parenthesised `or` inside `and`, and
`nums.clone()` with indexed assignment were probed
with `karac check` and runs and work as written.
The kata needed no workaround (classification:
none).

Mend probing notes. There is no `karac mend`
subcommand in this karac (kara-wt-kata, checked
`--help` 2027-01-02); the mend loop here is `karac
check --output=json` plus `karac fix` on copies of
the star arm in `/tmp` with likely user mistakes
introduced. Three probes were run. (1) Python-
style `len(nums)` for `nums.len()`: `error[E0100]:
undefined name 'len': 'len' is a method:
'v.len()'`, with a machine-applicable fix; `karac
fix` applies it and the fixed copy checks and runs
byte-identical. (2) Python `elif l > r`:
`error[E0001]: 'elif' is Python: Kara writes 'else
if'`, with a machine-applicable fix; `karac fix`
applies it and the fixed copy checks and runs
byte-identical. (3) Python `left.append(left[i -
1] + 1)` for `left.push(...)`: misdiagnosed as the
list form -- `error[E0236]: there is no
'Vec.append': write 'a.extend(b)'` plus
`error[E0200]: Vec.append expects a 'Vec[T]' with
the same element type, found 'i64'` -- and the
machine-applicable fix rewrites it to
`left.extend(left[i - 1] + 1)`, which still fails
`karac check` (`extend` takes an owned iterable of
`i64`; `i64` is not one), so `karac fix` exits
non-zero leaving a broken copy. The simple-name
form `left.append(x)` is diagnosed correctly with
a `push` fix (kata 3731 recorded that form
working), so the gap is specific to a scalar
expression argument: the append diagnostic should
branch on the argument's type, which E0200 already
knows is `i64`, and offer the `push` rewrite. Gaps
filed: none (coordinator files); duplicate: none
found by searching kata READMEs for this mend
outcome -- kata 3731's `append(x)` probe is the
working simple-name form, not this one (checked
2027-01-02); unfiled: the `append(<scalar
expression>)` misdiagnosis above.

All three arms print the same 3 lines: the
structured cases `4 5 3 4 2 1 2 2 4 6 0 4 4 3 3 3
6 6 4 2`, a big case of 200 generated arrays (n =
20, values in -5..5 from one LCG draw per value;
LCG seed 3738; answers range 4..11) (`big case:
checksum 838813991`), and 1000 random cases (n in
1..10, values in -4..4, seed fresh; 315 cases have
n >= 8) (`1000 random cases: checksum 55500300`).
The checksum fold is `((check * 131 + ans) %
1000000007 + 1000000007) % 1000000007`, so every
language agrees. `longest_non_decreasing_subarray_
after_replacing_at_most_one_element.py` mirrors
the star arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the subarray-enumeration oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `0 <= answer <= n`; `answer >= 1` for `n >= 1`, `answer >= 2` for `n >= 2`, and `answer == n` for `n <= 2` |
| P6 | the supplied examples and structured cases: 4, 5, 3, 4, 2, 1, 2, 2, 4, 6, 0, 4, 4, 3, 3, 3, 6, 6, 4, 2 |
| P7 | every array of length 0..6 over {0, 1, 2, 3} and every array of length 0..7 over {-1, 0, 2}, against the oracle |
| P8 | the 200 big cases fold to 838813991, answers ranging 4..11 (oracle-checked) |
| P9 | the 1000 random cases fold to 55500300 |
| P10 | 315 of the random cases have n >= 8 |
| P11 | the star arm is deterministic |
| P12-P15 | scale: 100000 copies of 7 with a single 1 in the middle answer 100000 (star and Solution), a strictly decreasing array of length 100000 answers 2 (star and Solution), 40 copies of 7 with a 1 in the middle answer 40 (brute), and the oracle on `[2, 3, 1, 2]` answers 3 |

All 70,874 checks pass: `1000 cases: checksum
55500300, 70874 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the star arm on 3000 cases
generated in the loop, each 1024 values in 0..7
(one LCG draw per value), LCG seeded 3738
continuing across cases; generation is inside the
timed region. Every implementation prints `3000
cases: checksum 941806373`, verified on Kara, Rust (with and
without overflow checks), C and Python;
Go untested, no Go toolchain here.
`bench.sh` is generated by
`scripts/new-bench.sh` and is executable.

BENCHTAB

Measured whole-process medians (kara-build.sh lock, KARAC_AUTO_PAR=0, warmup + median of 5, Python median of 3, load ~1.0; relative only, sinks identical kara/rust/rust-overflow/c/python; Go untested, no Go toolchain):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 81 ms |
| Rust (`rustc -O`) | 81 ms |
| Rust (`rustc -O`, overflow-checks) | 81 ms |
| C (`clang -O3`) | 68 ms |
| Go (seq) | untested |
| Python 3 | 2.28 s |
