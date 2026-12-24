#!/usr/bin/env bash
# Wall-clock comparison across implementations of LeetCode #133.
# See ../README.md § Benchmarks for what these numbers mean.
#
# Seq lane: clone_bfs across kara/rust/c/go (N=2000 ring, K=500).
# Par lane: kara clone_bfs_par (hand-written `par {}` over a `frozen` graph)
# vs hand-tuned-parallel mirrors — rust rayon, pthreads-C, goroutine-Go.
# clone_graph is RC/alloc-heavy so it does NOT auto-par; the kara par lane is
# hand-written, not a seq twin. Restored 2026-08-07 (kara B-2026-08-01-33);
# see the BENCH_NOTE below and clone_bfs_par.kara's own header.
#
# Requires: hyperfine (`brew install hyperfine`), rustc (rustup), clang,
# go, karac.

set -euo pipefail
cd "$(dirname "$0")"

require() {
    if ! command -v "$1" >/dev/null 2>&1; then
        echo "$1 not found — install with: $2" >&2
        exit 1
    fi
}

require hyperfine "brew install hyperfine"
require rustc     "rustup (https://rustup.rs) or 'brew install rustup-init'"
require clang     "xcode-select --install (macOS) or your distro's clang package"
require go        "brew install go  or your distro's golang package"
require karac     "cargo install --path . --features llvm  (from karac-rust checkout)"

# Structured-JSON emission (writes bench/results.json). Set BENCH_JSON=0 to
# skip — the human-readable console output below is unaffected either way.
if [ "${BENCH_JSON:-1}" = "1" ]; then
    require jq      "brew install jq"
    require python3 "python3 ships with macOS; or 'brew install python'"
fi
ROOT="$(cd ../../../.. && pwd)"
. "$ROOT/scripts/bench-lib.sh"

print_mem() {
    local label="$1" bytes="$2"
    local mib
    mib=$(awk -v b="$bytes" 'BEGIN{printf "%.1f", b/1048576}')
    printf '  %-34s %12s bytes (%6s MiB)\n' "$label" "$bytes" "$mib"
}

mkdir -p target

build_rust() {
    local src="$1"
    local out="target/$(basename "$src" .rs)"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling $src ..." >&2
        rustc -O "$src" -o "$out"
    fi
}

build_c() {
    local src="$1"
    local out="target/$(basename "$src" .c)_c"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling $src ..." >&2
        clang -O3 "$src" -o "$out"
    fi
}

build_kara() {
    local src="$1"
    local stem="$(basename "$src" .kara)"
    local out="target/${stem}_kara"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ bench.sh -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling $src ..." >&2
        karac build --release "$src" >/dev/null
        mv "$stem" "$out"
    fi
}

build_go_seq() {
    local pkg="$1"
    local out="target/${pkg}_go_seq"
    local src="go-seq/${pkg}/main.go"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling go-seq/${pkg} ..." >&2
        ( cd go-seq && go build -o "../$out" "./${pkg}" )
    fi
}

# par-lane comparators (hand-tuned-parallel mirrors for kara's `par {}`).
# rayon rebuilds the graph per worker (Rc is not Send); the pthreads-C and
# goroutine-Go mirrors share the read-only ring and only the map is per-thread.
build_rust_rayon() {
    local bin="$1"
    echo "compiling rayon/$bin ..." >&2
    ( cd rayon && cargo build --release --quiet )
    cp "rayon/target/release/$bin" "target/$bin"
}
build_c_par() {
    local src="$1"
    local out="target/$(basename "$src" .c)_c"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling $src ..." >&2
        clang -O3 "$src" -o "$out" -lpthread
    fi
}
build_go_par() {
    local bin="$1"
    local out="target/$bin"
    local src="go-par/main.go"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling go-par/$bin ..." >&2
        ( cd go-par && go build -o "../$out" . )
    fi
}

build_rust clone_bfs.rs
isa_build_c    clone_bfs.c
isa_build_rust clone_bfs.rs
ovf_build_rust clone_bfs.rs
build_c    clone_bfs.c
# clone_bfs is the seq lane, but auto-par (on by default) would
# parallelize it: build it with auto-par off. clone_bfs_par writes its
# parallelism itself and keeps the default.
KARAC_AUTO_PAR=0 build_kara clone_bfs.kara
export BENCH_NOTE="kara par lane RESTORED 2026-08-07 (kara B-2026-08-01-33). It was withdrawn while clone_bfs_par.kara did not compile — a shared struct reachable from more than one par branch was a compile error, because even pure reads race on the non-atomic refcount. The mechanism that answers it is 'frozen': a non-counting handle to a deeply-immutable shared value, so there is no refcount traffic left to race. The gate itself is unchanged and still correct. The kara par row published before that (from a stale pre-gate binary that raced, ~0.8% SIGSEGV/SIGTRAP, kara B-2026-07-28-13) was never re-measured and is not what this row is. clone_bfs_par.kara differs from clone_bfs.kara in TWO ways, both stated in its header: an index-cursor Vec worklist instead of VecDeque+pop_front (which is what the C mirror does, and which measures within noise of the deque form on the sequential lane — 181.4 vs 183.8 ms), and graph construction moved into a helper so the freeze source is uniquely bound."

