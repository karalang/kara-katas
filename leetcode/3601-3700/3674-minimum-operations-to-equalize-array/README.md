# 3674. Minimum Operations to Equalize Array


You are given an integer array `nums` of length
`n`. In one operation, choose any subarray
`nums[l...r]` (`0 <= l <= r < n`) and replace
each element in that subarray with the bitwise
AND of all elements in that subarray. Return the
minimum number of operations required to make
all elements of `nums` equal.

```
nums = [1, 2] -> 1
nums = [5, 5, 5] -> 0
```

In the first example, choosing `nums[0...1]`
replaces both elements with `1 AND 2 = 0`, giving
`[0, 0]` in 1 operation. In the second, `[5, 5,
5]` already has all elements equal, so 0
operations are required.

This is a public (Easy) problem; the statement,
examples and constraints above were verified
against the LeetCode problem page. The constraints
are `1 <= n == nums.length <= 100` and `1 <=
nums[i] <= 10^5`. Each arm is `fn
min_operations(nums: ref Vec[i64]) -> i64` (the
solution arm as `Solution.min_operations`; the
brute arm as `min_operations_brute`). The arms
also answer the empty array, outside the
constraints, with 0.

The whole problem is noticing that one operation
on the whole array replaces every element with
the AND of the whole array, so the array is
always equalized in at most one operation and
the answer is 0 or 1. Everything below is a
different way of deciding which: whether the
array starts out with all elements equal, or,
for the brute arm, whether some single subarray
operation equalizes it.

## Approaches


The star arm decides from the extremes: the
smallest and largest elements coincide exactly
when every element is the same, so equal extremes
answer 0 and differing extremes answer 1, with
both extremes always scanned for and no early
exit. The Solution arm anchors on the first
element instead: the array starts out equal
exactly when no element differs from `nums[0]`,
and its `any` scan stops at the first such
element. The brute arm is the statement
literally: 0 when the array already has all
elements equal, otherwise every choice of
subarray `nums[l..=r]` is tried in turn -- the
array cloned, the AND of the chosen subarray
computed and written back over it, the result
tested for all elements equal -- and the first
choice that equalizes answers 1; the whole array
is one of the choices and always equalizes, so
the search always succeeds. The differential
checks all three against an independent oracle
that folds the whole array with bitwise AND from
-1 and with bitwise OR from 0, which agree
exactly when every element has the same bits.

| file | mechanism |
|---|---|
| `min_operations.kara` ★ | extremes: smallest and largest elements compared, equal answering 0 and differing 1, both always scanned; `O(n)` time, `O(1)` extra space |
| `min_operations_solution.kara` | the Solution template's arm: `any` element differing from `nums[0]` answers 1, otherwise 0, stopping at the first difference; `O(n)` time, `O(1)` extra space |
| `min_operations_brute.kara` | literal definition: every subarray choice tried on a clone, its AND written back and the result tested all-equal; `O(n^3)` time, `O(n)` extra space |
| `differential.kara` | the three arms against an independent oracle (whole-array AND fold from -1 against OR fold from 0 -- no extremes, no first-element anchor, no subarray enumeration), twenty-four properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `nums.iter().min() ?? 0`
and `nums.iter().max() ?? 0` for the extremes,
`nums.iter().any(|x| *x != nums[0])` with the
closure capturing `nums` and dereferencing each
yielded reference, `nums.clone()` for the brute
arm's trial array with `l + 1..=r` and `l..=r`
inclusive ranges (the first empty when `l == r`),
`replaced[i] = whole_and` for the write-back and
`whole_and & nums[i]` for the bitwise AND, and
in the oracle and properties the `a & *x` and
`o | *x` folds, `nums.clone()` followed by
`sort()` for the sorted copy, `(0..n).rev()`
indexing for the reversed copy, and comparing two
booleans with `(star == 0) == all_equal(nums)`
were all probed with `karac check` and runs and
work as written. No gaps (classification: none).

