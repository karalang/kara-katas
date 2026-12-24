# 3481. Apply Substitutions

You are given a list `replacements` of `[key, value]`
pairs, where each `key` is a single uppercase letter
and each `value` is a nonempty string of at most 8
characters that may contain placeholders of the form
`%K%` referring to other keys. You are also given a
`text` consisting of every key's placeholder, in
some order, joined by `_`. Replace every placeholder
by its key's value, recursively, until no
placeholder remains, and return the fully
substituted text. There are no cycles and every
reference is valid.

```
replacements = [["A","abc"],["B","def"]],
text = "%A%_%B%"                                ->  "abc_def"
replacements = [["A","bce"],["B","ace"],["C","abc%B%"]],
text = "%A%_%B%_%C%"                            ->  "bce_ace_abcace"
```

**Constraints:** `1 <= replacements.length <= 10`;
keys are unique single uppercase letters; each value
is nonempty, at most 8 characters, and may contain
`%K%` placeholders for other keys; `text` is all the
keys' placeholders joined by `_` in some order; the
placeholder graph is acyclic. Each arm is
`fn apply_substitutions(replacements:
Vec[Vec[String]], text: String) -> String` (the
solution arm as `Solution.apply_substitutions`; the
brute arm as `apply_substitutions_brute`), keeping
LeetCode's own method name (`applySubstitutions`)
for the question.

## Approaches

A placeholder's expansion depends only on its key,
never on where it appears, so the whole problem is
computing each key's fully expanded value once --
or, in the brute arm, not bothering to. The three
arms differ in how they schedule that work:
depth-first on demand with a cache, bottom-up in
topological order, or not at all, re-expanding the
whole text pass by pass.

| file | mechanism |
|---|---|
| `apply_substitutions.kara` ★ | memoised depth-first expansion: raw values in a `Map[String, String]`, expanding a key scans its value once splicing in the recursively expanded value of each `%K%` placeholder and copying literal chars through, then stores the finished expansion in a cache `Map` so a key referenced many times (the doubling chain references each key twice) is expanded once and later references are cache hits; the text is scanned the same way; O(total expanded length) |
| `apply_substitutions_solution.kara` | the Solution template's arm, topological (Kahn) bottom-up resolution with no recursion: build the dependency graph over key indices (a value's placeholders are its dependencies, counted with multiplicity in a pending counter, with reverse edges to dependents), queue the keys with no pending dependencies, and pop keys resolving each by splicing its dependencies' already-resolved expansions into its value, decrementing dependents and queueing any that reach zero; the text is assembled from the resolved table; O(total expanded length) |
| `apply_substitutions_brute.kara` | no graph, no cache, no hand-scanned placeholders: while any `%` remains, sweep the replacement list in order replacing every occurrence of each `%K%` in the current whole string with K's raw value (`String.replace`, all occurrences at once), repeating passes because a pass can introduce placeholders for keys already swept; the longest placeholder chain present strictly shortens each pass, so at most `n + 1` passes run, each rebuilding the full intermediate string per replacement |
| `differential.kara` | the three arms against a literal oracle that expands each key by linear search and plain recursion with no memo table, twelve more properties |

Idiomatic probing notes. `String.replace` worked
exactly as hoped for the brute arm -- all
occurrences at once (`"%A%%A%".replace("%A%", "ab")`
is `"abab"`) -- and `String.contains("%")` drives
its loop, so no feature gap there. Also probed and
used as written: `Map[String, String]` and
`Map[String, i64]` via `Map.new()`, `insert`,
`contains_key` and `get(key).unwrap()`;
`template.chars().collect()` into `Vec[char]` with
`chars[i] == '%'` and `String.push(char)` /
`push_str` building; `s.bytes().iter()` folding
`u8` bytes straight into an `i64` checksum (an
explicit `as i64` draws a `lossless_cast` warning --
the widening is implicit); `want.split("_")`
collecting to `Vec[Str]`, mapped back to
`Vec[String]` with `f"{p}"` for `join`;
`f"%{key}%"` placeholder construction;
`Vec.filled(n, "")` for the resolved table; and a
`(Vec[Vec[String]], String)` tuple return
destructured at the call site for the harness
generator. The ownership corrections were the usual
ones, all diagnosed precisely: `cache.get(key)
.unwrap()` is a `ref String` that cannot be moved
out of the map (`E0200` / `borrow_projection_copy`,
fixed with `.clone()`), moving `r[0]` / `r[1]` out
of a borrowed replacement pair (`E0515`, fixed with
`.clone()`), passing the cache on recursively
without the call-site marker (`E0218`, fixed with
`mut cache`), and `redundant_clone` warnings where
a clone fed a merely-borrowing parameter (dropped).
One structural note: a first draft factored the
template scan into a helper mutually recursive with
`expand_key`, which drew
`note[L0002]: mutual recursion group resolved by
fixed-point inference`; the scan is inlined into
`expand_key` and `apply_substitutions` instead, so
only plain self-recursion remains and `karac check`
is clean on every file. No feature gap found;
nothing here needs a ledger row.

