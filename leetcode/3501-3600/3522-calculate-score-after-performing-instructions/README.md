# 3522. Calculate Score After Performing Instructions

You are given two arrays, `instructions`
and `values`, both of size `n`. Start at
index `i = 0` with `score = 0` and
repeatedly perform the instruction at
`i`:

- If `instructions[i]` is `"add"`, add
  `values[i]` to the score and move to
  `i + 1`.
- If `instructions[i]` is `"jump"`, move
  to `i + values[i]` without changing
  the score.

Stop when `i` moves out of bounds or
reaches an instruction that has already
been executed (that instruction is not
executed again). Return the score.

```
instructions = ["jump","add","add","jump","add","jump"]
values       = [2,1,3,1,-2,-3]      -> 1
instructions = ["jump","add","add"]
values       = [3,1,1]               -> 0
instructions = ["jump"], values = [0] -> 0
```

**Constraints:** `1 <= n <= 10^5`;
`instructions[i]` is `"add"` or `"jump"`;
`-10^5 <= values[i] <= 10^5`. Each arm is
`fn calculate_score(instructions: ref
Vec[String], values: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.calculate_score`; the brute arm
as `calculate_score_brute`), keeping
LeetCode's own method name
(`calculateScore`) for the question. The
score fits easily in `i64`: at most `n`
adds of at most `10^5` each.

## Approaches

Every instruction executes at most once
-- the walk stops instead of re-executing
-- so the executed path has at most `n`
steps and the only question is how the
"already executed" test is represented.
The three arms answer that three
different ways, and also differ in
whether the instruction strings are
consulted during the walk at all.

| file | mechanism |
|---|---|
| `calculate_score.kara` ★ | direct simulation: a `Vec[bool]` visited flag per instruction, the string compared at each step; O(n) time, O(n) space |
| `calculate_score_solution.kara` | the Solution template's arm: the program precompiled as a functional graph -- `next` / `gain` arrays built once from the strings -- then a plain path walk over the graph with a `Set[i64]` of visited nodes, no string looked at again; O(n) time, O(n) space |
| `calculate_score_brute.kara` | the statement literally: executed indices kept in a plain `Vec[i64]` list, rescanned linearly before every step to test for a repeat; no flags, no set; O(n^2) time in the path length, O(n) space |
| `differential.kara` | the three arms against an independent oracle (next-pointer + gain arrays walked with a step-number `Map[i64, i64]`), thirteen more properties |

Idiomatic probing notes. Everything was
written idiomatically first and worked as
written: `instructions[i] == "add"` on a
`Vec[String]`, `Vec.filled(n, false)` for
the visited flags, `Set.new()` with
`contains` / `insert` for the Solution
arm, `Map.new()` with `contains_key` /
`insert` for the oracle's step numbers,
`path.contains(end)` and
`values.iter().sum()` in the properties,
and harness cases as
`Vec[(Vec[String], Vec[i64])]` read as
`c.0` / `c.1`. (One probe that did fail,
for the record: `vals.sum()` on a
`Vec[i64]` is
`error[E0236]: no method 'sum' on a
collection: 'sum' is an iterator method,
so write '.iter().sum()'` -- the
diagnostic names the fix, and the
differential uses `.iter().sum()`.) No
silent workaround is hidden anywhere.

All three arms print the same 3 lines:
the three examples above plus
`(["add"], [5])`, `(["add"], [-7])`,
three adds `[1, 2, 3]`, a jump below 0,
a jump onto an add, a jump exactly past
the end, an add / jump-back cycle, a
jump skipping an add, a two-jump cycle
back to the start, adds then a jump back
to the start, a jump landing on an add
then revisiting the jump, `add 0` then
`jump 0`, two negative adds, a jump
chain that cycles without adding, and an
add / jump / add / jump cycle, in order:
`1 0 0 5 -7 6 0 10 0 4 10 0 3 5 0 -7 0 5`;
a big case, `n = 3000` mostly `"add"`
with value `((i * 37) % 11) - 5` and
every 97th instruction (`i % 97 == 96`) a
`"jump"` of +2 skipping one instruction,
so the path executes almost all 3000
instructions (`big case: checksum 99990`,
a score of -10) -- long path, but the
brute arm's quadratic scan stays feasible
on the identical generation; and 1000
random cases from the LCG (seed 3522:
`n` in `1..=12` drawn first, then per
instruction a kind draw -- even `"add"`,
odd `"jump"` -- and a value draw in
`-6..=6`, so zero and negative jumps,
self loops, backward cycles and exits
below 0 all occur) (`1000 random cases:
checksum 575405156`). The checksums fold
in each score as `check = (check * 131 +
got + 100000) % 1000000007`, the offset
keeping the fold positive for negative
scores. `calculate_score.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
the program precompiled into next-pointer
and add-value (gain) arrays, walked while
recording each executed index's step
number in a `Map[i64, i64]`; the walk
stops out of bounds or when the next
index already has a step number. The
oracle returns the executed path, the
score and the final index, which the
properties check directly. No visited
flags (the star arm), no set (the
Solution arm), no list scan (the brute
arm). 1000 random cases from the LCG
(seed 3522, the same generation as the
harness: `n` in `1..=12`, a kind draw and
a value in `-6..=6` per instruction).

| | property |
|---|---|
| P1 | the three arms equal the step-map oracle |
| P2 | the score is exactly the sum of the executed `"add"` values |
| P3 | the executed indices are distinct, at most `n` of them |
| P4 | termination: the path is non-empty and the final index is out of bounds or already executed |
| P5 | the path starts at 0 and every step, including the last to the final index, follows the instruction semantics |
| P6 | the score is bounded by the sum of the absolute `"add"` values |
| P7 | tripling every `"add"` value (jump values untouched, same path) triples the score |
| P8 | adding 4 to every `"add"` value adds 4 per executed `"add"` |
| P9 | negating every `"add"` value negates the score |
| P10 | flipping an unexecuted instruction and giving it value 999 changes nothing |
| P11 | the all-`"add"` program with the same values scores their total sum |
| P12 | the all-`"jump"` program with every jump +1 scores 0 |
| P13 | replacing the first instruction with `"jump"` 0 stops at once: score 0 |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases:
checksum 575405156, 17000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle score as in the harness.

## Benchmarks

The bench runs the ★ arm on 50 programs
of `n = 100000` instructions each,
generated from the LCG (seed 3522, one
continuous stream across programs): per
instruction one draw `r`, `r % 10 == 0`
is a `"jump"` of +1..+3
(`1 + (r / 10) % 3`), otherwise an
`"add"` of `(r % 21) - 10` -- about 90%
adds, and the executed path runs to
roughly 91000 of the 100000 instructions
before leaving the array, so the walk
itself is long and the visited flags and
string comparisons are exercised at full
size. Every implementation prints
`50 programs: checksum 634472779`; that
sink was verified identical across the
Kara, Rust (including the
overflow-checks twin), C and Python
mirrors, and `bench.sh` checks the
compiled Kara sink against the mirrors
before timing. Generation is inside the
timed region for every implementation --
5,000,000 instructions generated against
about 4,550,000 executed steps, so
generation and execution are both
substantial parts of the workload. The Go
mirror is written but untested -- no Go
toolchain run for it.

BENCHTAB

Measured by hand under the build lock (load about 2.4, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 69 ms, Rust 68 ms (63 ms overflow-checks), C 133 ms, Python 2.74 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
