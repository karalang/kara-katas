# 3389. Minimum Operations to Make Character Frequencies Equal

You are given a string `s` of lowercase letters. In one operation you
may delete a letter, insert a letter, or change a letter to the next one
in the alphabet (`z` cannot be changed). Return the fewest operations
that leave every letter present equally common.

```
s = "acab"   ->  1
s = "wddw"   ->  0
s = "aaabc"  ->  2
```

**Constraints:** `3 <= s.length <= 2 * 10^4`, `s` lowercase English
letters.

## Approaches

| file | mechanism |
|---|---|
| `good.kara` ★ | every letter ends at 0 or at a common count t, tried from 1 to the largest count; for one t, the letters walked in order with the least cost so far, a letter alone costing its distance to t or its deletion, but a letter short of t able to take the excess of the letter before it, changed one step on, so the two cost the larger of excess and shortfall, not their sum. Counts in an `Array[i64, 26]` from `[0; 26]`. O(26 max count + n) |
| `good_memo.kara` | for each t, a recursion over the letters, each either settling alone or handing its excess to the next, which pays for it as a change where it falls short and as deletions where it does not; the letter and whether it was handed an excess memoized in a flat `Vec`. O(26 max count + n) |
| `good_targets.kara` | the same walk with every t carried at once: the letter is the outer loop, and two vectors indexed by t hold the least costs before the previous letter and before this one; the answer the least of the last vector, through `one_back[1..].iter().min()`. O(26 max count + n) |
| `good_fold.kara` | the counts read letter by letter with `filter(..).count()`, then for each t the walk as a `fold` carrying the two least costs as a tuple, and the answer the `min` over t of a block closure. O(26 n + 26 max count) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: the counts in `[0i32; 26]` indexed by `(c - b'a') as usize`, `*cnt.iter().max().unwrap()`, and for each t from `1..=mx` a `[0i32; 27]` table, the pair with the letter before tried by `e.max(t - c)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and four
more (one letter three times, a `z` with no letter after it to change
to, an `a` better changed to `b`, and one letter far too common), on one
line; then `2 * 10^4` letters, the constraints' most (random letters,
every letter `a`, and each letter as common as its place in the
alphabet), on one line; then 2000 random strings of 3 to 20 letters from
the first 1 to 6, folded into a sum and a checksum. `good.py` mirrors
the ★ arm, and its output is byte-identical.

```
[1, 0, 2, 0, 1, 1, 1]
[477, 0, 5765]
2000 random strings: sum 3978, checksum 61182266
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a breadth-first search over the counts of each letter,
from the string's own, each step one deletion, one insertion, or one
letter changed to the next, until every letter present is equally
common; the letters searched run two past the last one used, and no
count past the length plus one. It draws 2000 random strings of 3 to 8
letters from the first 1 to 4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to the length less the largest count, and 0 exactly when every letter present is equally common |
| P3 | the string reversed: the same answer |
| P4 | every letter moved one on in the alphabet: the same answer |
| P5 | the string written twice: at most twice the answer |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 strings, sum 1654: checksum 995552561, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same strings, the same search, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a letter's excess taken as its own count even above t | P1 70, P6 70 |
| M2 | ★: the pair's cost taken as the sum, not the larger | P1 143, P6 143 |
| M3 | memo: a handed excess paid for twice | P1 143, P6 143 |
| M4 | memo: a handed letter sharing its memo slot with an unhanded one | P1 1209, P2 1209, P6 1209 |
| M5 | targets: a letter below t only ever filled up | P1 2000, P2 2000, P4 1176, P6 2000 |
| M6 | targets: the answer read at t = 0 as well | P1 1209, P2 1209, P6 1209 |
| M7 | fold: the pair with the letter before tried for every letter | P1 648, P2 521, P4 491, P6 648 |
| M8 | fold: the common count tried only up to one below the largest | P1 1068, P2 897, P5 59, P6 1068 |
| M9 | solution: the letter's own count read as the one before | P1 143, P6 143 |
| M10 | solution: a letter below t never deleted | P1 2000, P2 2000, P4 1176, P6 2000 |

## Benchmarks

The bench runs the ★ arm on `2 * 10^4` letters, the constraints' most,
from the first 4, drawn once; then 200 rounds, the r-th setting one
letter anew and answering again, in all five languages. Every
implementation prints `200 rounds over 20000 letters: sum 34890,
checksum 763260540`. Kāra and Rust collect the letters into a fresh
`String` for each round, as the ★ arm takes one by value, and Go into a
fresh string; C counts straight from its buffer.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: a recursive function
writing its memo through `mut ref Vec[i64]` with `let slot = 2 * i + if
handed { 1 } else { 0 };`, an `if .. else` as the value of `let cost`,
`counts[c as i64 - 'a' as i64] += 1` over `s.chars()`, two vectors swapped
along by `two_back = one_back; one_back = here;`,
`one_back[1..].iter().min().unwrap()`, `(0..26).map(|i|
s.chars().filter(|c| c as i64 == 'a' as i64 + i).count())`, and a
`fold((0, 0), |(two, one), i| ..)` whose `if` returns a tuple from each
branch, inside a `map` with a block closure. The ★ arm, written with
Rust's `let (mut two_back, mut one_back) = (0, 0);`, drew E0001, `mut`
going before the whole pattern; one `karac fix` run reported 3 fixes,
writing `let mut (two_back, one_back) = (0, 0);`. In the differential,
`s.bytes().map(..)` drew E0236, Kāra's `bytes()` being a `Slice` that
needs `.iter()`, and `c as u8` on a `char` drew
E_CHAR_AS_NARROW_INT; `karac fix` wrote `s.bytes().iter().map(..)` and
`c as u32 as u8`, and dropped a `.clone()` passed where the solution arm
only borrows, 3 fixes.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 6 fixes; a second run found nothing left. `struct Solution {}`
was added; `cnt[(c - b'a') as usize]` became `cnt[c - b'a']`;
`i32::MAX` became `i32.MAX`; `&&` became `and`; and in the glue
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`[0i32; 26]`, `b'a'`, `*cnt.iter().max().unwrap()`, `1..=mx`, `[0i32;
27]` indexed by `i + 1` and `i - 1`, `c.min(t - c)` and
`dp[i + 1].min(..)` passed as written.