All three arms print the same 3 lines: the examples
above plus a single key (`x`), a single 8-char
literal value, a three-key chain listed forwards
and in reverse (both `z_z_z`), a diamond
`A = %B%%C%` over a shared `D` (`fdef_fd_ef_f`), a
doubled reference (`abab_ab`), literals around two
placeholders (`xpq_p_q`), the text in shuffled
order (`c_a_b`), non-consecutive keys `Z`/`Q`
(`zoq_zo`), an 8-char value holding two placeholders
(`pqxy_p_q`), a three-key doubling chain
(`ab_abab_abababab`), a placeholder at the start and
at the end of a value (`yzx_yz`, `xyz_yz`), literals
on both sides (`mon_o`), two keys sharing one
dependency (`ww_w_w_w`), and the full ten-key chain
into `"end"`, space-joined (`abc_def bce_ace_abcace
x abcdefgh z_z_z z_z_z fdef_fd_ef_f abab_ab xpq_p_q
c_a_b zoq_zo pqxy_p_q ab_abab_abababab yzx_yz
xyz_yz mon_o ww_w_w_w
end_end_end_end_end_end_end_end_end_end`); a big
case, the doubling chain on all ten keys (`A =
"ab"`, each later value `"%prev%%prev%"`, every key
in the text), whose result is 2055 chars (segment
lengths 2, 4, ..., 1024 plus 9 separators) while
every value stays within 8 chars, sized so the
brute arm's whole-text passes still finish, printed
as length plus checksum rather than in full (`big
case: length 2055 checksum 41812185`); and 2000
random DAG cases from the LCG (seed 3481: `n = 1 +
r % 10` keys `A`.., each value 1..3 tokens -- with
probability 1/3 a placeholder for a strictly
higher-index key, so no cycle can form, when it
still fits in 8 chars, else a run of 1..3 lowercase
letters truncated at 8 chars -- and the text every
key's placeholder joined by `_` in a Fisher-Yates
shuffled order, draws in exactly that order in every
mirror, discarded draws included) (`2000 random
cases: checksum 721317084`). The checksum folds in
each result's length and then each byte as `check =
(check * 131 + code) % 1000000007`.
`apply_substitutions.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: expand a key by finding its
value with a linear search and recursively expanding
every placeholder in it, with no memo table -- a
shared key is re-expanded at every reference,
exactly as the statement reads. 1500 random DAG
cases from the LCG, generated exactly as the harness
generates them, so shared references, diamonds and
chains up to depth 9 are all common; generated
values never contain `_` or a stray `%`, which is
what makes the separator properties exact.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | no `%` survives full substitution |
| P3 | the result holds exactly `n - 1` underscores, the text separators |
| P4 | the result is at least `2n - 1` chars (each segment nonempty, plus separators) |
| P5 | splitting the result on `_` recovers exactly `n` segments |
| P6 | reversing the order replacements are listed in preserves the result |
| P7 | reversing the text's placeholder order reverses the result's segments |
| P8 | the highest-index key references nothing, so alone it expands to its raw value |
| P9 | idempotence: re-applying the substitutions to the finished result changes nothing |
| P10 | with every value replaced by the literal `"x"`, the result is `n` copies of `"x"` joined by `_` |
| P11 | every segment is nonempty |
| P12 | the first segment is the literal expansion of the text's first key |
| P13 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum
732458784, 24000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle result's length
and bytes as in the harness.

## Benchmarks

The bench runs the ★ arm on 5000 copies of the
doubling chain: ten keys `A`..`J` with `A = "ab"`
and each later value `"%prev%%prev%"`, text every
key's placeholder joined by `_`, so each result is
2055 chars (segment lengths 2, 4, ..., 1024 plus 9
separators), folding each result's length and then
each byte into the checksum. Every implementation
prints `5000 cases: checksum 93719220`; that sink
was verified identical across the Kara (via
`karac __mir-run`), Rust, C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside the
timed region for every implementation: per case it
rebuilds the ten replacement pairs and the text
(flat static arrays and a letter-indexed cache array
in the C mirror, where the other mirrors allocate a
vector of pairs and a map per case), so construction
and the memoised expansion -- some 2000 chars of
cached segment copying per case -- are the same
order of magnitude. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.4, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 162 ms, Rust 140 ms (137 ms overflow-checks), C 96 ms, Python 955 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
