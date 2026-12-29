# 3632. Subarrays with XOR at Least K

You are given an array `nums` of non-
negative integers and a non-negative
integer `k`. Return the number of
contiguous subarrays whose bitwise XOR
of all elements is greater than or
equal to `k`. There is no modulus on
the answer.

This is a Premium (Hard) problem: the
official statement, examples and
constraints sit behind the LeetCode
paywall and could not be read
directly. The statement above, the
examples below and the constraints are
as reported by a public mirror
(https://www.talentd.in/fleetcode/solutions/subarrays-with-xor-at-least-k),
cross-checked for title, difficulty and
method against a second public
listing; treat the examples as
illustrative and mirror-verified --
each was recomputed by the brute arm
and the Python mirror here -- rather
than read from the official page.

```
[3, 1, 2, 3], k = 2  ->  6
[0, 0, 0], k = 0     ->  6
```

In the first example the subarrays
with XOR at least 2 are `[3]` at index
0, `[3, 1]`, the whole array, `[1,
2]`, `[2]` and `[3]` at index 3. In
the second, every subarray XORs to 0,
which meets `k = 0`, and there are six
subarrays.

**Constraints:** `1 <= nums.length <=
10^5`, `0 <= nums[i] <= 10^9`, `0 <= k
<= 10^9`. Each arm is `fn
count_xor_subarrays(nums: ref
Vec[i64], k: i64) -> i64` (the
solution arm as
`Solution.count_xor_subarrays`; the
brute arm as
`count_xor_subarrays_brute`). The
empty array is outside the constraints
but answers 0 in every arm, as the
harness checks.

## Approaches

Write `pref` for the XOR of the
elements so far, starting from the
empty prefix 0. A subarray ending at
the current position XORs to `pref ^
q`, where `q` is the prefix just
before it starts, so both clever arms
count, for each new `pref`, the
earlier prefixes `q` with `pref ^ q >=
k`, then add `pref` to the earlier
set; they differ in how that count is
taken. The star arm keeps the earlier
prefixes in a binary trie over bits 30
down to 0, each node counting how many
prefixes pass through it, and walks
the bits keeping the XOR tied with `k`
so far: where `k` has bit 0, the
branch whose XOR bit is 1 is already
greater and its whole count is taken
while the XOR-bit-0 branch stays tied;
where `k` has bit 1, only the XOR-
bit-1 branch stays tied. Still tied
after bit 0 means the XOR equals `k`,
and that count is taken too. The
Solution arm instead splits the pairs
by the highest bit where `pref ^ q`
first exceeds `k` (plus the equality
case `q = pref ^ k`): at that bit `b`,
`k` has 0, the XOR has 1, and above
`b` the XOR matches `k`, which fixes
`q` at every bit `>= b` and leaves the
lower bits free, so the count is one
lookup in a frequency map of earlier
prefixes truncated to `q >> b` -- one
map per shift `0..30`, each new prefix
inserted at all 31 truncations. The
brute arm is the literal definition:
every start index, the running XOR
extended to every end index, counting
each pair whose XOR reaches `k`, with
no prefix machinery at all. The
differential checks all three against
an independent oracle that carries the
distribution of XORs of subarrays
ending at the previous position as a
frequency map and transforms it by
each new element, sharing no mechanism
with any arm. In every arm the answer
is at most `n * (n + 1) / 2`, about `5
* 10^9` at the ceiling, so `i64` is
required and ample; bits 30..0 cover
the constraints with headroom, since
values and `k` below `2^30` keep every
prefix XOR below `2^30`. Answers can
exceed the checksum modulus, so
checksums reduce the answer modulo
`10^9 + 7` before folding.

| file | mechanism |
|---|---|
| `count_xor_subarrays.kara` ★ | binary trie of earlier prefix XORs over bits 30..0 (parallel `child0` / `child1` / `cnt` arrays); each new prefix queries how many earlier prefixes give XOR at least `k` by the tied-with-`k` bit walk, then inserts; `O(31 * n)` time, `O(31 * n)` space worst case |
| `count_xor_subarrays_solution.kara` | the Solution template's arm: highest-differing-bit decomposition -- equality `q = pref ^ k` plus, for each bit `b` where `k` has 0, one lookup in the frequency map of earlier prefixes truncated to `q >> b`; 31 maps, each prefix inserted at all 31 truncations; `O(31 * n)` expected time, `O(31 * n)` map entries worst case |
| `count_xor_subarrays_brute.kara` | literal definition: every start index, running XOR extended to every end index, counting XORs at least `k`; `O(n^2)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (distribution of ending-subarray XORs as a frequency map, transformed element by element -- no prefix XOR, no trie, no truncated-prefix maps, no start enumeration), twenty-four properties in all, plus the structured harness cases, the 125 constructed grid arrays, an exhaustive sweep of every array of length at most 4 over values 0..3 at every `k` in 0..5, and constraint-scale closed-form cases (star at `n = 10^5`, Solution joining at `n = 10000`) |

Idiomatic probing notes. Parallel
`Vec[i64]` trie arrays with `-1` for a
missing child, `mut ref Vec[i64]`
parameters for the insert helper,
`(value >> b) & 1` bit tests and `pref
^ *v` over `nums.iter()`, a
`Vec[Map[i64, i64]]` built by pushing
`Map.new()` 31 times with
`maps[s][key] =
maps[s].get(key).unwrap_or(0) + 1`
indexed through the vector, `((pref ^
k) >> b) ^ 1` key arithmetic, the
oracle's `Map[i64, i64]` distribution
iterated as `e.0` / `e.1` and
reassigned wholesale each step,
`nums.clone()` in the differential's
append/double helpers, and a
`Vec[Vec[i64]]` harness with a
parallel `ks` vector indexed in
lockstep were all probed with `karac
check` and runs and work as written.
No gaps (classification: none).

All three arms print the same 3 lines.
The first line is the answers of the
two examples above (6, 6) plus extras,
in order: the empty array at `k = 0`;
a lone 0 at `k = 0` and `k = 1`; a
lone 1 at `k = 1` and `k = 2`; a lone
5 at `k = 5` and `k = 6`; the first
example at `k = 0` and `k = 7`; `[1,
2, 3]` at `k = 2`; `[8, 9, 10, 11,
12]` at `k = 3`; a lone `10^9` at `k =
10^9`; two copies of `10^9` at `k = 1`
and `k = 0`; `[7, 7, 7]` at `k = 7`;
`[2, 3, 1]` at `k = 3`; and `[0, 1, 0,
1]` at `k = 1`: `6 6 0 1 0 1 0 1 0 10
0 3 12 1 2 3 4 1 6`; a big case
folding the answers of the 125
constructed arrays `[a, b, c, a ^ b ^
c, a + b]` with `k = (a + 2 * b + 3 *
c) % 9` for `a`, `b` and `c` each in
0..4 (`big case: checksum 257782433`);
and 1000 random cases from the LCG
(seed `3632`: length uniform in 0..8,
each element drawn from the eight
slots `[0, 1, 2, 3, 7, 8, 536870912,
1000000000]`, draw `% 8`, then `k`
drawn from the same slots) (`1000
random cases: checksum 696286679`).
Every checksum folds an answer as
`check = (check * 131 + got %
1000000007) % 1000000007`, reducing
`got` first because answers can exceed
the modulus. `count_xor_subarrays.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: its state is the
frequency map of XORs of subarrays
ending at the previous position; each
new element `x` transforms it (every
old ending XOR `y` becomes `y ^ x`,
and the singleton `[x]` starts
afresh), and the counts of ending XORs
at least `k` are added to the answer
-- no prefix XOR, no trie, no
truncated-prefix maps, no start-index
enumeration. Cases are 1000 random
cases from the LCG (seed `3632`, the
same generation as the harness), the
125 constructed grid arrays, the
structured harness cases, an
exhaustive sweep of every array of
length at most 4 over values 0..3 at
every `k` in 0..5 (341 arrays, 2046
cases), and constraint-scale cases
against closed-form values: the star
arm at the `n = 100000` ceiling
(100000 ones at `k = 1` answering
`2500050000`, the odd-length subarray
count `50000 * 50001`), and the
Solution arm joining at `n = 10000`
(10000 zeros answering `50005000` at
`k = 0`; 10000 ones and 10000 copies
of `10^9` each answering `25005000` at
`k = 1` and `k = 10^9` respectively,
the odd-length count `5000 * 5001`;
the Solution arm's 62 map operations
per element make ceiling-scale
interpreter runs slow, and the brute
arm's `n^2` pairs and the oracle's
ending-XOR map are small-case tools).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, 6 and 6, on the star arm |
| P6 | the answer is between 0 and the total subarray count `n * (n + 1) / 2` |
| P7 | at `k = 0` every subarray counts |
| P8 | at `k = 2^30` nothing counts, every value (hence every subarray XOR) being below `2^30` |
| P9 | raising `k` by 1 can only lose subarrays |
| P10 | appending an element keeps every old subarray and adds at most `n + 1` new ones |
| P11 | prepending an element keeps every old subarray and adds at most `n + 1` new ones |
| P12 | reversing the array changes nothing |
| P13 | doubling every value and `k` changes nothing |
| P14 | singleton bounds: elements at least `k` are counted subarrays, elements below `k` are uncounted ones |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 125 constructed grid arrays, all arms against the oracle, folding to the harness big checksum |
| P17 | exhaustive: every array of length at most 4 over values 0..3, at every `k` in 0..5, all three arms against the oracle |
| P18 | constraint scale: 100000 ones at `k = 1` answering `2500050000` (star); 10000 zeros at `k = 0`, 10000 ones at `k = 1` and 10000 copies of `10^9` at `k = 10^9` at their closed-form values (star and Solution), with the `k = 1` zeros and `k = 2` ones answering 0 on the star arm |
| P19 | doubled values at the odd threshold `2 * k + 1` count what the original values count at `k + 1` |
| P20 | doubling the array can only help |
| P21 | each generated case is in the valid domain: length at most 8, values and `k` from the drawn slots |
| P22 | the star arm is deterministic |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | zero, positive and above-one answers all actually occur among the random cases |

All 19,490 checks pass: `1000 cases:
checksum 696286679, 19490 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 10
queries, each an array of 20000 values
(a fifth of the constraint ceiling,
scaled down because the trie walk is
62 node steps per element) generated
in the loop from the LCG seeded `3632`
(`state = (state * 1103515245 + 12345)
% 2147483648`, draw `state / 65536`),
continuing across queries. Each query
first draws its `k`, then its values,
every one of them `(draw * 32768 +
draw) % 1000000000` from two draws, so
`k` and the values span the full
constraint range and the answers run
near `10^8`, past the checksum
modulus. Generation is inside the
timed region for every implementation.
The sink folds every answer as `check
= (check * 131 + got % 1000000007) %
1000000007`, reducing `got` first.
Every implementation prints `10 cases:
checksum 280925565`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`cc -O2` and `clang -O3`) and the
Python mirror. The Kara bench binary
is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~1.3-1.7, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 144 ms |
| Rust (`rustc -O`) | 212 ms |
| Rust (`rustc -O`, overflow-checks) | 209 ms |
| C (`clang -O3`) | 132 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.50 s |
