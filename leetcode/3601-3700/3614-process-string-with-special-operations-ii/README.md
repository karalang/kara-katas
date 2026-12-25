# 3614. Process String with Special Operations II

You are given a string `s`
consisting of lowercase English
letters and the special
characters `*`, `#`, and `%`,
and an integer `k`. Build a
result by processing `s` from
left to right: a letter is
appended to the result, `*`
removes the last character of
the result if it is nonempty,
`#` duplicates the result and
appends the copy to itself, and
`%` reverses the result.
Return the `k`-th character
(0-indexed) of the final
result, or `.` if `k` is out of
bounds.

```
("a#b%*", 1) = 'a'
("cd%#*#", 3) = 'd'
("z*#", 0) = '.'
```

In the first example the result
goes `a -> aa -> aab -> baa ->
ba`, whose index `1` is `a`.
In the second it goes `cd ->
dc -> dcdc -> dcd -> dcddcd`,
whose index `3` is `d`. In the
third `z` is popped, leaving
the empty result, which `#`
keeps empty, so index `0` is
`.`.

**Constraints:** `1 <= |s| <=
10^5`, `s` consists of
lowercase letters and `*`,
`#`, `%`, `0 <= k <= 10^15`,
and the final result length is
at most `10^15`. Each arm is
`fn process_str_k(s: String,
k: i64) -> char` (the solution
arm as
`Solution.process_str_k`; the
brute arm as
`process_str_k_brute`).

## Approaches

The result can be `10^15`
characters long, so it is never
built by the fast arms. What
matters is only the length of
the result after each
operation: a letter adds one,
`*` subtracts one (floored at
zero), `#` doubles it, and `%`
leaves it alone. A forward
length-only pass records those
prefix lengths, capped at
`10^18` -- a doubling past
`5 * 10^17` lands on the cap
instead of overflowing, and
appending at the cap stays
there -- so no length ever
overflows `i64` however many
`#` `s` contains. Under the
constraints the cap never
binds where it matters: the
final length is at most
`10^15`, and only `*` shrinks
the result, by one, at most
`10^5` times, so every true
intermediate length is at most
`10^15 + 10^5`. With the
lengths recorded, the wanted
index is undone backwards
through the operations: a
letter appended at position
`prev` (the length before it)
is the answer when the index
equals `prev`; `*` leaves the
index alone, since the popped
character sat past every
surviving index; `#` maps an
index in the second copy back
by subtracting `prev`; `%`
mirrors the index to
`prev - 1 - idx`. The
invariant that the index names
a position in the result as it
stood after the operation is
preserved by each undo, so the
walk ends on exactly the
letter that created the
character. The star arm walks
that undo iteratively; the
Solution arm recurses on the
last operation instead, one
call per operation stripped
(`O(|s|)` deep, fine for the
harness and the differential's
huge-length cases, where `s`
is short and the result
enormous). The brute arm
assumes none of this: it
materializes the result as a
`Vec[char]`, pushing, popping,
extending with a clone of
itself, and reversing in
place, exactly as the
statement says. The
differential checks all three
against an independent oracle
that materializes the result as
a `String` (`r = r + r` on
`#`, `chars().rev().collect()`
on `%`), including an
exhaustive sweep of every
string over `{a, b, *, #, %}`
of length at most 5 and
huge-length star-versus-
Solution cases the materializing
arms cannot run.

