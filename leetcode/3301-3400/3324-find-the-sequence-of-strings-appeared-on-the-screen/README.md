# 3324. Find the Sequence of Strings Appeared on the Screen

Alice types the string `target` on a keyboard with two keys: key 1
appends an `a` to the screen, and key 2 changes the screen's last
letter to the next one in the alphabet, `z` going round to `a`. The
screen starts empty. Return every string that appears on the screen as
she types `target` with the fewest presses, in order.

```
target = "abc"  ->  ["a","aa","ab","aba","abb","abc"]
target = "he"   ->  ["a","b","c","d","e","f","g","h","ha","hb","hc","hd","he"]
```

**Constraints:** `1 <= target.length <= 400`, `target` is lowercase
English letters.

## Approaches

| file | mechanism |
|---|---|
| `screen.kara` ★ | typed as Alice types it: one `Vec[u8]` buffer; for each letter, an `a` pushed, then the last byte moved on until it is the target's, the buffer copied out with `String.from_utf8` after every press. O(26 n^2) |
| `screen_prefix.kara` | each string is a prefix of the target and one letter: for each place, the typed part cut with `substring`, and each letter of the `char` range `'a'..=c` added in an f-string. O(26 n^2) |
| `screen_flat.kara` | one iterator chain: each place `flat_map`ped to its run of letters from `b'a'..=bytes[i]`, each joined after the slice of bytes so far and read back as a `String`. O(26 n^2) |
| `screen_keys.kara` | the presses first, as a `Vec` of an `enum Key`, then played on a `String` with `push` and `pop`, the next letter made with `char.try_from` on the code point. O(26 n^2) |
| `screen_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `String` grown with `push('a')`, its last char read with `chars().last()`, popped and pushed back one on as `(last as u8 + 1) as char`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and two more
(one letter, and a `z` that takes every key 2 press there is), one per
line; then three targets of 400 letters, the constraints' most (all
`z`, all `a`, and drawn at random), each folded to a count of strings,
of letters, and a checksum; then 2000 random targets of 1 to 30
letters, from the first 1 to 26 letters of the alphabet, folded into a
count and a checksum. `screen.py` mirrors the ★ arm, and its output is
byte-identical.

```
[a, aa, ab, aba, abb, abc]
[a, b, c, d, e, f, g, h, ha, hb, hc, hd, he]
[a]
[a, b, ba, bb, bc, bd, be, bf, bg, bh, bi, bj, bk, bl, bm, bn, bo, bp, bq, br, bs, bt, bu, bv, bw, bx, by, bz]
10400 strings, 2085200 letters, checksum 941237391
400 strings, 80200 letters, checksum 446590442
5147 strings, 1042190 letters, checksum 132239562
2000 random targets: 226875 strings, checksum 236907438
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every sequence of key presses, shortest first, each
played from the empty screen, key 2 refused on an empty screen and
turning `z` to `a`; the first that ends at the target gives the
screens. It draws 2000 random targets of 1 to 3 letters from the first
1 to 4 of the alphabet, and a letter to add for P4, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | as many strings as each letter's place in the alphabet, added up; each as long as the one before or one longer, and the last the target |
| P3 | each string the target's first letters but one, and then a letter no later than the target's in that place |
| P4 | one more letter on the target: the same strings, then that letter's run |
| P5 | every letter of the target made an `a`: its prefixes, one by one |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 targets, 6944 strings: checksum 717446920, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same targets, over `itertools.product` of the two keys
for each length in turn, gives the same count and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the screen not copied out after a key 1 press | P1 2000, P2 2000, P4 79, P5 2000, P6 2000 |
| M2 | ★: key 2 stopped one letter short | P1 1213, P2 1213, P3 706, P6 1213 |
| M3 | prefix: the target's own letter left out of each run | P1 2000, P2 2000, P4 79, P5 2000, P6 2000 |
| M4 | prefix: only the first half of what was typed kept | P1 1315, P2 1315, P3 485, P4 2000, P5 1315, P6 1315 |
| M5 | flat: the first letter's run left out | P1 2000, P2 2000, P5 2000, P6 2000 |
| M6 | flat: the new letter put in front | P1 886, P2 736, P3 886, P6 886 |
| M7 | keys: one key 2 press too many for each letter | P1 2000, P2 2000, P3 2000, P5 2000, P6 2000 |
| M8 | keys: key 1 puts a `b` on the end | P1 2000, P2 2000, P3 2000, P5 2000, P6 2000 |
| M9 | solution: the screen not kept after a key 1 press | P1 2000, P2 2000, P4 79, P5 2000, P6 2000 |
| M10 | solution: the screens returned last first | P1 1642, P2 1642, P4 2000, P5 1315, P6 1642 |

## Benchmarks

The bench runs the ★ arm on 3200 random targets of 400 letters, the
constraints' most, all drawn before any is answered, in all five
languages, each string folded by its length and last letter. Every
implementation prints `3200 targets of 400 letters: 17285541 strings,
checksum 363204713`. Each copies every screen into a string of its
own, as the ★ arm does: Rust a `String`, C a `malloc`ed buffer, Go
`string(screen)`, and Python `bytearray.decode`.

BENCHTAB

## Verification

All five arms print the same output as `screen.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ and prefix arms checked clean as written: `screen[last] += 1` on
a `u8`, `String.from_utf8(..).unwrap()`, `chars().enumerate()`, a
`char` range `'a'..=c` and an f-string joining a `String` and a `char`.
The other two each took one machine fix. In the flat arm, Rust's
`move |letter| ..` inside the `flat_map` drew E_MOVE_NOT_USED, and
`karac fix` deleted the `move`. In the keys arm, `char.from_u32(..)`
drew E0236, and `karac fix` made it `char.try_from(..).ok()`. A byte
range `b'a'..=bytes[i]` mapped through a closure, `bytes[0..i].to_vec()`,
an `enum` matched by `Key.Append` and `Key.Next`, and `c as i64 - 'a'
as i64` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 11 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<String>` became `Vec[String]`; `Vec::new()` and
`String::new()` became `Vec.new()` and `String.new()`; `(last as u8 +
1) as char` became `(last as u32 as u8 + 1) as char`, a `char` reaching
`u8` through its code point; and in the glue `&String` became `ref
String`, `Solution::` became `Solution.` and `target.clone()` was
dropped. `cur.chars().last().unwrap() != c` and `cur.pop().unwrap()`
passed as written.
