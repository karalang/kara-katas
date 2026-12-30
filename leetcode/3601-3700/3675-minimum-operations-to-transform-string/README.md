# 3675. Minimum Operations to Transform String


You are given a string `s` consisting only of
lowercase English letters. You can perform the
following operation any number of times
(including zero): choose any character `c` in the
string and replace every occurrence of `c` with
the next lowercase letter in the English
alphabet. Return the minimum number of operations
required to transform `s` into a string
consisting of only `'a'` characters. Note:
consider the alphabet as circular, thus `'a'`
comes after `'z'`.

```
s = "yz" -> 2
s = "a" -> 0
```

In the first example, changing `'y'` to `'z'`
merges the two letters into `"zz"`, and one more
operation changes `'z'` to `'a'`, for 2
operations in all. The second string is already
all `'a'`s, so it needs 0.

This is a public (Medium) problem; the statement,
examples and constraints above were verified
against the LeetCode problem page. The
constraints are `1 <= s.length <= 5 * 10^5` and
`s` consists only of lowercase English letters.
Each arm is `fn min_operations(s: ref String) ->
i64` (the solution arm as
`Solution.min_operations`; the brute arm as
`min_operations_brute`). The arms also answer the
empty string, outside the constraints, with 0,
and ignore characters outside `a..z`.

The whole problem is seeing that the letters
never need to be handled one at a time. A letter
at offset `i` from `'a'` needs `(26 - i) % 26`
advances of its own group to reach `'a'`, and
those advances are distinct operations, so the
answer is at least the largest such distance over
the letters present. That bound is reachable by
always advancing the smallest non-`'a'` letter
present: it sweeps upward through the alphabet,
merging into each letter it catches, and every
other letter is carried round to `'a'` for free.
So the farthest letter's distance alone is the
answer -- `'b'` is the worst case at 25, `'z'`
needs 1, and an all-`'a'` string needs 0.
Duplicates and order are irrelevant; only the set
of letters present matters, and in fact only its
smallest non-`'a'` member.

## Approaches

The star arm takes the maximum distance directly:
one pass over the characters, each mapped to `(26
- (c - 'a')) % 26`, keeping the largest, with 0
when there is no lowercase letter at all. The
Solution arm reads the same answer off the other
end, since distance `26 - i` falls as the offset
grows: it marks which of the 26 letters occur in
a fixed presence table and scans from `'b'`
upward, returning `26 - i` for the first marked
slot. The brute arm performs the operation itself
on a mutable copy of the string, each step
picking the smallest non-`'a'` letter present and
rewriting every occurrence of it to the next
letter, counting operations until none remain;
the choice rule is optimal by the lower-bound
argument above, and each step raises the smallest
non-`'a'` offset by one, so at most 25 rewrites
happen. The differential checks all three against
an independent oracle that sorts a copy of the
characters and reads the answer off the first
letter in `b..z` in sorted order, plus a literal
breadth-first search over letter sets on an
exhaustive small sweep.

| file | mechanism |
|---|---|
| `min_operations.kara` ★ | maximum distance: one pass mapping each letter to `(26 - (c - 'a')) % 26` and keeping the largest, `0` when no lowercase letter is present; `O(n)` time, `O(1)` space |
| `min_operations_solution.kara` | the Solution template's arm: a 26-slot presence table marked in one pass, then a scan from `'b'` upward returning `26 - i` for the first letter present; `O(n)` time, `O(1)` space |
| `min_operations_brute.kara` | literal simulation: repeatedly pick the smallest non-`'a'` letter present and rewrite every occurrence to the next letter (wrapping `'z'` to `'a'`), counting operations; at most 25 rewrites, `O(n)` time, `O(n)` space for the copy |
| `differential.kara` | the three arms against an independent oracle (sorted characters, answer read off the first letter in `b..z` -- no maximum, no presence table, no simulation), twenty-four properties in all, plus the structured harness cases, degenerate and ceiling inputs, an exhaustive breadth-first-search sweep over `{a, b, y, z}` strings of length 1..4, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `s.chars()` filtered to
`a..z` and mapped to `(26 - (c as i64 - 'a' as
i64)) % 26` with `.max() ?? 0` for the empty
case, `Vec.filled(26, false)` for the presence
table indexed by `c as i64 - 'a' as i64` after a
range check, returning from inside the `1..26`
scan, `s.chars().collect()` into a `Vec[char]`
bound with its type, char comparison for the
smallest letter, the next letter built as `(b'a'
+ ((offset + 1) % 26) as u8) as char` wrapping
`'z'` to `'a'`, `chars.sorted()` for the oracle,
and in the breadth-first search a `Set[i64]` of
letter masks with `insert`/`contains`, a
`Vec[i64]` queue walked by a head index, and `1
<< c` mask bits were all probed with `karac
check` and runs and work as written. The filter
closure receives the char by value, and writing
`*c` there is rejected with `error[E0209]` naming
the fix -- a guided rejection, not a gap. No gaps
(classification: none).

