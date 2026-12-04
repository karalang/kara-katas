# 1773. Count Items Matching a Rule

You are given an array `items`, where each `items[i] = [typei, colori, namei]` describes the type, color, and name of the `i`th item. You are also given a rule represented by two strings, `ruleKey` and `ruleValue`. The `i`th item is said to match the rule if one of the following is true: `ruleKey == "type"` and `ruleValue == typei`; `ruleKey == "color"` and `ruleValue == colori`; `ruleKey == "name"` and `ruleValue == namei`. Return the number of items that match the given rule.

```
items = [["phone","blue","pixel"],["computer","silver","lenovo"],["phone","gold","iphone"]], ruleKey = "color", ruleValue = "silver"  ->  1
items = [["phone","blue","pixel"],["computer","silver","phone"],["phone","gold","iphone"]], ruleKey = "type", ruleValue = "phone"    ->  2
```

**Constraints:** `1 <= items.length <= 10^4`, `1 <= typei.length, colori.length, namei.length, ruleValue.length <= 10`, `ruleKey` is equal to either `"type"`, `"color"`, or `"name"`, and all strings consist only of lowercase letters.

The arms are `fn count_matches(items: Vec[Vec[String]], rule_key: String, rule_value: String) -> i32`.

## Approaches

| file | mechanism |
|---|---|
| `count_matches.kara` ★ | the rule's key picks a field's place by a `match` on `rule_key.as_str()`, and the items whose field there equals the value are counted with `filter` and `count`. O(n) |
| `count_matches_loop.kara` | a plain loop: each item's field compared under an `if` chain on the key, a counter raised on a match. O(n) |
| `count_matches_fields.kara` | each item read into a struct with named fields, and the key a method that returns the field it names as a `Str`. O(n) |
| `count_matches_position.kara` | the field's place found by looking the key up in a constant `Array` of the keys with `position`, then a `fold` over the items. O(n) |
| `count_matches_solution.kara` | a Rust solution as LeetCode's Rust users write it (`match rule_key.as_ref()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`1 2`); five edges, one item matching and not, a rule by name, a value that is another field's, and every item matching (`1 0 1 0 2`); the constraints' most, 10000 items of words up to 10 letters, then 10000 of words from two letters so that many match (`the most: 1 2476 1233 1238`); and 3000 random cases of 1 to 20 items (`3000 random cases: checksum 994283564`). `count_matches.py` mirrors the ★ arm, and its output is byte-identical. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, loop and fields arms check clean as first written, apart from the test harness's `let key = keys[..]`, which would move a `String` out of an index; `karac fix` wrote `ref keys[..]`. The position arm's constant was first written with Rust's array type, `[Str; 3]`, which `karac fix` wrote as `Array[Str, 3]`. The Rust solution's `rule_key.as_ref()`, Rust's `AsRef<str>` borrow, was refused as "no method 'as_ref' on type 'String'" with no fix (B-2026-12-04-53, fixed at kara 46c9e63c57). That is fixed in the compiler: the refusal now names `.as_str()`, Kāra's `Str` view of a string (library/strings.md), and `karac fix` writes it. The solution then takes one round of 10 fixes by `karac fix`'s count, the harness's `ref` among them, and its diff is: `struct Solution;` to `struct Solution {}`, `Vec<Vec<String>>` to `Vec[Vec[String]]` in both signatures, `as_ref()` to `as_str()`, and `Solution::` to `Solution.`. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: an item matches when the key is `"type"` and the value is its type, or `"color"` and its color, or `"name"` and its name. LeetCode's examples, the edges, and 1992 random cases of 1 to 12 items of 1 to 3 letters from the first 1 to 4 of the alphabet, each rule's value drawn the same way. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | from none of the items to all of them |
| P3 | the items in reverse give the same count |
| P4 | the items twice give the count twice |
| P5 | one more item that matches adds one |
| P6 | the ★ arm's answer |

The differential's list of cases first used the edge lists `shop`, `one` and `same` more than once each, moving them on first use; check refused the later uses, and `karac fix` cloned every use but the last. The same round dropped an `as i64` the `lossless_cast` lint found widening implicitly. All 60,000 checks pass on every arm: `2000 cases: checksum 665178474, 60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, reading the statement the same way, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the color rule read from the name | P1 313, P5 666, P6 1252 |
| M2 | ★: the items that do not match counted | P1 1934, P5 2000, P6 7736 |
| M3 | loop: the color rule read from the type | P1 303, P5 666, P6 303 |
| M4 | loop: each match counted twice | P1 867, P2 102, P5 2000, P6 867 |
| M5 | fields: the color rule read from the name | P1 313, P5 666, P6 313 |
| M6 | fields: the type and the name read the wrong way round | P1 617, P5 1334, P6 617 |
| M7 | position: the keys listed with type and color swapped | P1 604, P5 1327, P6 604 |
| M8 | position: the items that do not match counted | P1 1934, P5 2000, P6 1934 |
| M9 | solution: the name rule read from the color | P1 315, P5 673, P6 315 |
| M10 | solution: the first match not counted | P1 867, P4 867, P5 1133, P6 867 |

## Benchmarks

The bench builds 10000 items once, each field a word of 1 to 3 letters from the first 3 of the alphabet, and makes 6000 calls of the ★ arm, each rule's key and value drawn from the checksum so far. Every implementation prints `6000 calls over 10000 items: checksum 926972902`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.39 s against Rust's 0.44 s (0.44 s with overflow checks on), C's 0.16 s and Go's 0.44 s; Python takes 2.5 s.
