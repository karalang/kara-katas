# 3595. Once Twice

You are given an integer array `nums`. In
this array exactly one element appears
once, exactly one element appears twice,
and all other elements appear exactly three
times. Return an integer array of length
2, where the first element is the one that
appears once and the second is the one
that appears twice. Your solution must run
in `O(n)` time and `O(1)` space.

```
nums = [2,2,3,2,5,5,5,7,7] -> [3,7]
nums = [4,4,6,4,9,9,9,6,8] -> [8,6]
```

In the first example `3` appears once and
`7` appears twice, while `2` and `5` each
appear three times. In the second, `8`
appears once and `6` appears twice, while
`4` and `9` each appear three times.

**Constraints:** `3 <= nums.length <=
10^5`, `-2^31 <= nums[i] <= 2^31 - 1`,
`nums.length` is a multiple of 3, and
exactly one element appears once, one
appears twice, and all others appear three
times. Each arm is `fn once_twice(nums:
ref Vec[i64]) -> Vec[i64]` (the solution
arm as `Solution.once_twice`; the brute
arm as `once_twice_brute`), values carried
in `i64` but always inside the `i32`
range, so `-2^31` is an ordinary value and
its 32-bit pattern `2147483648` fits
comfortably. The two exceptional values
are necessarily distinct, which every arm
relies on to tell them apart. Inputs
outside the stated domain are not part of
the problem; where an arm has a natural
fallback it is noted in its file (the star
and Solution arms answer `[0,0]` when no
bit differs, the brute arm leaves a
missing frequency's slot at `0`).

## Approaches

Count bits modulo 3. A value appearing
three times contributes a multiple of 3 to
the count of every bit position, so modulo
3 only the exceptional values survive: at
a bit where the once value `a` has a 1 and
the twice value `b` has a 0 the count is
`1 mod 3`, where `b` alone has the bit it
is `2 mod 3`, and where `a` and `b` agree
-- both 0, or both 1 contributing
`1 + 2 = 3` -- it is `0 mod 3`. So one
mod-3 pass reveals exactly the bits where
`a` and `b` differ, and which of them has
each such bit, but not the bits where they
agree. Since `a != b` some bit differs;
splitting the array on one differing bit
puts `a` and `b` on opposite sides with
every thrice value intact on a single
side, and on each side the lone
exceptional value (one or two copies,
everything else thrice) is recovered
outright by the same modulo-3 reading.
The star arm keeps the modulo-3 counts
implicitly in two masks, the Solution arm
keeps them as 32 explicit counters, and
the brute arm never looks at bits at all,
counting frequencies directly. All bit
work is on 32-bit patterns (`value &
4294967295`), converted back by
subtracting `2^32` when the sign bit is
set, so negative values need no special
case.

| file | mechanism |
|---|---|
| `once_twice.kara` ★ | two-mask modulo-3 automaton (`ones`/`twos` for bits at count 1 / 2 mod 3) to find a bit where the exceptional values differ, split the array on that bit, rerun the automaton per side and read each side's exceptional value off as `ones \| twos`; two passes, `O(n)` time, `O(1)` space |
| `once_twice_solution.kara` | the Solution template's arm: 32 explicit per-bit counters -- a count mod 3 of 1 or 2 marks a differing bit (and which value has it), then per-side recounts rebuild each exceptional value bit by bit with `\|=` where the side's count is not divisible by 3; no mask automaton; `O(32n)` time, `O(1)` space |
| `once_twice_brute.kara` | the statement literally: for each first occurrence, count that value's occurrences by a full scan; the value counted once is the first answer, the value counted twice the second; no bits, nothing modulo; `O(n^2)` time, `O(1)` space |
| `differential.kara` | the three arms against an independent oracle (sort a copy and read run lengths of equal values -- no bit masks, no per-bit counters, no frequency scans), eighteen properties in all, and an exhaustive sweep of every choice of distinct once/twice/thrice values in `-3..3` in three orderings plus the structured harness cases |

Idiomatic probing notes. Bitwise `&`, `|`,
`^`, `~`, `<<` and `|=` on `i64` all
checked and ran as written in a probe,
including masking `-2147483648` to its
pattern `2147483648` and building that
pattern with `u |= 1 << 31`; `Vec.filled
(32, 0)` builds the counter tables,
`Vec[i64]` compares with `==`
elementwise, `sort()` orders a copy for
the oracle, and an answer pair prints as
`f"[{parts.join(",")}]"` over
`got.iter().map(|x| f"{*x}").collect()`.
No silent workarounds were needed.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (`[3,7]`, `[8,6]`) plus
extras, in order: `[5,7,7]` (the minimum
length, no thrice value, `[5,7]`);
`[0,0,1]` (`[1,0]`, a zero twice value);
`[-1,-1,-2]` (`[-2,-1]`); the two `i32`
extremes in both roles
(`[-2147483648,2147483647]` and
`[2147483647,-2147483648]`); both
exceptional values negative, sharing the
high bits (`[-5,-9]` with `-1` thrice); a
pair differing only in the sign bit
(`[0,-2147483648]` with `123` thrice); a
pair differing only in the low bit
(`[8,9]` with `100` thrice); a pair
sharing thirty low bits
(`[1073741823,1073741822]` with `-7`
thrice); `[42,-42]` with two thrice
values; `[1,2]` with both `i32` extremes
thrice; `[-2147483647,2147483646]` with
`0` thrice; `[-100,100]` with `1`, `2`
and `3` thrice; and `[0,-3]` with `3`
thrice:
`[3,7] [8,6] [5,7] [1,0] [-2,-1]
[-2147483648,2147483647]
[2147483647,-2147483648] [-5,-9]
[0,-2147483648] [8,9]
[1073741823,1073741822] [42,-42] [1,2]
[-2147483647,2147483646] [-100,100]
[0,-3]`;
a big case folding the answer for every
choice of distinct once, twice and thrice
values in `-4..4` (504 arrays, each
`[t,a,b,t,b,t]`) (`big case: checksum
355483573`); and 1000 random cases from
the LCG (seed `3595`: 1..8 thrice groups,
the distinct values an arithmetic
progression `start + k * step` with
`start` in `[-1000,1000] * 1000003` and
`step` in `[1,997] * 7919`, so values
reach about `10^9` in magnitude with both
signs, the first value once, the second
twice, the rest thrice, the array shuffled
by Fisher-Yates from the same LCG) (`1000
random cases: checksum 894965697`). Every
checksum folds an answer pair as `check =
(check * 131 + 3) % 1000000007` and then,
for each value, `check = (check * 131 +
(value & 4294967295) % 1000000007) %
1000000007`, the mask making negative
values fold by their 32-bit pattern.
`once_twice.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it sorts a copy of the input and reads the
run lengths of equal values off the sorted
order, the run of length 1 being the first
answer and the run of length 2 the second.
No bit masks, no per-bit counters, and no
first-occurrence frequency scans. Cases
are 1000 random cases from the LCG (seed
`3595`, the same generation as the
harness), plus an exhaustive sweep of
every choice of distinct once, twice and
thrice values in `-3..3` in three
orderings, the structured harness cases,
degenerate extremes, and the `n = 99999`
ceiling, each checked on all three arms
where applicable (the brute arm is not fed
the ceiling).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `[3,7]` and `[8,6]`, on the star arm |
| P6 | the answer is a pair of distinct values occurring exactly once and exactly twice in the input |
| P7 | removing one copy of the once value and both copies of the twice value leaves every remaining value occurring a multiple of 3 times |
| P8 | reversing the input leaves the answer unchanged |
| P9 | adding three copies of a fresh value (`2000000000`, above every generated value) leaves the answer unchanged |
| P10 | negating every value negates the answer |
| P11 | xoring every value's 32-bit pattern with a constant xors the answer patterns with the same constant |
| P12 | shifting every value by a constant shifts the answer by the same constant |
| P13 | no arm mutates the caller's `nums` |
| P14 | each generated case is in the valid domain: length a multiple of 3 between 3 and 27, values inside the `i32` range |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every choice of distinct once, twice and thrice values in `-3..3`, in three orderings, all arms against the oracle |
| P17 | the structured harness cases, all arms against the oracle |
| P18 | degenerate inputs (minimum length, `i32` extremes in both roles, pairs differing only in the sign bit or only in the low bit) answer correctly on the star and Solution arms; at the `n = 99999` ceiling (once `-2^31`, twice `2^31 - 1`, thrice values `0..33331`) both recover the pair |

All 14,950 checks pass: `1000 cases:
checksum 894965697, 14950 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer pair as in the harness.

## Benchmarks

The bench runs the ★ arm on 200 cases of
`n = 30000` generated in the loop: for
case `c` the once value is `-1500000000 +
c`, the twice value is `1500000000 - c`,
and 9999 thrice values `i * 100003 -
500000000 + 17 * c` for `i` in `0..9999`
(a range disjoint from both exceptional
values) are interleaved by thirds --
`value(i)`, `value(i + 3333 mod 9999)`,
`value(i + 6666 mod 9999)` -- so the three
copies of each thrice value sit a third of
the array apart. Generation is inside the
timed region for every implementation. The
sink folds every answer pair as `check =
(check * 131 + 3) % 1000000007` and then,
per value, `check = (check * 131 + (value
& 4294967295) % 1000000007) % 1000000007`.
Every implementation prints `200 cases:
checksum 384316170`; that sink was verified on
the Kara bench source (via `karac
__mir-run`), the Rust mirror (`rustc -O`,
and the overflow-checks twin), the C
mirror (`clang -O3`) and the Python
mirror. The Go mirror is untested, no Go
toolchain. The C mirror uses a fixed-size
stack array reused across cases, where the
other mirrors allocate a fresh list per
case, so its time is not like-for-like on
allocation.

BENCHTAB

Measured by hand under the build lock
(load about 2.4 before and 1.5 after,
sibling work on the same VM, so medians
are soft), one warmup then medians of 5
whole-process runs (Python 3): Kara 36 ms,
Rust 36 ms (36 ms overflow-checks), C 30
ms, Python 12026 ms. Sinks identical
across Kara/Rust/C/Python; Go mirror
untested, no Go toolchain.
