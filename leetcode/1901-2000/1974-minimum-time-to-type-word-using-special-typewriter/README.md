# 1974. Minimum Time to Type Word Using Special Typewriter

There is a special typewriter with lowercase English letters `'a'` to
`'z'` arranged in a circle with a pointer. A character can only be typed
if the pointer is pointing to that character. The pointer is initially
pointing to the character `'a'`. Each second, you may perform one of the
following operations: move the pointer one character counterclockwise or
clockwise, or type the character the pointer is currently on. Given a
string `word`, return the minimum number of seconds to type out the
characters in `word`.

```
word = "abc"   ->  5
word = "bza"   ->  7
word = "zjpc"  ->  34
```

**Constraints:** `1 <= word.length <= 100`; `word` consists of lowercase
English letters.

The arms are `fn min_time_to_type(word: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_time_to_type.kara` ★ | the pointer turned the shorter way round the circle from each letter to the next, starting at `a`, over `chars()` with `c as i64`, and one second to type each letter. O(n) |
| `min_time_to_type_bytes.kara` | the ★ arm's sum over the bytes, carried through a `fold` with the byte the pointer rests on, the closure taking the pair apart in its parameter `\|(total, at), b\|`. O(n) |
| `min_time_to_type_zip.kara` | each letter paired with the one before it by zipping the word with itself behind an `a`, the turn forward taken modulo 26 and the shorter of it and the turn back summed. O(n) |
| `min_time_to_type_table.kara` | the turns between every pair of letters worked out once in a table of 26 rows of 26, by walking the circle out from each letter both ways. O(n) |
| `min_time_to_type_solution.kara` | a Rust solution as LeetCode's Rust users write it (`for &c in word.as_bytes()`, `std::cmp::min`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`5 7 34`);
five edges, one `a`, `n` half way round, `o` nearer backwards, `a`
repeated, and `z` one step back (`1 14 13 4 3`); the constraints' most,
100 letters, `an` repeated so that every turn is half way round, `z`
repeated, and random letters (`the most: 1387 101 684`); and 3000 random
cases of 1 to 12 letters (`3000 random cases: 147999 seconds in all,
checksum 703280359`). `min_time_to_type.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, a breadth-first
search over the letters typed and the pointer, agrees with it on 5000
random words of up to 8 letters. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The Rust solution takes 7 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added; `: i32` on the total, which Rust
types from the `i32` it returns and Kāra would make `i64`; `for &c in
word.as_bytes()` to `for c in word.bytes()`; `std::cmp::min` to `min`;
and in the adapter, `Solution::` to `Solution.` and an `as i64` on the
`i32` answer, which widens itself, dropped. Every arm's output matches
on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a breadth-first search over the states, the letters typed so
far and the letter under the pointer, each second turning the pointer
one step either way or typing the letter under it when that is the next
one. It runs 2000 random cases of 1 to 6 letters, every other one drawn
only from `a`, `b`, `y` and `z`, where the turns cross between `z` and
`a`. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | each letter reflected across `a` on the circle, `b` to `z`, `c` to `y` and on, gives the same time |
| P3 | the last letter typed once more costs one more second |
| P4 | the time lies between one second a letter and 14, and is the least only when every letter is `a` |
| P5 | an `a` typed first costs one more second |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 436088989,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the turn back measured on a circle of 25 | P1 1585, P2 1812, P4 106, P6 6340 |
| M2 | ★: the pointer left at `a` after each letter | P1 1475, P3 1695, P6 5900 |
| M3 | bytes: every turn made forwards or backwards as the letters fall, never round | P1 1530, P2 1868, P4 591, P6 1530 |
| M4 | bytes: the pointer started at `b` | P1 2000, P2 1658, P4 122, P5 753, P6 2000 |
| M5 | zip: no `a` before the first letter | P1 1937, P4 1937, P6 1937 |
| M6 | zip: the turn back one step too long | P1 1679, P2 1420, P6 1679 |
| M7 | table: the letter 13 steps away left at no turns | P1 136, P4 9, P6 136 |
| M8 | table: the steps back written one place off | P1 1665, P2 1431, P4 98, P6 1665 |
| M9 | solution: no second to type a letter | P1 2000, P3 2000, P4 574, P5 2000, P6 2000 |
| M10 | solution: the turn's size taken with its sign | P1 1367, P2 1422, P4 919, P6 1367 |

## Benchmarks

The bench draws 100 words of 100 random letters once, and makes 1.5 *
10^6 calls of the ★ arm, each on the word the checksum so far picks.
Kāra, Rust and Go walk the characters, C the bytes up to the terminating
zero, and Python the string. Every implementation prints `1500000 calls:
checksum 922093007`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.20 s against Rust's 0.16 s (0.19 s with overflow checks
on), C's 0.16 s and Go's 0.52 s; Python takes 19.0 s.
