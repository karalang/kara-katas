# 3085. Minimum Deletions to Make String K-Special

You are given a string `word` and an integer `k`.

We consider `word` to be **k-special** if `|freq(word[i]) -
freq(word[j])| <= k` for all indices `i` and `j` in the string.

Here, `freq(x)` denotes the frequency of the character `x` in `word`,
and `|y|` denotes the absolute value of `y`.

Return *the **minimum** number of characters you need to delete to make*
`word` ***k-special***.

```
word = "aabcaba",     k = 0  ->  3
word = "dabdcbdcdcd", k = 2  ->  2
word = "aaabaaa",     k = 2  ->  1
```

**Constraints:** `1 <= word.length <= 10^5`; `0 <= k <= 10^5`; `word`
consists only of lowercase English letters.

## Approaches

Say the letters left all have between t and t + k copies. Then every
letter with fewer than t copies goes whole, and every letter with more
than t + k is cut to t + k; that is the cost of the floor t. Raising t
from just above one present count up to the next deletes no more whole
letters and cuts the large ones less, so the best floor is always one
of the counts present, and each can be tried.

| file | mechanism |
|---|---|
| `special.kara` ★ | counts in `[0; 26]`, each nonzero count tried as the floor by a scan of the 26. O(n + 26^2) |
| `special_prefix.kara` | the nonzero counts sorted with prefix sums: the letters below the floor are a prefix, and the letters above floor + k a suffix found by a pointer that only moves right as the floor rises. O(n + 26 log 26) |
| `special_levels.kara` | the floor tried at every level from 1 to the largest count, not only at the counts present, by `map` and `sum` over the counts inside `map` and `min`. O(n + 26 n) |
| `special_map.kara` | the letters counted in a `Map[char, i64]`, its values collected, and each value tried as the floor with `map` and `sum` over the values |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: counts in `[0i32; 26]`, the nonzero ones collected by `cloned().filter(..)` and sorted, and each tried as the floor by `iter().map(..).sum::<i32>()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The map arm reads its values in the per-process hash order, but the
least of the floors' costs is the same in every order.

Every arm prints the same 3 lines: LeetCode's three examples; the
alphabet with letter i written 1000 (i + 1) times, for k = 0 and k =
5000; then 20000 random strings of 1 to 60 letters from a to b, e or
z, each with k from 0 to 5, the deletions summed and a checksum.
`special.py` mirrors the ★ arm, and its output is byte-identical.

```
3 2 1
169000 110000
20000 random strings: deletions sum 66684, checksum 802204039
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to keep 0 to all copies of each letter,
walked like an odometer, kept when every two letters left differ in
count by at most k, the fewest deletions taken. It draws 2000 random
strings of 1 to 10 letters from a to b, d or z, each with k from 0 to
3, all before any arm answers.

| | property |
|---|---|
| P1 | the deletions are the literal reading's |
| P2 | s reversed: the same deletions |
| P3 | every letter written twice and k doubled: twice the deletions |
| P4 | k as large as the most common letter's count: none |
| P5 | k + 1: no more deletions, and never more than all but the most common letter |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, deletions sum 857: checksum
625938804, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same strings, by
`itertools.product` over every letter's kept count, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the floor letter itself deleted whole | P1 2000, P4 2000, P5 1223, P6 2000 |
| M2 | ★: a letter above the cap cut to the floor, not floor + k | P1 115, P6 115 |
| M3 | prefix: the letters below the floor never deleted | P1 544, P6 544 |
| M4 | prefix: the largest count never tried as the floor | P1 398, P4 317, P5 398, P6 398 |
| M5 | levels: the largest count never tried as the floor | P1 125, P3 266, P5 82, P6 125 |
| M6 | levels: a letter above the cap cut to t, not t + k | P1 115, P6 115 |
| M7 | map: a letter below the floor kept, not deleted | P1 544, P6 544 |
| M8 | map: the worst floor taken, not the best | P1 1055, P4 1177, P5 86, P6 1055 |
| M9 | solution: letters with one copy left out of the counts | P1 971, P3 971, P4 619, P5 619, P6 971 |
| M10 | solution: a letter above the cap cut one short | P1 459, P3 459, P6 459 |

## Benchmarks

The bench builds 8 strings of 500000 letters, each letter the smaller
of two random draws from a to z so the counts fall away from a to z,
all first, then answers each 12 times by the ★ arm in all five
languages, k moving with the string and the round, every answer folded
into the checksum. Every implementation prints `8 strings of 500000
letters, 12 rounds: checksum 993571072`.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`. After B-2026-12-03-78 was fixed, the levels arm and the
differential, with `f` restored, were run again at kara `9445f6eb0`:
`karac run`, a `karac build` binary and `karac __mir-run` print the same
output as before, the levels arm byte-identical to `special.py`. That
kara also warns `usize_outside_ffi` on the `as usize` indexes, a lint
newer than these arms.

## Writing it

The levels arm first wrote its inner closure `|f| if f < t { f } else if
f > t + k { f - t - k } else { 0 }` over the counts array's `.iter()`.
`karac check` refused it with E0212 ("type mismatch in branches:
expected 'ref i64', found 'i64'") and no machine fix, so the first
branch was changed to `*f`, as the diagnostic asked. The refusal is
uneven: the same closure over a `Vec[i64]`'s `.iter()` is accepted, as
the solution arm's is, and over the array it is accepted with the
branches in another order. That was filed as kara B-2026-12-03-78 and
fixed there at `c8066fd153`; the arm now reads `f` again, as first
written. The prefix arm's `vec![0; n + 1]` drew a deprecation warning,
and `karac fix` wrote `Vec.filled(n + 1, 0)`. The ★ and map arms checked
clean as written.

LeetCode's Rust template took 13 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<i32>` became `Vec[i32]`;
the closures' `|&x|` and `|&f|` patterns and the loop's `for &base` lost
their `&`; `sort_unstable` became `sort`, `i32::MAX` became `i32.MAX`,
and `sum::<i32>()` lost its turbofish; `&String` became `ref String`,
`Solution::` became `Solution.`, the glue's `word.clone()` was dropped,
and so was its `as i64` on the `i32` answer.
