# Kāra Katas

Classic algorithm problems (LeetCode-style) implemented in **[Kāra](https://github.com/karalang/kara)** and mirrored, algorithm-for-algorithm, in **C, Rust, Go, and Python**. The corpus does double duty: it exercises the Kāra compiler against real code, and it benchmarks Kāra's compiled output against mainstream languages on identical workloads.

Kāra is a young systems language. The point of the charts below is narrow and honest: on most of these problems, Kāra's compiled output lands *in the pack* with C, Rust, and Go, and the charts show the programs where it doesn't.

## Runtime — sequential lane

Single-threaded, same algorithm in every language, native binaries (`karac build` / `rustc -O` / `clang -O3` / `go build`). Each dot is one benchmarked program; lower is faster; everything is relative to Rust = 1.0. The dots aren't connected by a line because left-to-right order is meaningless — read it as a distribution, not a trend.

![Runtime, sequential lane — relative to Rust](graphs/runtime-seq.png)


In the **November 9, 2026** consolidated M5 Pro feed, there are **744 paired sequential programs** across a feed of 739 katas (measured October 29–November 8, 2026, across 22 recorded compiler versions). Kāra's median was **1.03× default Rust**, **1.17× C** and **0.92× Go**; 345 of 744 programs land within 10% of default Rust. Kāra checks integer overflow by default and `rustc -O` wraps on overflow, so compare also with the safety-matched `rustc -O -C overflow-checks=on`: median **1.00×**, 448 of 744 within 10%. The spread matters: 40 programs took more than 2× default Rust's time (worst #676 magic dictionary, 19.6×), and 10 took more than 2× checked Rust's time (worst #756 pyramid transition, 2.85×). These are historical kernel measurements, not results for current main or the next release. See [BENCHMARKS.md](BENCHMARKS.md) for caveats.

## Binary size

![Binary size, sequential lane — relative to Rust, log scale](graphs/binary-seq.png)

In the same historical feed, Kāra's sequential binaries have a median of about 67 KiB (90th percentile 296 KiB); historical medians for C, Rust and Go are about 33 KiB, 456 KiB and 2.4 MiB. Kāra is smaller than Rust on all 743 programs with paired size measurements. These figures are platform- and build-dependent.

## Parallel lane — auto-par vs hand-tuned

This is the one thing Kāra does that the others don't hand you for free. The katas below have a data-parallel reduction over their workload; Kāra's compiler parallelizes it automatically from the **same single-threaded source**, while the Rust/Go/C mirrors had to be *rewritten* by hand — Rust pulls in the `rayon` crate and an `.into_par_iter()`, Go hand-rolls goroutine chunking + a `WaitGroup` + a merge, C raw `pthread_create`/`join`. Each dot is one program; lower is faster; relative to Rust = 1.0.

![Runtime, auto-parallel lane — relative to Rust](graphs/runtime-par.png)


In the November 9 feed, Kāra runs at a **median 1.09× of hand-tuned `rayon`** across 43 paired parallel programs, faster on 15. Across the available paired parallel measurements, it was faster than Go goroutines on 28 of 46 and raw-pthreads C on 15 of 45. Counts differ because not every program has every comparator. It is not uniformly fast: #171 takes 2.41× rayon's time and #71 simplify takes 18.47× C's. The chart shows these tails. The point is competitive throughput without hand-writing the parallel implementation on workloads that actually parallelize; the cost gate declines loops too small to pay off.

## The rest of the picture

Four more charts — compile time, compile memory, runtime memory, and Kāra's intra-language auto-par speedup (same source, parallel ÷ sequential) — plus the methodology live in **[BENCHMARKS.md](BENCHMARKS.md)**.

## What these numbers are — and aren't

- **Same algorithm, same workload** per program, across all languages. The comparison is of *compiled output and runtime quality*, not of who can write the cleverest solution.
- These are **single-file algorithm kernels**, not whole applications. They measure codegen and runtime behavior on tight loops; they do **not** claim to predict real-world application performance.
- **Wall-time numbers are noise-limited** (historical mixed-build M5 Pro measurements, October 29–November 8, 2026; some predate the LLVM 22 switch, and all predate the current LLVM 23 toolchain and December release-profile benchmark convention) — treat them as approximate and read the *shape*, not the third digit. The deterministic metrics (binary size, peak memory) are stable run-to-run.
- Raw data for every chart lives in **[`bench-results.json`](bench-results.json)**; the measurement protocol is **[BENCH.md](BENCH.md)**.

## Reproducing

Each kata ships a `bench/bench.sh` that builds every language's mirror, checks they all print the same result, then times and measures them:

```bash
brew install hyperfine          # also needs karac, rustc, clang, go
cd leetcode/0001-0100/1-two-sum/bench && ./bench.sh   # writes bench/results.json

./scripts/consolidate-bench.sh  # merge all per-kata results → bench-results.json
python3 scripts/bench-graph.py  # redraw graphs/*.svg from the consolidated feed
./scripts/render-png.sh         # graphs/*.svg → graphs/*.png (GitHub embeds these)
```
