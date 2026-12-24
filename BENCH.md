# kara-katas — bench protocol

Per-kata benchmark setup. Each kata under `leetcode/*/` ships a `bench/bench.sh` that compares Kāra against same-shape implementations in Rust, C, Go (and Python where useful) on the same algorithmic workload. Workloads with no cross-iteration data dependency also add a *parallel lane* comparing Kāra's auto-par to Rust's `rayon` and Go's goroutines. This document is the protocol every kata `bench.sh` follows.

Mirror of [`karac-rust/bench/README.md`](../karac-rust/bench/README.md) — the discipline is shared between the kata corpus (runtime perf) and the karac-rust compile-quality tracks.

## What's measured

| Dimension | Tool | Discipline |
|---|---|---|
| Runtime elapsed time | `hyperfine` | `--warmup` + `--runs` tuned per workload duration (see below) |
| Runtime peak memory | `/usr/bin/time -l` (macOS BSD time) | Single sample; memory is stable run-to-run |
| Compile peak memory | `/usr/bin/time -l` | Single sample; artifact deleted before invocation for cold compile |
| **Compile elapsed time** | `hyperfine` | New — added 2026-05-20; matches karac-rust compile-speed gate |

Every kata's `bench.sh` also serializes all of the above into a machine-readable `bench/results.json`, consolidated corpus-wide into one `bench-results.json` for dashboards. Format + the `bench-lib.sh` emission API are specified in [`BENCH_JSON.md`](BENCH_JSON.md); the worked references are kata #1 (seq-only, multi-approach) and #204 (par lane) `bench/bench.sh`.

## Hyperfine discipline

- **Short workloads (<50ms)**: `hyperfine --warmup 5 --runs 30 --shell=none`. At low run counts (10), startup jitter swamps the signal; 30 runs drowns it out.
- **Long workloads (>1s)**: `hyperfine --warmup 2 --runs 10 --shell=none`. Already <2% RSD at 10 runs; bumping runs adds wall-time without information.
- **Cold compile-elapsed**: `hyperfine --warmup 1 --runs 10 --prepare 'rm -f <artifact>' --shell=none`. The `--prepare` deletes the build artifact before each run so every invocation measures a full cold compile.

## Comparison baselines

Per kata, ship sibling implementations. Each kata picks the subset of comparators its workload's lanes call for (see *Lanes* below for what "lane" means here).

### Seq lane — always required

Every kata's bench has at least the seq lane: single-threaded, no library help, same algorithm across all comparators. This is the **load-bearing per-core compiler-quality comparison** — what the kata corpus is primarily for.

