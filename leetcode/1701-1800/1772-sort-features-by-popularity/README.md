# 1772. Sort Features by Popularity

You are given a string array `features` where `features[i]` is a
single word representing the name of a feature of a product you are
working on. You have made a survey where users have reported which
features they like. You are given a string array `responses`, where
each `responses[i]` is a string containing space-separated words.

You want to sort the features in non-increasing order by the number
of responses that mention them. You also want to sort two features
by their original order in `features` if they occur the same number
of times in the responses. Notice that repeating the same feature
multiple times in a response does not count it multiple times.

Return the features in sorted order.

```
features = ["cooler","lock","touch"]
responses = ["i like cooler cooler","lock touch cool","locker like touch"]
  ->  ["touch","cooler","lock"]        (touch 2, cooler 1, lock 1)
features = ["a","aa","b","c"]
responses = ["a","a a a a a","b a","b a","b a","b a","c"]
  ->  ["a","b","c","aa"]               (a 6, b 4, c 1, aa 0)
```

**Constraints:** `1 <= features.length <= 100`,
`1 <= responses.length <= 100`, feature and response words are
lowercase letters, features are distinct. The harness and bench
draw past the length constraints (1000 features, 100000 / 50000
responses) to probe at scale; generated feature names are `f` plus
three base-26 letters, and response words are noise 1 time in 10,
else a feature skewed toward low indices.

Each arm is
`fn sort_features(features: Vec[String], responses: Vec[String]) -> Vec[String]`
(the solution arm as `Solution.sort_features`, taking `own` arrays;
the brute arm is named `sort_features_brute`).

## Approaches

| file | mechanism |
|---|---|
| `sort_features.kara` ★ | counts in a `Map[String, i64]`, a second `Map[String, i64]` holding the last response each feature was counted in so repeats inside one response count once, then a stable `sort_by` on the count descending. O(words + F log F) |
| `sort_features_solution.kara` | the Solution template's arm: each response split into a `Set[String]` of its words, feature words bump the count map, indices sorted by the explicit `(-count, index)` key. O(words + F log F) |
| `sort_features_brute.kara` | word-boundary substring scan of every feature in every response (`lock` does not match inside `locker`), then repeated best-remaining selection on (count desc, index asc). O(F · R · L + F²) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ arm relies on `sort_by` being stable for the tie rule, so
that was probed first: 5000 items over 5 keys sorted by key
descending keep their input order within each key (and 2000 items
under `sort_by_key` likewise). The solution arm carries the
explicit `(-count, index)` tiebreak instead, so the two spellings
cross-check each other in the differential. No other workaround
was needed: `Map[String, i64]` lookup by a borrowed split word
(`counts.contains_key(w)`, `counts.get(w)`), index-assign
increment by the borrowed word (`counts[w] += 1`), `Set[String]` collected
from `split(" ")`, and a comparator closure capturing the count
map all work as written. One small note from the harness:
building a generated name needs `((97 + i % 26) as u8) as char` —
a direct `i64 as char` cast is rejected
(`error[E_INT_AS_CHAR]`), with `char.try_from(n)` as the suggested
spelling.

The ★ and solution arms print the same 3 lines: LeetCode's two
examples plus a prefix pair and no responses
(`[touch,cooler,lock] | [a,b,c,aa] | [locker,lock] | [b,a]`);
1000 features and 100000 generated responses of 6 words
(`1000 features, 100000 responses: checksum 182354929`, the
checksum folding result indices); and 2000 random cases of 1 to 8
features drawn from a 12-word pool with prefix pairs (`a`/`aa`,
`lock`/`locker`, `cool`/`cooler`, `feat`/`feature`), 0 to 9
responses whose words are features, `s`-affixed decoys, or noise
(`2000 random cases: checksum 987035404`). The brute arm prints the
same first and third lines, but its big line runs the same draws
on their first 2000 responses only (`first 2000 of 100000
responses, 1000 features: checksum 818016527`).
`sort_features.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
statement read literally: a feature counts a response when one of
its split words equals the feature, and a stable insertion sort
orders indices by count descending. 1500 random cases drawn like
the harness's random cases. Every case is drawn before any arm
answers.

| | property |
|---|---|
| P1 | every arm's answer = the literal answer (index checksum) |
| P2 | every arm's answer is a permutation of the features |
| P3 | counts are non-increasing along the ★ answer, ties in original order |
| P4 | a response mentioning every feature once (+1 to all counts) changes nothing |
| P5 | a pure-noise response changes nothing |
| P6 | reversing the responses changes nothing |

All 15,000 checks pass: `1500 cases: checksum 668192152, 15000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 10 rounds of 50000 responses of 6
words over 1000 features, generated as in the harness. Every
implementation prints
`10 rounds of 50000 responses, 1000 features: checksum 479449119`.
Rust keys its maps on borrowed word slices and uses the stable
`sort_by`; Go uses a `map` plus `sort.SliceStable`; Python a
`dict` plus stable `sorted`; C an open-addressing hash table keyed
on the feature name (word slices hashed in place, responses in
one arena) and `qsort` on indices with the explicit
(count desc, index asc) tiebreak its instability needs.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`;
no hyperfine measurements are recorded yet. A manual container run
(kāra `build --release`, `rustc -O`, `gcc -O3`, medians of 7;
python median of 3; load about 3.7/2.6/2.2 before and 4.3/2.9/2.3 after, so treat
these as noisy) gave: kāra 824 ms, rust 408 ms, rust
(overflow-checks=on) 501 ms, c (gcc) 122 ms, python 2945 ms.
Kāra is about 2.0× the wrapping Rust build here; the per-word
work is split + two `Map[String, i64]` probes, with an owned
key allocated on each counted mention's `last_seen` insert,
where Rust keys both maps on borrowed word slices. The Go
mirror is written but untested (no Go toolchain in the container).
