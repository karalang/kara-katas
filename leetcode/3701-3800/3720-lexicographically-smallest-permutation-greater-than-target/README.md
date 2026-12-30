# 3720. Lexicographically Smallest Permutation Greater Than Target

Given strings `s` and `target` of the
same length `n` over lowercase letters,
return the smallest permutation of `s`
that is strictly greater than `target`,
or `""` if none exists.

```
s = "abc", target = "bba" -> "bca"
s = "leet", target = "code" -> "eelt"
s = "baba", target = "bbaa" -> ""
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= n <= 300`, `s` and `target` the
same length, lowercase English letters.
Each arm takes `s: ref String` and
`target: ref String` and returns
`String` (Solution as
`Solution.smallest_permutation_greater`,
brute as
`smallest_permutation_greater_brute`).
Outside the constraints two empty
strings answer `""`.

The traps are returning a permutation
that merely equals `target` when `s`
itself is a permutation of it (the
inequality is strict), giving up when
the equal prefix cannot be completed
even though an earlier pivot works
(`"leet"`/`"code"` pivots at position 0
because `c` is not in `s` at all), and
forgetting that duplicates collapse:
`"baba"` has only six distinct
permutations, and its largest, `"bbaa"`,
is `target` itself, so the answer is
`""`. Any answer first differs from
`target` at some pivot position, keeps
the equal prefix before it, puts a
larger letter there, and then the
remaining letters in ascending order;
the rightmost feasible pivot gives the
smallest answer.

## Approaches

The star arm walks `target` left to
right keeping the counts of `s` not yet
spent on the equal prefix, remembering
only the last feasible pivot (position
and letter) and rebuilding the counts
once at the end to emit the smallest
suffix. The Solution arm tries pivot
positions from right to left,
re-deriving each prefix's feasibility
from scratch by cloning the total counts
and spending the prefix letters, and
returns the first feasible pivot it
finds. The brute arm transcribes the
definition: sort the letters of `s` and
step through the distinct permutations
in lexicographic order with the classic
next-permutation move, returning the
first that exceeds `target`; it is
factorial, so the harness keeps `n`
small for it (structured cases of length
at most 8, big cases of length 11 over
`'a'..'c'`, random cases of length at
most 8 over `'a'..'d'`). The differential
oracle is a recursive depth-first search
over positions with an "already greater"
flag, trying remaining letters in
ascending order and backtracking when
the equal prefix cannot be completed --
no pivot walk in either direction and no
permutation enumeration.

| file | mechanism |
|---|---|
| `lexicographically_smallest_permutation_greater_than_target.kara` ★ | forward equal-prefix walk over letter counts, last feasible pivot remembered; `O(n * 26)` |
| `lexicographically_smallest_permutation_greater_than_target_solution.kara` | pivots tried right to left, prefix feasibility re-derived per pivot; `O(n^2)` |
| `lexicographically_smallest_permutation_greater_than_target_brute.kara` | distinct permutations in lex order via next-permutation, first exceeding target; `O(P * n)` for P permutations scanned |
| `differential.kara` | three arms against a DFS oracle; structured cases, exhaustive pairs of length <= 6 over 'a'..'b', exhaustive s of length <= 6 over 'a'..'c' against itself/reverse/sorts, 200 big cases, 1000 random cases, n = 300 scale cases (star/Solution) |