# --- kara par lane, restored 2026-08-07 (kara B-2026-08-01-33) -------------
# clone_bfs_par.kara compiles again. What changed is not the gate — a `shared
# struct` reachable from more than one `par {}` branch is still an error — but
# that `frozen` gives a branch a NON-COUNTING handle, so the refcount traffic
# the gate exists to protect is not emitted at all. See the file's own header.
build_kara clone_bfs_par.kara
build_go_seq clone_bfs
build_rust_rayon clone_rayon
build_c_par      clone_bfs_par.c
build_go_par     clone_bfs_go_par

expected="500"
mismatch=""
for pair in \
    'seq_kara:./target/clone_bfs_kara' \
    'seq_rust:./target/clone_bfs' \
    'seq_c:./target/clone_bfs_c' \
    'seq_go:./target/clone_bfs_go_seq' \
    'par_kara:./target/clone_bfs_par_kara' \
    'par_rayon:./target/clone_rayon' \
    'par_c:./target/clone_bfs_par_c' \
    'par_go:./target/clone_bfs_go_par'; do
    name="${pair%%:*}"
    cmd="${pair#*:}"
    out=$("$cmd")
    if [ "$out" != "$expected" ]; then
        mismatch="$mismatch ${name}=${out}"
    fi
done
if [ -n "$mismatch" ]; then
    echo "sink mismatch (expected=$expected):$mismatch" >&2
    exit 1
fi
echo "sink seq (kara/rust/c/go): $expected"
echo "sink par (kara par {} / rayon / pthreads-C / goroutine-Go): $expected"
if [ "${KARA_BENCH_INCLUDE_PY:-0}" = "1" ]; then
    py=$(python3 clone_bfs.py)
    if [ "$py" != "$expected" ]; then
        echo "python sink mismatch: py=$py" >&2
        exit 1
    fi
    echo "python: matches"
fi
echo

# Declare the kata for the JSON feed (no-op when BENCH_JSON=0).
bench_begin id=133 slug=clone-graph group=0101-0200 \
    title="Clone Graph" workload="N=2000 ring, K=500 clones (clone_bfs)" \
    sink="$expected"

echo "=== runtime — seq lane (clone_bfs, N=2000 ring, K=500) ==="
rt_begin --warmup 5 --runs 30
rt_cmd --lang kara --approach clone_bfs --lane seq --mode codegen \
    --name 'kara clone_bfs (codegen)' --cmd './target/clone_bfs_kara'
rt_cmd --lang rust --approach clone_bfs --lane seq --mode native \
    --name 'rust clone_bfs' --cmd './target/clone_bfs'
isa_rt_cmds "clone_bfs" seq
ovf_rt_cmds "clone_bfs" "clone_bfs" seq
rt_cmd --lang c --approach clone_bfs --lane seq --mode native \
    --name 'c    clone_bfs' --cmd './target/clone_bfs_c'
rt_cmd --lang go --approach clone_bfs --lane seq --mode native \
    --name 'go   clone_bfs' --cmd './target/clone_bfs_go_seq'
rt_end

echo
echo "=== runtime — par lane (clone_bfs, K=500: kara par {} vs hand-tuned) ==="
rt_begin --warmup 5 --runs 30
rt_cmd --lang kara --approach clone_bfs --lane par --mode codegen \
    --name 'kara clone_bfs (par {})' --cmd './target/clone_bfs_par_kara'
rt_cmd --lang rust --approach clone_bfs --lane par --mode native \
    --name 'rust clone_bfs (rayon)' --cmd './target/clone_rayon'
rt_cmd --lang c --approach clone_bfs --lane par --mode native \
    --name 'c    clone_bfs (pthreads)' --cmd './target/clone_bfs_par_c'
rt_cmd --lang go --approach clone_bfs --lane par --mode native \
    --name 'go   clone_bfs (goroutines)' --cmd './target/clone_bfs_go_par'
rt_end