- **Kāra**: `<approach>.kara` — the workload as written in Kāra. Built with `karac build` for codegen-mode runtime perf; also runnable via `karac run` for interpreter perf (where applicable).
- **Rust**: `<approach>.rs` — semantic peer (same LLVM backend, monomorphization, ownership). Built with `rustc -O`. The honest single-thread comparison.
- **C**: `<approach>.c` — codegen calibration point. Built with `clang -O3`. Same LLVM backend as Kāra and Rust; gap to C is the cost of the higher-level abstractions both Kāra and Rust pay.
- **Go**: `bench/go-seq/main.go` + `go.mod` — separate cross-runtime data point. Built with `go build` (Go has no `-O` flag; default is already optimized). Has been a standing baseline since 2026-05-21 (was "launch-only" in the prior protocol — upgraded after kata #204 surfaced a real per-core gap worth tracking continuously, not just at launch).
- **Python (optional)**: `<approach>.py` — ergonomic foil. Establishes the "is the perf cliff worth the syntax?" framing. Often skipped from the timed run for large-N workloads (Python at N=10⁷ trial-division takes ~30s; gate behind `KARA_BENCH_INCLUDE_PY=1` if so).

### Par lane — when the workload admits parallelism

When the workload's outer loop has no cross-iteration data dependency, the kata adds a **parallel lane**. The comparison shifts from "is Kāra's compiler at parity?" to "is Kāra's built-in auto-par competitive with neighboring languages' parallel offerings?"

- **Kāra**: `bench/<approach>.kara` — same source as the seq mirror but with `#[par_order_free]` (or whatever parallel attribute fits) on the outer loop. Exercises the karac runtime's auto-par path (`karac_mir_task_spawn` today; `karac_par_reduce` before the v2 backend).
- **Rust + rayon**: `bench/rayon/` — its own Cargo project (rayon is a third-party crate; no `rustc` single-file path). Carries `Cargo.toml` + `Cargo.lock` (committed for reproducibility) + `src/main.rs` using `.into_par_iter().filter(...).collect()` or whichever rayon idiom matches the shape.
- **Go goroutines**: `bench/go-par/` — its own Go module (each Go executable needs a module root). `goroutines + sync.WaitGroup`, per-worker private slice, final merge — mirrors Kāra and rayon's per-worker-partials shape.

A kata without an obvious parallel lane (e.g., kata-7 reverse-integer, where each call is independent but the workload's per-call work is too small to amortize dispatch) stays seq-only. The decision is per-kata; not every workload benefits from a par lane.

### Lanes — what the framing means

A **lane** is a comparator class within which apples-to-apples wall-clock comparisons make sense. The two lanes in this protocol are *seq* (single-threaded codegen quality) and *par* (parallel-runtime quality). **Cross-lane comparisons are explicitly not meaningful** — e.g. "parallel Kāra is N× faster than single-threaded Rust" conflates the language's compiler quality with whether the comparator opted into parallelism, and would silently let a parallel win mask a per-core regression. Each kata's README quotes ratios *within* lanes, never *across* them.

The two-lane discipline locked in after kata #204 (2026-05-21) — see [`leetcode/0201-0300/204-count-primes/README.md § Comparison framing`](leetcode/0201-0300/204-count-primes/README.md) for the worked example.

### Implicit auto-par — when karac parallelizes the seq mirror

The par-lane subsection above describes *explicit* opt-in via `#[par_order_free]`. Karac also has **implicit** auto-par paths that fire on a seq-mirror source without any attribute — most prominently the post-`74f81cd` reduction-recognition pass that rewrites `let mut acc = 0; while … { acc += f(…); }` shapes into a parallel dispatch (`karac_par_reduce` on the legacy backend, the M4 task runtime since v2) when the body is non-memory-bound and per-iter cost clears the runtime gate. The seq mirror is silently elevated into a par-flavored binary; the seq-lane comparator set (rustc-O / clang-O3 / `go build`) stays single-threaded, and the resulting wall-time ratio is **cross-lane**.

This protocol locked in 2026-05-23 after kata #91 and kata #4 hit it in opposite ways — see [`leetcode/0001-0100/91-decode-ways/README.md`](leetcode/0001-0100/91-decode-ways/) (wasteful activation, karac-fixed) and [`leetcode/0001-0100/4-median-of-two-sorted-arrays/README.md`](leetcode/0001-0100/4-median-of-two-sorted-arrays/) (legitimate win, both numbers reported) for the worked examples.

**Detection.** Two signals at the bench-output level:

- `KARAC_MIR_LL=/tmp/p.ll karac build bench/<approach>.kara && grep -c 'call.*@karac_mir_task_spawn' /tmp/p.ll` — a non-zero count means the build picked up auto-par dispatch. **Read the IR, not the binary:** since kara a54f99f726 (2026-10-31) a macOS executable exports `main` alone, so `nm` finds no runtime symbol on any build and an `nm` check reads every binary as sequential. (On Linux, or on a binary built before that, `nm -gU target/<approach>_kara | grep karac_mir_task_spawn` still works.) The same check on the `KARAC_AUTO_PAR=0` twin must find none. The dispatch is the M4 task runtime: `karac_mir_group_*` and `karac_mir_task_run` show up alongside, and the in-order twin is kept as `karac.main.seq`. **Builds before the v2 backend (2026-10-22) used a different runtime:** there the symbol was `karac_par_reduce` (with `karac_reduce_init_<op>_<ty>`, `karac_reduce_combine_<op>_<ty>`, `karac_reduce_worker_<N>`), and older READMEs and bench.sh comments still name it. Grepping a current binary for `karac_par_reduce` finds nothing even when auto-par fired. Also note auto-par was default-OFF from kara@1de29e940b (2026-10-06) until kara@72ce9e026c (2026-10-26); a default `karac build` in that window produced a sequential binary.
- Hyperfine's `User-CPU` row substantially exceeds `Wall time` (CPU% well above 100% — typically 200–600% on M-class hardware) for a kata whose `.kara` source has no `par` keyword.

If both fire, the run is cross-lane against single-threaded comparators. Treat the result as par-lane data, not seq-lane.

**Decision — wasteful activation vs legitimate win.** Two outcomes are possible:

- **Wasteful (kata #91 path).** Auto-par fires but produces *no* wall-time win (or a regression) on top of a hot single-threaded baseline. Typically caused by a cost-model false-positive — e.g. the kata-91 prologue's `let zero: u8 = b'0';` mis-classified as non-constant pushed the prologue into a 4-branch `karac_par_run`, the captured `let l = 80` became an opaque load downstream, and LLVM lost a constant-propagation chain costing tens of ms. **The fix lives in karac, not in the kata** — per the project's "no workarounds — fix the compiler" discipline, file a karac CR that closes the cost-model gap; the kata's bench.sh stays single-binary. Kata 91's `1f3f498` is the worked example: added `ExprKind::ByteLit` to `stmt_is_constant_init`, par activation stopped firing, the kata's binary dropped 263 KiB and wall dropped 34 ms.
- **Legitimate (kata #4 path).** Auto-par fires *and* produces a real wall-time speedup (typically 2–4× on M-class hardware) at the cost of additional total CPU and a binary footprint for the parallel machinery (+263 KiB for legacy's `karac_par_reduce`; about +84 KB for the v2 task runtime over its seq twin, measured on katas 1/4/5 on 2026-10-29). This is the language-level value-add karac is designed to deliver. The protocol below covers reporting it honestly without misleading cross-lane headlines.

**MANDATORY when auto-par fires (implicit OR explicit): build the par-lane comparators.** A legitimate auto-par win is the corpus's single most important commercial result — *Kāra got a parallel speedup with no parallel code*. Reporting Kāra's auto-par wall time **in isolation, against nothing**, throws that away: a reader can't tell whether it beats what a Rust/Go programmer would hand-write. So whenever the kara binary picks up `karac_par_reduce` (a call of `@karac_mir_task_spawn` in its `KARAC_MIR_LL` IR, see Detection above; `karac_par_reduce` on pre-v2 builds), the kata **must** ship four par rows comparing the SAME reduction:

- **Kāra (auto-par)** — the default `karac build` binary; NO parallel source.
- **C + pthreads** (`<approach>_par.c`, `clang -O3 … -lpthread`) — the **bare-metal FLOOR**: a fixed pool of `_SC_NPROCESSORS_ONLN` threads (spawn once, chunk the range, join+merge), raw OS threads with no runtime/work-stealing/GC. NOT an ergonomic competitor — it calibrates how much auto-par leaves on the table vs metal, exactly as `clang -O3` is the seq-lane codegen floor. (pthreads not OpenMP — Apple clang has no `-fopenmp`/libomp by default, and raw threads are the truer "metal".)
- **Rust + rayon** (`bench/rayon/`, own Cargo project, `.into_par_iter()`) and **Go goroutines** (`bench/go-par/`, chunk + `WaitGroup` + partial-merge) — the *ergonomic competitors* a programmer reaches for.

The headline is *Kāra-auto-par vs the C metal floor vs hand-tuned rayon/goroutines* — within the par lane — plus the buyer reframe (colorless parallelism: fewer lines, no `Send`/`Sync`/data-race reasoning, near-floor throughput). #722 and #394 are the worked examples, and they show the floor cuts both ways: on #722's **chunky** tasks the C floor + rayon (≈16.6 ms) are genuinely fastest and Kāra (18.3 ms) has ~10% headroom; on #394's **fine-grained** tasks the per-process pthread spawn + bandwidth contention make pooled schedulers win, so Kāra's auto-par (72 ms) **beats** the C floor (83 ms) and rayon (85 ms). Report whichever it is honestly — the C floor is what makes "how much headroom is left" legible. A Kāra-only "auto-par regime" row with no comparators is an incomplete kata.

**Dual-binary bench.sh pattern (legitimate-win case).** When auto-par delivers a real speedup, the kata's `bench/bench.sh` builds two kara binaries so the seq-lane comparison stays apples-to-apples:

```bash
build_kara() {
    # default — picks up implicit auto-par via reduction-recognition path
    karac build "$src" >/dev/null
    mv "$stem" "target/${stem}_kara"
}

build_kara_seq() {
    # KARAC_AUTO_PAR=0 — codegen.rs Slice 6 gate that short-circuits all
    # auto-par dispatch back to plain sequential compile_block. The documented
    # mechanism for side-by-side seq-vs-par benchmarking of the same workload.
    KARAC_AUTO_PAR=0 karac build "$src" >/dev/null
    mv "$stem" "target/${stem}_kara_seq"
}

build_kara     <approach>.kara
build_kara_seq <approach>.kara
```

Both binaries participate in sink agreement. Two separate hyperfine runs:

- `=== runtime — seq lane (apples-to-apples, single-threaded) ===` — the four single-thread comparators (kara_seq + rust + c + go).
- `=== runtime — auto-par regime (kara default, multi-core) ===` — the default-build kara alone, with the explicit "not headlined against the C/Rust/Go rows above" framing in the README.

Binary-size and runtime-memory tables also grow a `kāra (seq)` row alongside `kāra (auto-par)` so the par-machinery ballast (~+263 KiB binary, ~+0.4 MiB peak RSS on M5 Pro) is visible.

**README dual-table pattern.** Lead with the seq-lane table so the within-lane headline (e.g. "Kāra matches rustc-O within σ") is the first thing a reader sees. Auto-par regime gets a separate sub-section directly below, with the explicit cross-lane caveat. Both tables show CPU% so the regime distinction is unambiguous (seq lane rows all ~95–100% CPU; auto-par row substantially higher).

**One-binary fallback (wasteful-activation case).** If the karac fix has shipped and auto-par no longer fires on the workload, the kata reverts to a single `binary_search_partition_kara` build with no `_seq` variant. Kata 91 lives here today; its bench.sh has one kara binary, and the seq lane table is the only runtime table.

## Template `bench.sh` structure

Each kata's `bench/bench.sh` follows this skeleton. The seq-only and seq+par variants share most of the structure; par-lane additions are flagged inline.

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

# Tool checks
require hyperfine "brew install hyperfine"
require rustc     "rustup (https://rustup.rs)"
require clang     "xcode-select --install / your distro's clang"
require go        "brew install go / your distro's golang"
require karac     "cargo install --path . --features llvm  (from karac-rust)"
# Par-lane only:
require cargo     "rustup (https://rustup.rs) — needed for the rayon variant"

# Build (cached). The `build_kara` helper's freshness check is
# `if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]`
# — the third clause rebuilds when the installed `karac` binary itself
# is newer than the cached artifact, so a karac upgrade that changes
# binary content (e.g. the 2026-05-25 `__TEXT,__jittmpl` segment
# re-scope in `karac-rust e76f42b` that reclaimed 16 KiB per
# Mach-O binary) invalidates stale cached binaries automatically. Without
# this check, kata sources whose mtime hasn't changed since the previous
# bench keep the pre-fix binary on disk, and the bench reports stale
# numbers despite running against a newer compiler. Other compilers
# (rustc, clang, go) don't get this treatment because they're stable
# baselines, not the moving target.
build_rust <each>.rs
build_c    <each>.c
build_kara <each>.kara
build_go   go-seq   # builds bench/go-seq/main.go via its own go.mod
# Par-lane only:
build_kara <each>.kara   # the #[par_order_free] one
( cd rayon && cargo build --release --quiet )
cp -f rayon/target/release/<bin> target/<bin>
build_go   go-par

# Sink agreement — every mirror's stdout must be byte-identical before timing.
# Loop pattern handles N mirrors cleanly; see kata #204's bench.sh for the canonical shape.
for pair in "rust:$rust_sink" "c:$c_sink" "go_seq:$go_seq_sink" ...; do
    ...
done

# === runtime ===
# Short workloads (<50ms): --warmup 5 --runs 30 (startup jitter swamps the signal at 10 runs)
# Long workloads (>1s):   --warmup 2 --runs 10 (already <2% RSD at 10 runs; more is wasted wall)
# Mixed seq+par: one hyperfine call, all lanes interleaved (table presentation groups by lane).
hyperfine --warmup 3 --runs 10 --shell=none \
    --command-name 'kara count'                    './target/count_kara' \
    --command-name 'rust count (single-threaded)'  './target/count_rust' \
    --command-name 'c    count'                    './target/count_c' \
    --command-name 'go   count (single-threaded)'  './target/count_go_seq' \
    # Par lane (only when the workload has one):
    --command-name 'kara count (#[par_order_free])' './target/count_par_kara' \
    --command-name 'rust count (rayon par_iter)'   './target/count_rayon' \
    --command-name 'go   count (goroutines)'       './target/count_go_par'

# === runtime memory (peak) ===
print_mem '...' "$(mem_peak <command>)"
...

# === compile memory (cold) ===
# Per-language compile-memory rows. Rayon and Go are typically omitted —
# rayon is a multi-file Cargo project (incremental dep compile dominates),
# Go's `go build` mixes module resolution + std-lib link on first run.
# Both are different measurements from a single-file rustc/clang/karac invocation.
for src in <files>; do
    rm -f <artifact>
    print_mem "karac build $src" "$(mem_peak karac build "$src")"
    ...
done

# === compile elapsed (cold) ===
hyperfine --warmup 1 --runs 10 --shell=none \
    --prepare 'rm -f <artifacts>' \
    --command-name 'karac build <file>' 'karac build <file>' \
    --command-name 'rustc -O <file>' 'rustc -O <file> -o <out>' \
    --command-name 'clang -O3 <file>' 'clang -O3 <file> -o <out>'
```

The compile-elapsed block was added 2026-05-20 per [`karac-rust/brainstorming/archive/v69_go_parity_gaps.md § Gap 1`](../karac-rust/brainstorming/archive/v69_go_parity_gaps.md). The Go and rayon par-lane additions were locked 2026-05-21 from kata #204 — see that kata's `bench/bench.sh` for the canonical multi-language, multi-lane shape.

### Multi-language project structure under `bench/`

```text
bench/
├── bench.sh                # the driver
├── <approach>.kara         # single-file Kara mirror (seq, or seq+par if .kara
│                           #   carries #[par_order_free])
├── <approach>.rs           # single-file rustc -O mirror (seq)
├── <approach>.c            # single-file clang -O3 mirror (seq)
├── <approach>.py           # optional Python mirror (often sink-only)
├── go-seq/                 # Go seq variant — its own module
│   ├── go.mod
│   └── main.go
├── go-par/                 # Go par variant — its own module (par-lane only)
│   ├── go.mod
│   └── main.go
├── rayon/                  # Rust+rayon par variant — its own Cargo project (par-lane only)
│   ├── .gitignore          #   target/
│   ├── Cargo.toml          #   pins rayon version
│   ├── Cargo.lock          #   committed for reproducibility
│   └── src/main.rs
└── target/                 # bench-shared build output (gitignored)
    ├── <approach>_kara
    ├── <approach>          # rust
    ├── <approach>_c
    └── go_seq, go_par, <rayon>
```

Each compiled language that needs a project root (Go, Rust+rayon) gets its own subdir with a tiny manifest. Single-file mirrors (Kara, vanilla Rust, C, Python) sit flat in `bench/`. The shared `target/` collects all binaries so hyperfine can reference them uniformly.

## Output format

Per-kata `README.md` gains a **"Benchmarks"** section with sub-tables for runtime (split by lane), compile elapsed, binary size, and runtime/compile memory. Format mirrors the protocol below.

### Runtime — lane-aware table

When the kata has both seq and par lanes, interleave them with a `Lane` column so readers can do within-lane comparisons without doing arithmetic across rows:

```markdown
| Lane | Implementation | Wall time | User-CPU | CPU% |
|---|---|---|---|---|
| par | rust count (rayon par_iter)               | **36.7 ms ± 1.1 ms** | 561.4 ms | ~1530% (~15 cores) |
| par | **kāra count (codegen, #[par_order_free])** | **48.2 ms ± 3.3 ms** | 551.6 ms | ~1150% (~11 cores) |
| par | go   count (goroutines)                   | **50.4 ms ± 1.2 ms** | 523.8 ms | ~1040% (~10 cores) |
| seq | go   count                                | **456.0 ms ± 2.5 ms** | 489.8 ms | 107% |
| seq | **kāra count**                            | **509.8 ms ± 4.4 ms** | 505.0 ms | 99% |
| seq | c    count (clang -O3)                    | **511.3 ms ± 4.6 ms** | 506.9 ms | 99% |
| seq | rust count (rustc -O)                     | **512.5 ms ± 8.3 ms** | 507.1 ms | 99% |
```

Notes that should always accompany the table:

- The two-lane framing intro: "Both comparisons stay within their lane; cross-lane wall-time ratios are not meaningful."
- One paragraph per lane with the lane's headline finding, written as a within-lane ratio ("Kāra/C/Rust are within 0.5% of each other"; "Kāra `#[par_order_free]` is 1.31× slower than `rayon`").
- For seq-only katas, drop the `Lane` column and present a flat 4-row table (Kāra, Rust, C, Go).

### Compile elapsed (cold)

```markdown
### Compile elapsed (cold)

Snapshot — M5 Pro, 2026-XX-YY, hyperfine `--warmup 1 --runs 10 --shell=none`:

| Workload | Kāra (`karac build`) | Rust (`rustc -O`) | C (`clang -O3`) |
|---|---|---|---|
| `<approach>` | XX.X ± Y.Y ms | ZZ.Z ± W.W ms | UU.U ± V.V ms |
```

Multi-file projects (rayon Cargo project, Go modules) are deliberately excluded from the compile-elapsed table — `cargo build`'s first run includes dep resolution + link, and `go build`'s first run includes module resolution + std-lib link; neither is comparable to a single-file `rustc`/`clang`/`karac` invocation.

### Binary size, runtime memory, compile memory

Standard one-row-per-comparator tables. Include all lanes; binary size for Go is expected to be ~10× the others (Go statically links its runtime + GC + reflection — a deliberate Go design choice, called out in the per-table commentary).

### Numbers published here are reference data

The CI gate's source-of-truth aggregate lives in [`karac-rust/bench/compile_speed/`](../karac-rust/bench/compile_speed/README.md) (different corpus: curated subset + synthetic 10K-LOC stress program).

## Relationship to `karac-rust`

`kara-katas` is the runtime-perf benchmarking surface; it lives independently of the compiler repo. The `karac-rust/bench/compile_speed/` CI gate copies *selected* katas as plain files (no sync infrastructure) — selection evolves over time. Kāra-katas keeps the full kata corpus for runtime-perf signal; both publish compile-elapsed numbers per the protocol above.

## Coverage roadmap

The current kata corpus is algorithmic-shape (~100 LOC each, optimizer-heavy). The multi-quarter work to close sample-skew coverage gaps (backend-shape, generics-heavy, effect-heavy, concurrent katas) is tracked in [`PLAN.md`](PLAN.md).

## See also

- [`PLAN.md`](PLAN.md) — corpus coverage roadmap; five axes, priority ordering, "done when" criterion.
- [`leetcode/0201-0300/204-count-primes/`](leetcode/0201-0300/204-count-primes/) — worked example of the seq + par mixed-lane protocol locked 2026-05-21. Bench script, multi-language project layout (rayon + Go modules), README's lane-aware table presentation.
- [`karac-rust/bench/README.md`](../karac-rust/bench/README.md) — the karac-rust bench tracks (compile_speed CI gate + hash_quality / hot_swap_cost / indirection_cost microbenches).
- [`karac-rust/brainstorming/archive/v69_go_parity_gaps.md § Gap 1`](../karac-rust/brainstorming/archive/v69_go_parity_gaps.md) — resolution provenance for the compile-elapsed measurement protocol.