| file | mechanism |
|---|---|
| `process_str_k.kara` ★ | forward length-only pass recording the result length after every operation, capped at `10^18` so doubling never overflows `i64`, then a backward index undo: letter at `idx == prev` answers, `*` leaves `idx`, `#` subtracts `prev` in the second copy, `%` mirrors to `prev - 1 - idx`; `O(|s|)` time and space, result never built |
| `process_str_k_solution.kara` | the Solution template's arm: the same capped prefix lengths, then recursion on the last operation -- skip `*`, recurse into the first copy on `#` (shifting `idx` by `prev` from the second), mirror on `%`, answer or skip a letter; `O(|s|)` depth |
| `process_str_k_brute.kara` | the statement literally: materialize the result as a `Vec[char]` -- push letters, pop on `*`, extend with a clone on `#`, reverse in place on `%` -- and read index `k` off it; exponential in the number of `#`, small cases only |
| `differential.kara` | the three arms against an independent oracle (materialize as a `String`: push, pop, `r = r + r`, `chars().rev().collect()`, read with `char_at` -- no lengths, no index undo, and not the brute arm's `Vec[char]`), twenty-two properties in all, plus the structured harness cases, the 200 constructed big cases, an exhaustive sweep of all strings over `{a, b, *, #, %}` of length at most 5, and huge-length star-versus-Solution cases past `10^12` and past the `10^18` cap |

Idiomatic probing notes.
`s.chars().collect()` into a
`Vec[char]`, char literals and
comparisons, `ans as i64` for
the character code,
`alpha.char_at(n).unwrap()` for
a generated letter,
`Vec[(String, i64)]` harness
cases, `Vec[char]`
push/pop/reverse, and
`String` push/pop/`r + r`/
`chars().rev().collect()`/
`char_at(k).unwrap()` were all
probed with `karac check` and
runs and work as written.
Three diagnostics were met and
are deliberate, not gaps:
`s[1]` is rejected
(`error[E0268]: String does
not support indexing with []`,
with help pointing at
`s.char_at(i)` and
`s.bytes()[i]`);
`result.extend(result)` without
a clone is rejected
(`error[E_SLICE_BORROW_CONFLICT]:
cannot move 'result' while a
borrow into it is still live`),
the clone being the idiomatic
spelling; and moving a
`(String, i64)` case out of a
`Vec` by index is rejected
(`error[E_INDEX_MOVE_NON_COPY]`),
so the harness clones the
string out of the case list.
No other gaps (classification:
none).

All three arms print the same 3
lines. The first line is the
answers of the three examples
above (`a`, `d`, `.`) plus
extras, in order: the empty
string and a single letter in
and out of bounds, popping the
last character and popping an
empty result, `#` and `%` on an
empty result, duplicating and
reversing `ab`, a reversed
duplicate `abc%#` at index 4, a
pop after a reversal, one
duplication of a single letter,
`ab##` at its last index, in
its second half and one past
the end, `ab%#*` (`baba` popped
to `bab`), `abcd%#` in the
duplicated reversed half,
appending after a pop and
reversing the result, `ab`
duplicated ten times (length
2048, materializable, so the
brute arm runs it too) at its
last index, at index 1024 and
one past the end, `abc##%` at
both ends, a letter appended
after popping the only
character, a letter appended
after a pop, a double reversal,
and a
reverse-duplicate-reverse-
duplicate chain: `a d . . a . b
a . . . a b b a b c a b . b c a
b b a . c a b c a b`; a big case
folding the answers of 200
cases built by construction
from the LCG (seed `3614` --
strings of 60 operations drawn
as letters, `*`, `#` and `%`, a
`#` that would push the tracked
result length past 2048 turned
into a `%` instead so the
result stays materializable for
the brute arm, and `k` mostly
uniform in `0..len+2` but one
time in four uniform in
`0..99999`) (`big case:
checksum 740964367`); and 1000
random cases from the LCG (seed
`3614`: strings of 0..12
operations drawn the same way
with the tracked length capped
at 512 before a `#` becomes a
`%`, and `k` drawn the same
way, so `.` and letters both
recur) (`1000 random cases:
checksum 314557963`). Every
checksum folds an answer's
character code as `check =
(check * 131 + code) %
1000000007`.
`process_str_k.py` mirrors the
★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies
of the three arms and an
independent oracle. The oracle
shares no mechanism with the
length arms: it materializes
the result as a `String`
literally -- push a letter, pop
on `*`, `r = r + r` on `#`,
reverse through
`chars().rev().collect()` on
`%` -- and reads the answer off
with `char_at`, with no prefix
lengths and no index undo; it
is also written differently
from the brute arm's `Vec[char]`
push/pop/extend-with-clone/
reverse-in-place. Cases are
1000 random cases from the LCG
(seed `3614`, the same
generation as the harness), the
200 constructed big cases, the
structured harness cases, an
exhaustive sweep of every
string over `{a, b, *, #, %}`
of length at most 5 at every
`k` from 0 to one past the
result length, and huge-length
cases -- `ab` with 40 `#` (a
`%` after every third), result
length `2 * 2^40 =
2199023255552`, and `ab` with
70 `#`, true length `2^71`,
past the `10^18` cap -- where
only the star and Solution arms
run, since the brute arm and
the oracle would materialize
the result.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `a`, `d` and `.`, on the star arm |
| P6 | the answer is `.` or a lowercase letter |
| P7 | `k` at or past the result length is `.` |
| P8 | appending `%%` (a double reversal) changes nothing |
| P9 | appending `#` shifts the second copy by the result length |
| P10 | appending `*` removes exactly the last index |
| P11 | operations on an empty result stay empty, at any `k` |
| P12 | a letter appended to an emptied result is at index 0 |
| P13 | appending `%` mirrors the index within the result length |
| P14 | each generated case is in the valid domain: characters in the alphabet, `k` nonnegative |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 200 constructed big cases, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive: every string over `{a, b, *, #, %}` of length at most 5, every `k` to one past the result length, all three arms against the oracle |
| P19 | the star arm is deterministic |
| P20 | huge length `2199023255552`: star and Solution agree at both ends, the middle, one past the end and `10^15`, with `.` past the end |
| P21 | past the `10^18` length cap (`ab` with 70 `#`): no overflow, star and Solution agree at `k = 10^15`, `a` at index 0 |
| P22 | `.` and letter answers both actually occur among the random cases |

All 30,225 checks pass: `1000
cases: checksum 314557963,
30225 checks over 3 arms: 0
failures`. The checksum folds
in each oracle answer's
character code as in the
harness.

## Benchmarks

The bench runs the ★ arm on 50
queries, each a string of
100000 operations generated in
the loop from the LCG seeded
`3614` (`state = (state *
1103515245 + 12345) %
2147483648`, draw `state /
65536`), continuing across
queries. Each operation draws
once: a `#` every 2000
operations while the tracked
result length is positive and
at most `490000000000000`, so
the length doubles 39
times and ends near
`9 * 10^14` -- huge but under
the `10^15` ceiling -- and
otherwise a letter (`draw % 10
< 6`, the letter
`(draw / 10) % 26`), a `*`
(`draw % 10` in 6..7) or a `%`
(`draw % 10` in 8..9), the
tracked length updated as the
result would be. Then `k` is
four draws folded as `k = (k *
32768 + draw) %
1000000000000000`. Generation
is inside the timed region for
every implementation. The sink
folds every answer's character
code as `check = (check * 131 +
code) % 1000000007`. Every
implementation prints `50 cases:
checksum 567303943`; that sink
was verified on the Kara bench
source (`karac check` and
`karac __mir-run`), the Rust
mirror (`rustc -O`, and the
overflow-checks twin), the C
mirror (`clang -O3`) and the
Python mirror. The Kara bench
binary is built and measured by
the coordinator; the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.1-1.2, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 260 ms, Rust 163 ms (165 ms overflow-checks), C 125 ms, Python 3377 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