All three arms print the same 3 lines. The first
line is the two examples plus extras, space-
separated: the examples `"yz"` and `"a"`; the
empty string; four a's; the single letters `z`,
`b`, `c` and `m`, at distances 1, 25, 24 and 14;
`"zy"` and the a-and-z pairs in both orders; the
b pairs `"ab"`, `"ba"`, `"bz"` and `"byz"`, where
b's 25 dominates whatever merges into it;
`"xyz"`, `"cdef"` and `"mnop"`, whose smallest
letters set the answer; the whole alphabet and
its reverse, both containing b; `"programming"`,
whose smallest non-a letter is g; `"banana"` and
`"mississippi"`; `"hello"`; five z's around a y;
and `"qwerty"`, whose e dominates: `2 0 0 0 1 25
24 14 2 1 1 25 25 25 25 3 24 14 25 25 20 25 18 22
2 22`; a big case of 200 strings of length 20
over `a..z` from the LCG (seed `3675`), whose
answers run from 18 to 25, 107 of them the
maximum 25 (`big case: checksum 488572072`); and
1000 random cases from the LCG (seed `3675`,
fresh: length uniform in `1..12`, letters uniform
in `a..z` -- 89 cases are singletons, 4 answer 0,
211 answer the maximum 25, 229 contain an a, 223
contain a z, and 528 contain a duplicate letter)
(`1000 random cases: checksum 501641235`). Every
checksum folds each answer as `check = (check *
131 + ans) % 1000000007`. `min_operations.py`
mirrors the ★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle shares
no mechanism with any arm: it neither takes a
maximum over distances as in the star arm, nor
marks a presence table as in the Solution arm,
nor rewrites the string operation by operation as
in the brute arm; it sorts a copy of the
characters and reads the answer off the first
letter in `b..z` in sorted order. Because the
oracle and the two fast arms all rest on the
smallest-non-`'a'`-letter reading, a second
literal check validates the modelling itself:
every string over `{a, b, y, z}` of length 1..4
(340 strings) is checked against a breadth-first
search over the set of letters present, where
each step chooses a present non-`'a'` letter and
advances every occurrence of it, exactly the
operation in the statement. The search never
chooses `'a'`: the smallest non-`'a'` letter at
offset `i` needs `26 - i` advances of its own
group in any sequence, distinct operations, and
the sweep that never touches `'a'` achieves that
bound, so restricting the search loses no
optimum. Cases are 1000 random cases from the LCG
(seed `3675`, the same generation as the
harness), the 200 big-case strings, the
structured harness cases, degenerate inputs (the
empty string, all-`'a'` strings, every single
letter, characters outside `a..z`), and
length-500000 strings at the constraint ceiling.
The checksum folds each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, `"yz"` answering 2 and `"a"` answering 0 |
| P6 | the answer is a distance in `0..25`, and it is 0 exactly for the all-`'a'` strings |
| P7 | appending an `'a'` changes nothing |
| P8 | reversing the string changes nothing |
| P9 | doubling the string changes nothing |
| P10 | appending a `'z'` raises the answer to at least 1 and no further |
| P11 | appending a `'b'` forces the maximum answer 25 |
| P12 | sorting the letters changes nothing |
| P13 | with no `'a'` present, advancing every letter one step drops the answer by one |
| P14 | stripping every `'a'` changes nothing |
| P15 | neither half of the string needs more operations than the whole |
| P16 | the answer is the largest one-letter answer over the string |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate inputs and every single letter, all arms against the oracle, plus length-500000 ceiling strings |
| P21 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | singletons, zero answers, maximum answers, strings with an a, strings with a z and strings with a duplicate all actually occur among the random cases (89, 4, 211, 229, 223 and 528) |
| P24 | every string over `{a, b, y, z}` of length 1..4, all arms against the breadth-first search over letter sets |

All 18,758 checks pass: `1000 cases: checksum
501641235, 18758 checks over 3 arms: 0 failures`.
The checksum folds each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 120 cases generated
in the loop. Each case is a string of 25000
lowercase letters drawn from the LCG seeded
`3675` (`state = (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`), continuing
across cases. The first draw of a case sets a
base letter, `draw % 23`, and each letter is then
`base + draw % 4`, so a case uses a four-letter
window of the alphabet and its answer, set by the
smallest non-`'a'` letter present, varies from
case to case (4 to 25 over these 120 cases)
instead of saturating at 25 as a full-alphabet
string of this length would. Every case scans all
25000 letters taking the maximum distance to
`'a'`, so no case exits early; generation is
inside the timed region for every implementation.
The sink folds every answer as `check = (check *
131 + ans) % 1000000007`. Every implementation
prints `120 cases: checksum 896094676`; that sink
was verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks twin), the C
mirror (`clang -O3`, scanning a byte buffer since
the workload is lowercase ASCII) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.9-2.0, relative only; sink `120 cases: checksum 896094676` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 20 ms |
| Rust (`rustc -O`) | 15 ms |
| Rust (`rustc -O`, overflow-checks) | 16 ms |
| C (`clang -O3`) | 19 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.74 s |