Idiomatic probing notes. `s.chars()`
collected into a `Vec[char]`, char codes
via `c as i64 - 97`, `Vec.filled(26, 0)`
count tables, `letters.char_at(c)
.unwrap()` to turn a code back into a
char (`i64 as char` is rejected with
`E_INT_AS_CHAR`), `String.new()` with
`push`, `counts.clone()` on a `Vec[i64]`,
`perm.sort()` on a `Vec[char]`, a
`mut ref Vec[char]` mutated in place by
next-permutation, recursive DFS with
`mut ref` counts/out vectors (call sites
marked `mut`), `"a".repeat(150)` scale
strings, tuple harness cases
`Vec[(String, String)]` read through
`cases.iter()` as `c.0` / `c.1` and
`shown.join("|")` were probed with
`karac check` and runs and work as
written; the kata needed no workaround
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-c, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm in
`/tmp` with likely user mistakes
introduced. Three mistakes were
introduced. (1) Python `Counter(s)` for
the count table: `error[E0100]:
undefined name 'Counter': `Counter` is
Python's; in Kara, count with a `Map`:
...` -- accurate and prescriptive, but
`karac fix` reports `(no fixable
diagnostics ...)` and leaves the error
in place (fix: fail; this is the known
open row B-2026-12-25-5, whose hint now
exists, so no new gap). (2) Python
`"".join(out)` as the return:
`error[E0236]: no method 'join' on type
'String': a path is its text, and Rust's
`Path::join` is `path.join(p, x)` in
Kāra` -- a mislead: the spelling is
Python's string join, not Rust's path
join, and `karac fix` rewrote it to
`path.join("", out)` with `import
std.path;`, which rechecks clean and
even prints identical output only
because joining onto the empty path is
the identity here; the fix silently
imports path semantics for a string
operation (fix: mislead). Unfiled
actionable gap candidate (related to
open B-2026-12-25-6, which lists
`''.join` among Python forms with no
Mend hint, but the current behaviour is
a wrong hint plus a machine-applicable
rewrite to `std.path`, not a bare
cascade): a string-literal receiver
`.join(...)` should be recognised as
Python's `str.join` and pointed at
`Vec[String].join(sep)` / building with
`push`, never rewritten to `path.join`.
(3) Python `s.sort()` on the `ref
String` parameter: `error[E0236]: no
method 'sort' on type 'String'` plus an
ownership cascade about writing through
a `ref` parameter -- it never mentions
that `s.sorted()` exists or that
collecting `s.chars()` into a `Vec[char]`
and sorting that is the spelling, and
`karac fix` applied 8 edits (the
parameter became `s: mut ref String` and
every call site was rewritten, including
`cases.iter_mut()` with `mut c.0`),
after which recheck still fails: the
`sort` error remains and a new
exclusive-borrow error
(`E_EXCLUSIVE_BORROW_ALIASED_ARGS`)
appears at the structured-case call
(fix: fail, with a harmful cascade).
Unfiled actionable gap candidate (no
duplicate found in the bug ledger,
checked 2026-12-30; B-2026-12-02-14 only
notes `String.sorted()` is undocumented):
`String.sort()` should hint at
`.sorted()` / chars-collect-and-sort,
and the ownership fix should not fire
for a method that does not exist on the
type. Gaps filed: none by this kata;
duplicate: (1) is known B-2026-12-25-5;
unfiled: (2) and (3) above.

All three arms print the same 3 lines:
the structured cases
`bca|eelt||||b|ba||acb||bca|baa|||yxz|abdc|acab|abcacb|stuvwxyz||dcba|acb||ananba|`
(joined by
`|` so empty answers stay visible), a
big case of 200 pairs of length-11
strings over `'a'..'c'` (LCG seed 3720;
3 answers empty) (`big case: checksum
294626760`), and 1000 random cases
(length 1..8 over `'a'..'d'`, seed
fresh; 237 answers empty) (`1000 random
cases: checksum 73374178`).
`lexicographically_smallest_permutation_greater_than_target.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | a non-empty answer exceeds target and uses exactly the letters of s |
| P6 | an empty answer only when the descending permutation of s is at most target |
| P7 | the LeetCode examples and structured cases: bca, eelt, "", "", "", b, ba, "", acb, "", bca, baa, "", "", yxz, abdc, acab, abcacb, stuvwxyz, "", dcba, acb, "", ananba, "" |
| P8 | exhaustive pairs of strings of length <= 6 over 'a'..'b' |
| P9 | exhaustive s of length <= 6 over 'a'..'c' against itself, its reverse, its ascending and descending sorts |
| P10 | the 200 big cases fold to 294626760, 3 answers empty |
| P11-P12 | the 1000 random cases fold to 73374178, 237 answers empty, star deterministic |
| P13-P17 | n = 300 (star and Solution, oracle on P13): a^150 b^150 vs b^150 a^150 answers "", vs b^149 a^151 answers b^149 a^150 b; z^300 vs y^300 answers z^300 and vs z^300 answers ""; a^299 b vs a^300 answers a^299 b and vs b a^299 answers ""; the alphabet repeated to 300 vs a^300 answers its ascending sort |

All 67,392 checks pass: `1000 cases:
checksum 73374178, 67392 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 cases
generated in the loop, each an `s` and
then a `target` of 300 letters over
`'a'..'z'` from the LCG seeded 3720
continuing across cases; generation is
inside the timed region. Every
implementation prints `2000 cases:
checksum 511844530`, verified on Kara
(`karac check`, the MIR run and the
built binary with `KARAC_AUTO_PAR=0`),
Rust (with and without overflow
checks), C and Python. `bench.sh` is
generated by `scripts/new-bench.sh`; Go
untested, no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~3.6 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 86 ms |
| Rust (`rustc -O`) | 17 ms |
| Rust (`rustc -O`, overflow-checks) | 22 ms |
| C (`clang -O3`) | 13 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.94 s |