All three arms print the same 3 lines. The first
line is the two examples plus extras, space-
separated: the examples `[1, 2]` and `[5, 5, 5]`;
the empty array; lone 1 and lone 100000 at the
value ceiling; the equal pair `[7, 7]`; a
differing element at the end `[1, 1, 2]` and at
the start `[2, 1, 1]`; `[6, 10, 15]`, whose
whole AND is 0; `[12, 10]`, whose whole AND is
the non-zero 8, so one operation makes `[8, 8]`;
four equal 8s; the ceiling pair `[100000, 99999]`
and `[1, 100000]`; a differing element last and
first among 3s; powers of two `[2, 4, 8, 16]`;
and the equal `[99999, 99999]` and five equal 9s:
`1 0 0 0 0 0 1 1 1 1 0 1 1 1 1 1 0 0`; a big
case of 200 deterministic cases, case `t` of
length `1 + t % 12` with every element `1 + t %
1000` when `t % 5 == 0` and element `i` equal to
`1 + (37 * t + 53 * i + 17 * t * i) % 100000`
otherwise, 53 of the 200 already having all
elements equal (`big case: checksum 344992653`);
and 1000 random cases from the LCG (seed `3674`:
length uniform in `1..12`, each element uniform
in `1..3`, so duplicates are common and all-equal
cases actually occur -- 90 cases are singletons,
124 have all elements equal, 876 do not, 835
contain a duplicate value, 722 have whole-array
AND 0, and 837 contain a 1) (`1000 random cases:
checksum 495824247`). Every checksum folds each
answer as `check = (check * 131 + ans) %
1000000007`. `min_operations.py` mirrors the ★ arm
and its output is byte-identical.

## Differential


`differential.kara` holds copies of the three arms
and an independent oracle. The oracle shares no
mechanism with any arm: it neither compares the
extremes as in the star arm, nor anchors on the
first element as in the Solution arm, nor tries
every subarray operation as in the brute arm. It
folds the whole array twice, once with bitwise
AND starting from -1 (every bit set) and once
with bitwise OR starting from 0: a bit survives
the AND exactly when every element has it and
appears in the OR exactly when some element has
it, so the two folds agree exactly when every
element has the same bits, and the oracle answers
0 then and 1 otherwise. Cases are 1000 random
cases from the LCG (seed `3674`, the same
generation as the harness), the 200 deterministic
big cases, the structured harness cases, and
degenerate and boundary inputs (the empty array,
singletons, and `[100000, 100000]` at the
ceiling). The checksum folds each oracle answer as
in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, plus `[12, 10]` answering 1 and `[8, 8]` answering 0 |
| P6 | the answer is 0 or 1 |
| P7 | the answer is 0 exactly when all elements are equal |
| P8 | reversing preserves the answer |
| P9 | sorting preserves the answer |
| P10 | appending another copy of the first element preserves the answer |
| P11 | prepending another copy of the last element preserves the answer |
| P12 | appending a value different from the first element forces 1 |
| P13 | a constant triple of the first value answers 0 |
| P14 | scaling every element by 3 preserves the answer |
| P15 | adding 7 to every element preserves the answer |
| P16 | a prefix's answer does not exceed the whole array's |
| P17 | a singleton of the first element answers 0 |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate and boundary inputs, all arms against the oracle |
| P22 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | singletons, all-equal and unequal cases, duplicates, whole-AND-zero cases and cases containing a 1 all actually occur among the random cases (90, 124, 876, 835, 722 and 837) |

All 18,685 checks pass: `1000 cases: checksum
495824247, 18685 checks over 3 arms: 0 failures`.
The checksum folds each oracle answer as in the
harness.

## Benchmarks


The bench runs the ★ arm on 20000 cases generated
in the loop. Each case is 100 elements -- the
length ceiling. The LCG seeded `3674` (`state =
(state * 1103515245 + 12345) % 2147483648`) steps
once per case and continues across cases. When
`(state / 65536) % 4 == 0` every element is the
base value `1 + state % 100000`, so the case
already has all elements equal; otherwise element
`i` is `1 + (state + 37 * i) % 100000`, 100
distinct values in `1..100000`, so the case needs
the one operation -- 4915 of the 20000 cases are
of the all-equal kind. Each case runs the full
star arm: the smallest and largest elements are
scanned for and compared. Generation is inside
the timed region for every implementation. The
sink folds every answer as `check = (check * 131
+ ans) % 1000000007`. Every implementation prints
`20000 cases: checksum 383566216`; that sink was
verified on the Kara bench source (`karac check`
and `karac __mir-run`), the Rust mirror (`rustc
-O`, and the overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The Kara
bench binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac build
--release`); the Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.9-2.0, relative only; sink `20000 cases: checksum 383566216` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 15 ms |
| Rust (`rustc -O`) | 13 ms |
| Rust (`rustc -O`, overflow-checks) | 13 ms |
| C (`clang -O3`) | 7 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.36 s |
