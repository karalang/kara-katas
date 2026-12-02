# 3173. Bitwise OR of Adjacent Elements

Given an array `nums` of length `n`, return an array `answer` of length
`n - 1` such that `answer[i] = nums[i] | nums[i + 1]`, where `|` is the
bitwise OR operation.

```
nums = [1, 3, 7, 15]  ->  [3, 7, 15]
nums = [8, 4, 2]      ->  [12, 6]
nums = [5, 4, 9, 11]  ->  [5, 13, 11]
```

**Constraints:** `2 <= nums.length <= 100`, `0 <= nums[i] <= 100`.

## Approaches

Each answer is one OR of two neighbours; the arms differ in how the
neighbours are paired.

| file | mechanism |
|---|---|
| `adjacent.kara` ★ | an index loop pushing `nums[i] \| nums[i + 1]` for every `i` before the last. O(n) |
| `adjacent_windows.kara` | every run of two from `windows(2)`, ORed through `map`. O(n) |
| `adjacent_zip.kara` | the values zipped with themselves one step on (`skip(1)`), the zip ending with the shorter side. O(n) |
| `adjacent_bits.kara` | the answers built one bit at a time over the 7 bits a value up to 100 can have, a bit added where either neighbour has it. O(7 n) |
| `adjacent_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.windows(2).map(\|w\| w[0] \| w[1]).collect()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and one
more (two zeros); 100 values alternating 85 and 42, whose 99 ORs are
all 127; then 20000 random arrays of 2 to 100 values of 0 to 100, the
constraints' most, every OR folded into a checksum. `adjacent.py`
mirrors the ★ arm, and its output is byte-identical.

```
[[3, 7, 15], [12, 6], [5, 13, 11], [0]]
99 ORs of 85 and 42, all 127: true
20000 random arrays: ORs sum 79323832, checksum 598256017
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each `i` before the last, the OR of `nums[i]` and
`nums[i + 1]` is built bit by bit from its definition, a power of two
counted in when either value, divided down to that bit, is odd. It
draws 2000 random arrays of 2 to 12 values of 0 to 100, all before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the answer reversed |
| P3 | the array written twice: the answer, the OR of the last and the first, and the answer again |
| P4 | every value halved, rounding down: every OR halved the same way |
| P5 | `n - 1` ORs, each at least the larger of its two values and at most their sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, ORs sum 964145: checksum
400421683, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same OR built
from powers of two, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

P4 first doubled every value, and the bits arm failed it on 1782
arrays: it looks only at the 7 bits that values up to 100 can have, and
doubled values reach 200, outside the constraints. Halving keeps every
value inside them.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last pair left out | P1 2000, P2 1805, P3 2000, P5 2000, P6 2000 |
| M2 | ★: XOR taken for OR | P1 1961, P3 1614, P5 1843, P6 1961 |
| M3 | windows: each value ORed with itself | P1 1982, P2 1997, P3 1718, P5 1871, P6 1982 |
| M4 | windows: the first pair skipped | P1 2000, P2 1805, P3 2000, P5 2000, P6 2000 |
| M5 | zip: each value paired with the one two on | P1 2000, P3 2000, P5 2000, P6 2000 |
| M6 | zip: the pair added, not ORed | P1 1961, P3 1614, P4 1331, P6 1961 |
| M7 | bits: bit 6 (64) never looked at | P1 1782, P3 1195, P4 1782, P5 1782, P6 1782 |
| M8 | bits: a bit kept only when both have it | P1 1997, P3 1976, P5 1997, P6 1997 |
| M9 | solution: each later value ORed with itself | P1 1974, P2 1997, P3 1759, P5 1861, P6 1974 |
| M10 | solution: the answer handed back reversed | P1 1801, P5 1717, P6 1801 |

## Benchmarks

The bench runs the ★ arm on 40000 arrays of 100 values of 0 to 100,
the constraints' most, all drawn before any is answered, each answered
6 rounds over, in all five languages. Every implementation prints
`40000 arrays of 100 values, 6 rounds: ORs sum 1900393662, checksum
235301159`.

BENCHTAB

## Verification

All five arms print the same output as `adjacent.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 10 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<i32>` became `Vec[i32]`; `.windows(2)`
gained `.into_iter()` before `.map`, since Kāra's `windows` returns a
`Vec` of runs rather than an iterator; and in the glue `|&x|` lost its
`&` and `Solution::` became `Solution.`. The `as i32` and `as i64`
casts in the glue were kept as written.
