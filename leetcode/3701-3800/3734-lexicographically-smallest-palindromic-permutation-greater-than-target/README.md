# 3734. Lexicographically Smallest Palindromic Permutation Greater Than Target

Given strings `s` and `target` of the
same length `n` over lowercase
letters, return the smallest
palindromic permutation of `s` that is
strictly greater than `target`, or
`""` if none exists.

```
s = "baba", target = "abba" -> "baab"
s = "baba", target = "bbaa" -> ""
s = "abc", target = "abb" -> ""
s = "aac", target = "abb" -> "aca"
```

This is a public problem; the
statement, examples and constraints
follow the LeetCode problem (examples
verified by web search against the
published statement, 2027-01-01).
Constraints: `1 <= n <= 300`, `s` and
`target` the same length, lowercase
English letters. Each arm takes `s:
ref String` and `target: ref String`
and returns `String` (Solution as `Sol
ution.smallest_palindromic_permutation
_greater`, brute as `smallest_palindro
mic_permutation_greater_brute`).
Outside the constraints two empty
strings answer `""`.

The traps are forgetting that more
than one odd letter count in `s` makes
every palindromic permutation
impossible (`"abc"`, `"banana"`),
returning a palindrome that merely
equals `target` (the inequality is
strict: `"aabb"`/`"abba"` must move on
to `"baab"`), and assuming the first
half must exceed `target`'s first
half: when the half can match
`target`'s prefix exactly, the
mirrored suffix decides, and it can
carry the answer over
(`"aabbcc"`/`"abcabc"` answers
`"abccba"`) or fall short
(`"aabbcc"`/`"abczzz"` must pivot to
`"acbbca"`). A palindrome is fixed by
its first half plus the forced odd
middle letter, and ordering
palindromes is ordering their halves,
so the answer is either that match
candidate or the smallest half
strictly greater than `target`'s first
half.

## Approaches

The star arm checks the match
candidate first -- half equal to
`target`'s prefix, kept only if the
rebuilt palindrome exceeds `target` --
and otherwise walks that prefix over
the halved counts remembering only the
last feasible pivot, as in kata 3720
but on the half, then fills the rest
of the half ascending and mirrors it.
The Solution arm enumerates the half
sequentially: at each position it
keeps the smallest remaining letter
whose largest possible completion
(remaining letters descending, middle,
mirror) still exceeds `target`,
handing infeasible letters back. The
brute arm transcribes the definition:
sort the letters of `s` and step
through the distinct permutations in
lexicographic order with the classic
next-permutation move, returning the
first that is both a palindrome and
greater than `target`; it is
factorial, so the harness keeps `n`
small for it (structured cases of
length at most 8, big cases of length
11 over `'a'..'c'` built as a mirrored
half, random cases of length at most 8
over `'a'..'d'`). The differential
oracle is a recursive depth-first
search over half positions, trying
remaining half-letters ascending,
pruning below `target` while the
prefix is equal, and backtracking when
a completed palindrome does not exceed
`target` -- no match candidate, no
pivot walk, no largest-completion test
and no permutation enumeration.

| file | mechanism |
|---|---|
| `lexicographically_smallest_palindromic_permutation_greater_than_target.kara` ★ | match candidate, else forward equal-prefix walk over halved counts, last feasible pivot remembered; `O(n * 26)` |
| `lexicographically_smallest_palindromic_permutation_greater_than_target_solution.kara` | sequential enumeration of the half, smallest letter whose largest completion exceeds target; `O(m * 26 * n)` for half length m |
| `lexicographically_smallest_palindromic_permutation_greater_than_target_brute.kara` | distinct permutations in lex order via next-permutation, first palindromic one exceeding target; `O(P * n)` for P permutations scanned |
| `differential.kara` | three arms against a DFS oracle; structured cases, exhaustive pairs of length <= 6 over 'a'..'b', exhaustive s of length <= 6 over 'a'..'c' against itself/reverse/sorts, 200 big cases, 1000 random cases, n = 300/299 scale cases (star/Solution) |

