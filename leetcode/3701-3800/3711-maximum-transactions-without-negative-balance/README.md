# 3711. Maximum Transactions Without Negative Balance

Given an array `transactions`, where
`transactions[i]` is the amount of the
i-th transaction, perform a subsequence
of them in order starting from a balance
of 0, never letting the balance become
negative. Return the maximum number of
transactions that can be performed.

```
transactions = [2,-5,3,-1,-2] -> 4
transactions = [-1,-2,-3] -> 0
transactions = [3,-2,3,-2,1,-1] -> 6
```

**Premium problem -- statement not
officially verified.** This is a LeetCode
premium problem (lock indicated in
secondary listings); the official
statement, examples and constraints were
unreadable here, so the statement above
is the problem as given to this kata from
secondary sources, the examples are the
secondary-source examples and are
mirror-verified (every arm and the Python
mirror produce them), and no official
constraints are claimed or fabricated.
Secondary sources give `1 <= n <= 10^5`
and `-10^9 <= transactions[i] <= 10^9`;
the balance then fits `i64` with room to
spare. Each arm takes `transactions: ref
Vec[i64]` and returns `i64` (the Solution
arm as `Solution.max_transactions`, the
brute arm as `max_transactions_brute`).
The arms also answer outside those
bounds: the empty array answers 0 and
zero transactions are always performable.

The trap is which transaction to drop.
When the balance dips, dropping the
current transaction is not optimal: in
`[2, -5, 3, -1, -2]` the `-5` must go so
the later small negatives can stay,
answering 4.

## Approaches

The star arm is the regret greedy: take
every transaction into a min-heap, and
whenever the balance goes negative,
retract the most negative transaction
taken so far. That restores the balance
at the cost of one count, and the kept
set stays a largest feasible subsequence
of every prefix by exchange. The
Solution arm is DP by count: `dp[c]` is
the largest balance reachable performing
exactly `c` of the transactions seen so
far without going negative, updated
downward in `c` per transaction; a larger
balance at the same count dominates. The
brute arm transcribes the definition:
recurse take/skip over the transactions,
taking only when the balance stays
non-negative, with branch-and-bound
pruning. The differential oracle is a
top-down memoised recursion over
(prefix length, count) returning the best
reachable balance -- no heap, no bottom-up
sweep, no take/skip balance search.

| file | mechanism |
|---|---|
| `maximum_transactions.kara` ★ | regret greedy with a min-heap of taken transactions; `O(n log n)` |
| `maximum_transactions_solution.kara` | DP by count, best balance per count; `O(n^2)` time, `O(n)` space |
| `maximum_transactions_brute.kara` | recursive take/skip over balances with pruning; `O(2^n)` worst case |
| `differential.kara` | three arms against a top-down memoised oracle; structured cases, every array of length <= 6 over {-2,-1,1,2}, 20 big cases, 1000 random cases, scale cases (star n = 100000, Solution n = 2000) |

Idiomatic probing notes.
`PriorityQueue[i64]` as a min-heap
(`push`, `pop().unwrap()` yields the
smallest), iterating
`transactions.iter()`, `Vec.filled(n + 1,
sentinel)` DP tables, recursion with
`mut ref i64`, and `shown.join(" ")` were
all probed with `karac check` and runs
and work as written. No gaps in the kata
itself (classification: none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
with likely user mistakes introduced.
Three mistakes were introduced into
copies of the star arm. (1) Rust path
`PriorityQueue::new()`: `error[E0001]:
`PriorityQueue::new` is Rust's `::` path
-- Kāra writes a path with `.`:
`PriorityQueue.new`` -- fix applied,
recheck clean. (2) Missing dereference,
`balance += x` where `x` is the iterated
`ref i64`: no diagnostic at all, the copy
checks clean as written (auto-deref), so
this likely Rust/Python spelling is simply
accepted. (3) Python `taken.append(*x)`
for `taken.push(*x)`: `error[E0236]: no
method 'append' on type 'PriorityQueue'`
-- accurate but with no suggestion of
`push` and no machine-applicable fix
(`karac fix` exits 1 reporting exactly
that). That is an unfiled actionable
diagnostics gap: a prepared ledger row
is in
`~/workspace/kara-coding/ledger-kata-gaps-3710-3713.jsonl`
(deduped against the legacy ledger; id to
be assigned on filing), so the gap
statement for this kata is
**unfiled, row prepared**, not filed and
not a duplicate.

All three arms print the same 3 lines:
the structured cases `4 0 6 3 0 3 1 2 3
3 4 2 3 4`, a big case of 20 cases of 20
transactions uniform in -10..10 from the
LCG (seed 3711) (`big case: checksum
896107636`), and 1000 random cases
(length 1..14, values in -7..7, seed 3711
fresh) (`1000 random cases: checksum
216436062`). Every checksum folds an
answer as `check = (check * 131 + got) %
1000000007`. `maximum_transactions.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

Cases are the structured harness cases,
every array of length at most 6 over
{-2, -1, 1, 2}, the 20 big harness cases,
the 1000 random harness cases, and
constraint-scale cases: the star arm at
`n = 100000` alternating `1, -1` answers
100000 and all `-1` answers 0; the
Solution arm at `n = 2000` alternating
answers 2000.

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is at least the count of non-negative transactions and at most n |
| P6 | the secondary-source examples and structured cases: 4, 0, 6, 3, 0, 3, 1, 2, 3, 3, 4, 2, 3, 4 |
| P7 | exhaustive arrays of length <= 6 over {-2,-1,1,2} |
| P8 | the 20 big cases fold to 896107636 |
| P9 | the 1000 random cases fold to 216436062 |
| P10 | full-length answers (257) and zero answers (66) occur in those counts |
| P11 | the star arm is deterministic |
| P12-P14 | constraint scale: star alternating 100000, star all -1 answers 0, Solution alternating 2000 |

All 33,496 checks pass: `1000 cases:
checksum 216436062, 33496 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 cases
generated in the loop, each 5000
transactions uniform in -1000..1000 from
the LCG seeded 3711, continuing across
cases. Generation is inside the timed
region. The sink folds each answer with
`fold(check, ans) = (check * 131 + ans) %
1000000007`; every implementation prints
`200 cases: checksum 588420730`, verified
on the Kara bench source (`karac check`
and the built binary), Rust (with and
without overflow checks), C and Python.
`bench.sh` is generated by
`scripts/new-bench.sh`; Go is untested,
no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load elevated at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 33 ms |
| Rust (`rustc -O`) | 39 ms |
| Rust (`rustc -O`, overflow-checks) | 29 ms |
| C (`clang -O3`) | 26 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.61 s |