if [ "${KARA_BENCH_INCLUDE_PY:-0}" = "1" ]; then
    echo
    echo "=== runtime — python ==="
    rt_begin --warmup 5 --runs 30
    rt_cmd --lang python --approach clone_bfs --lane seq --mode interp \
        --name 'py   clone_bfs' --cmd 'python3 clone_bfs.py'
    rt_end
fi

echo
echo "=== compile elapsed (cold) ==="
ce_begin --warmup 1 --runs 10
ce_cmd --lang kara --approach clone_bfs --mode codegen \
    --prepare 'rm -f target/clone_bfs_kara.ce clone_bfs' \
    --name 'karac build --release clone_bfs.kara' \
    --cmd 'sh -c "karac build --release clone_bfs.kara >/dev/null && mv clone_bfs target/clone_bfs_kara.ce"'
ce_cmd --lang rust --approach clone_bfs --mode native \
    --prepare 'rm -f target/clone_bfs' \
    --name 'rustc -O clone_bfs.rs' --cmd 'rustc -O clone_bfs.rs -o target/clone_bfs'
ce_cmd --lang c --approach clone_bfs --mode native \
    --prepare 'rm -f target/clone_bfs_c' \
    --name 'clang -O3 clone_bfs.c' --cmd 'clang -O3 clone_bfs.c -o target/clone_bfs_c'
ce_end

echo
echo "=== binary size ==="
size_put --lang kara --approach clone_bfs     --lane seq --mode codegen --path target/clone_bfs_kara
size_put --lang kara --approach clone_bfs     --lane par --mode codegen --path target/clone_bfs_par_kara
size_put --lang rust --approach clone_bfs     --lane seq --mode native  --path target/clone_bfs
size_put --lang rust --approach clone_bfs     --lane par --mode native  --path target/clone_rayon
size_put --lang c    --approach clone_bfs     --lane seq --mode native  --path target/clone_bfs_c
size_put --lang c    --approach clone_bfs     --lane par --mode native  --path target/clone_bfs_par_c
size_put --lang go   --approach clone_bfs     --lane seq --mode native  --path target/clone_bfs_go_seq
size_put --lang go   --approach clone_bfs     --lane par --mode native  --path target/clone_bfs_go_par

echo
echo "=== runtime memory (peak) ==="
mem_put --lang kara --approach clone_bfs --lane seq --mode codegen --bytes "$(mem_peak ./target/clone_bfs_kara)"
mem_put --lang kara --approach clone_bfs --lane par --mode codegen --bytes "$(mem_peak ./target/clone_bfs_par_kara)"
mem_put --lang rust --approach clone_bfs --lane seq --mode native  --bytes "$(mem_peak ./target/clone_bfs)"
mem_put --lang rust --approach clone_bfs --lane par --mode native  --bytes "$(mem_peak ./target/clone_rayon)"
mem_put --lang c    --approach clone_bfs --lane seq --mode native  --bytes "$(mem_peak ./target/clone_bfs_c)"
mem_put --lang c    --approach clone_bfs --lane par --mode native  --bytes "$(mem_peak ./target/clone_bfs_par_c)"
mem_put --lang go   --approach clone_bfs --lane seq --mode native  --bytes "$(mem_peak ./target/clone_bfs_go_seq)"
mem_put --lang go   --approach clone_bfs --lane par --mode native  --bytes "$(mem_peak ./target/clone_bfs_go_par)"
if [ "${KARA_BENCH_INCLUDE_PY:-0}" = "1" ]; then
    mem_put --lang python --approach clone_bfs --lane seq --mode interp --bytes "$(mem_peak python3 clone_bfs.py)"
fi

echo
echo "=== compile memory (cold) ==="
for src in clone_bfs.kara clone_bfs_par.kara; do
    stem="$(basename "$src" .kara)"
    # NOTE: measure the cold compile WITHOUT touching the benchmarked binary.
    # That path holds the KARAC_AUTO_PAR=0 build the seq runtime lane measures;
    # a plain `karac build` here is an AUTO-PAR build, so moving it into place
    # left the next run's build_kara freshness check satisfied and the seq lane
    # silently measuring an auto-par binary.
    rm -f "$stem"
    bytes=$(mem_peak karac build --release "$src")
    rm -f "$stem"
    cmem_put --lang kara --approach "$stem" --mode codegen --bytes "$bytes"
done
rm -f target/clone_bfs
cmem_put --lang rust --approach clone_bfs --mode native --bytes "$(mem_peak rustc -O clone_bfs.rs -o target/clone_bfs)"
rm -f target/clone_bfs_c
cmem_put --lang c --approach clone_bfs --mode native --bytes "$(mem_peak clang -O3 clone_bfs.c -o target/clone_bfs_c)"

echo
bench_emit