Idiomatic probing notes. `s.chars()`
collected into a `Vec[char]`, char
codes via `c as i64 - 97`,
`Vec.filled(26, 0)` count tables,
`letters.char_at(c).unwrap()` to turn
a code back into a char (`i64 as char`
is rejected), `String.new()` with
`push`, `half.clone()` on a
`Vec[i64]`, String comparison `cand >
*target`, `half + mid +
reversed_string(half)` in the harness,
`perm.sort()` on a `Vec[char]`, a `mut
ref Vec[char]` mutated in place by
next-permutation, recursive DFS with
`mut ref` counts/out vectors (call
sites marked `mut`), `"a".repeat(150)`
scale strings, tuple harness cases
`Vec[(String, String)]` read through
`cases.iter()` as `c.0` / `c.1` and
`shown.join("|")` were probed with
`karac check` and runs and work as
written; the kata needed no workaround
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in this karac (kara-
wt-kata, checked `--help` 2027-01-01);
the mend loop here is `karac check
--output=json` plus `karac fix` on
copies of the star arm in `/tmp` with
likely user mistakes introduced. Three
mistakes were introduced. (1) Python-
style direct iteration, `for ch in s`
over the `ref String` parameter (with
`ch as i64 - 97`): this checks clean
with no diagnostics and runs byte-
identical as written, and `karac fix`
reports no fixable diagnostics -- the
spelling is simply accepted. (2) Rust-
style char subtraction as an index,
`counts[*ch - 'a'] += 1`:
`error[E0208]: type 'char' does not
implement trait Sub`, with no hint
that the Kara spelling is `*ch as i64
- 97`, and `karac fix` reports `(no
fixable diagnostics ...)` and leaves
the error in place (fix: fail).
Unfiled actionable gap candidate (no
duplicate found in the bug ledger,
checked 2027-01-01): a `char - char`
subtraction should hint at casting to
`i64` first, ideally with a machine-
applicable rewrite to `*ch as i64 -
97` when the subtrahend is a char
literal. (3) Python slice `target[:m]`
for the prefix: `error[E0001]:
'v[a:b]' is Python's and Go's slice:
Kara slices with a range, 'v[a..b]'
...`, with a machine-applicable fix;
`karac fix` rewrote it to
`target[..m]`, after which the copy
checks clean and runs byte-identical
(fix: fixed). Gaps filed: none by this
kata; duplicate: none found; unfiled:
(2) above.

All three arms print the same 3 lines:
the structured cases `baab|||aca|||b||
||aba||baab||abba|abccba|acbbca|acbbca
|bcaacb||aaabaaa|abcddcba|||rcaeacr|za
az|` (joined by `|` so empty answers
stay visible), a big case of 200
mirrored-half cases of length 11 over
`'a'..'c'` (LCG seed 3734; 34 answers
empty) (`big case: checksum
64030700`), and 1000 random cases
(length 1..8 over `'a'..'d'`, seed
fresh; 761 answers empty, most of them
`s` with more than one odd count)
(`1000 random cases: checksum
73947771`). `lexicographically_smalles
t_palindromic_permutation_greater_than
_target.py` mirrors the ★ arm, byte-
identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | a non-empty answer exceeds target, uses exactly the letters of s, and is a palindrome |
| P6 | an empty answer only when s has no palindromic permutation or its largest palindromic permutation is at most target |
| P7 | the LeetCode examples and structured cases: "baab", "", "", "aca", "", "", "b", "", "", "", "aba", "", "baab", "", "abba", "abccba", "acbbca", "acbbca", "bcaacb", "", "aaabaaa", "abcddcba", "", "", "rcaeacr", "zaaz", "" |
| P8 | exhaustive pairs of strings of length <= 6 over 'a'..'b' |
| P9 | exhaustive s of length <= 6 over 'a'..'c' against itself, its reverse, its ascending and descending sorts |
| P10 | the 200 big cases fold to 64030700, 34 answers empty |
| P11-P12 | the 1000 random cases fold to 73947771, 761 answers empty, star deterministic |
| P13-P18 | n = 300/299 (star and Solution, oracle on P13 and the z^300 case): a^150 b^150 vs a^300 answers a^75 b^150 a^75 and vs its largest palindrome b^75 a^150 b^75 answers ""; z^300 vs y^300 answers z^300 and vs z^300 answers ""; a^298 b^2 vs a^300 answers a^149 b^2 a^149; a^299 b vs a^300 answers "" (two odd counts); a^298 b vs a^299 answers a^149 b a^149; the alphabet repeated to 300 vs a^300 answers "" (twelve odd counts) |

All 67,409 checks pass: `1000 cases:
checksum 73947771, 67409 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 cases
generated in the loop, each an `s`
built as a drawn half of 150 letters
over `'a'..'z'` plus its reverse
(length 300, always palindromic-
permutable, so the arm does its full
match/pivot work instead of exiting on
odd counts) and then a `target` of 300
letters over `'a'..'z'`, from the LCG
seeded 3734 continuing across cases;
generation is inside the timed region.
Every implementation prints `2000
cases: checksum 813091533`, verified
on Kara (`karac check` and the MIR
run), Rust (with and without overflow
checks), C and Python. `bench.sh` is
generated by `scripts/new-bench.sh`;
Go untested, no Go toolchain here.

BENCHTAB

Measured whole-process medians 2027-01-01 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 58 ms |
| Rust (`rustc -O`) | 18 ms |
| Rust (`rustc -O`, overflow-checks) | 21 ms |
| C (`clang -O3`) | 11 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.54 s |
