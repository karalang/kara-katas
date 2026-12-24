#!/usr/bin/env bash
# Wall-clock comparison across implementations of LeetCode #44.
# See ../README.md § Benchmarks for what these numbers mean.
#
# The benched algorithm is the greedy two-pointer matcher (★): one cursor in each of s and p,
# with two scalars (the last `*` and the s-position it was aligned to) for O(1) backtracking.
# O(1) space; O(m+n) amortized, O(m·n) worst case.
# Workload: build s ("abc" repeated, length 240) and a multi-star pattern p ("*abc*…*abc*")
# ONCE, then TOTAL=300000 times punch a single s slot (s[k%n] = 'a' + k%4 — a 'd' breaks an
# "abc" group so the match result flips), run the greedy match, and fold the boolean (0/1)
# into a rolling checksum. The per-iteration cost is the greedy SCAN over s (locating each
# group after a `*`), not an O(n) refill; the hot loop allocates nothing, the answer varies
# with the loop index (no hoisting), and the checksum carries a loop-borne dependency, so this
# is a single-lane (seq) bench by construction.
#
# Requires: hyperfine (`brew install hyperfine`), rustc (rustup), clang, go,
# karac (with --features llvm for the codegen path).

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
require karac     "cargo install --path . --features llvm  (from karac checkout)"

if [ "${BENCH_JSON:-1}" = "1" ]; then
    require jq      "brew install jq"
    require python3 "python3 ships with macOS; or 'brew install python'"
fi
ROOT="$(cd ../../../.. && pwd)"
. "$ROOT/scripts/bench-lib.sh"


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

# Apples-to-apples safety comparator: Rust with overflow checks ON, matching
# Kāra's checked-by-default integer semantics (design.md § Arithmetic Overflow).
# `rustc -O` alone silently WRAPS; this `-C overflow-checks=on` variant traps
# like Kāra. The checksum modulus keeps every value well inside i64, so neither
# variant traps — the safety tax isolates codegen, not arithmetic.
build_rust_checked() {
    local src="$1"
    local out="target/$(basename "$src" .rs)_rschk"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling $src (overflow-checks=on) ..." >&2
        rustc -O -C overflow-checks=on "$src" -o "$out"
    fi
}

build_kara() {
    local src="$1"
    local stem="$(basename "$src" .kara)"
    local out="target/${stem}_kara"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling $src (auto-par default) ..." >&2
        karac build --release "$src" >/dev/null
        mv "$stem" "$out"
    fi
}

build_kara_seq() {
    local src="$1"
    local stem="$(basename "$src" .kara)"
    local out="target/${stem}_kara_seq"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling $src (KARAC_AUTO_PAR=0, seq lane) ..." >&2
        KARAC_AUTO_PAR=0 karac build --release "$src" >/dev/null
        mv "$stem" "$out"
    fi
}

build_go_seq() {
    local out="target/wildcard_matching_go_seq"
    local src="go-seq/main.go"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling go-seq ..." >&2
        ( cd go-seq && go build -o "../$out" . )
    fi
}

build_rust         wildcard_matching.rs
build_rust_checked wildcard_matching.rs
build_c            wildcard_matching.c
build_kara         wildcard_matching.kara
build_kara_seq     wildcard_matching.kara
build_go_seq
# Matched-ISA twins (equal safety + equal ISA). No-ops off x86-64.
isa_build_c    "wildcard_matching.c"
isa_build_rust "wildcard_matching.rs"

# Sink agreement — every mirror's stdout must be byte-identical before timing.
expected="494778662"
mismatch=""
for pair in \
    'kara:./target/wildcard_matching_kara' \
    'kara_seq:./target/wildcard_matching_kara_seq' \
    'rust:./target/wildcard_matching' \
    'rust_chk:./target/wildcard_matching_rschk' \
    'c:./target/wildcard_matching_c' \
    'go:./target/wildcard_matching_go_seq'; do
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
echo "sink (kara/kara_seq/rust/c/go): $expected"
if [ "${KARA_BENCH_INCLUDE_PY:-0}" = "1" ]; then
    py_out=$(python3 wildcard_matching.py)
    if [ "$py_out" != "$expected" ]; then
        echo "python sink mismatch: py=$py_out" >&2
        exit 1
    fi
    echo "python: matches"
fi
echo

bench_begin id=44 slug=wildcard-matching group=0001-0100 \
    title="Wildcard Matching" \
    workload="TOTAL=200000 wildcard-matching solves on a length-1000 terrain ((i*37)%100) built once, with one slot punched per iteration (height[k%n]=(k*19)%100) to shift the basins, converging two-pointer (advance the shorter outer wall, settle each column with its running max), each answer folded into a rolling checksum" \
    sink="$expected"

echo "=== runtime — seq lane (single-threaded converging two-pointer) ==="
rt_begin --warmup 5 --runs 30
rt_cmd --lang kara --approach wildcard_matching --lane seq --mode codegen \
    --name 'kara wildcard_matching (seq, KARAC_AUTO_PAR=0)' --cmd './target/wildcard_matching_kara_seq'
rt_cmd --lang rust --approach wildcard_matching --lane seq --mode native \
    --name 'rust wildcard_matching' --cmd './target/wildcard_matching'
rt_cmd --lang rust --approach wildcard_matching_rschk --lane seq --mode native \
    --name 'rust wildcard_matching (overflow-checks=on, =Kara safety)' --cmd './target/wildcard_matching_rschk'
rt_cmd --lang c --approach wildcard_matching --lane seq --mode native \
    --name 'c    wildcard_matching' --cmd './target/wildcard_matching_c'
rt_cmd --lang go --approach wildcard_matching --lane seq --mode native \
    --name 'go   wildcard_matching' --cmd './target/wildcard_matching_go_seq'
isa_rt_cmds "wildcard_matching" seq
rt_end

echo
echo "=== runtime — long workloads (py) ==="
rt_begin --warmup 1 --runs 3
rt_cmd --lang python --approach wildcard_matching --lane seq --mode interp \
    --name 'py   wildcard_matching' --cmd 'python3 wildcard_matching.py'
rt_end

echo
echo "=== compile elapsed (cold) ==="
ce_begin --warmup 1 --runs 10
ce_cmd --lang kara --approach wildcard_matching --mode codegen \
    --prepare 'rm -f target/wildcard_matching_kara wildcard_matching' \
    --name 'karac build --release wildcard_matching.kara' \
    --cmd 'sh -c "karac build --release wildcard_matching.kara >/dev/null && mv wildcard_matching target/wildcard_matching_kara"'
ce_cmd --lang rust --approach wildcard_matching --mode native \
    --prepare 'rm -f target/wildcard_matching' \
    --name 'rustc -O wildcard_matching.rs' --cmd 'rustc -O wildcard_matching.rs -o target/wildcard_matching'
ce_cmd --lang c --approach wildcard_matching --mode native \
    --prepare 'rm -f target/wildcard_matching_c' \
    --name 'clang -O3 wildcard_matching.c' --cmd 'clang -O3 wildcard_matching.c -o target/wildcard_matching_c'
ce_end

echo
echo "=== binary size ==="
size_put --lang kara --approach wildcard_matching --lane seq --mode codegen --path target/wildcard_matching_kara_seq
size_put --lang rust --approach wildcard_matching --lane seq --mode native  --path target/wildcard_matching
size_put --lang c    --approach wildcard_matching --lane seq --mode native  --path target/wildcard_matching_c
size_put --lang go   --approach wildcard_matching --lane seq --mode native  --path target/wildcard_matching_go_seq

echo
echo "=== runtime memory (peak) ==="
mem_put --lang kara --approach wildcard_matching --lane seq --mode codegen --bytes "$(mem_peak ./target/wildcard_matching_kara_seq)"
mem_put --lang rust --approach wildcard_matching --lane seq --mode native  --bytes "$(mem_peak ./target/wildcard_matching)"
mem_put --lang c    --approach wildcard_matching --lane seq --mode native  --bytes "$(mem_peak ./target/wildcard_matching_c)"
mem_put --lang go   --approach wildcard_matching --lane seq --mode native  --bytes "$(mem_peak ./target/wildcard_matching_go_seq)"
mem_put --lang python --approach wildcard_matching --lane seq --mode interp --bytes "$(mem_peak python3 wildcard_matching.py)"

echo
echo "=== compile memory (cold) ==="
for src in wildcard_matching.kara; do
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
for src in wildcard_matching.rs; do
    stem="$(basename "$src" .rs)"
    out="target/$stem"
    rm -f "$out"
    cmem_put --lang rust --approach "$stem" --mode native --bytes "$(mem_peak rustc -O "$src" -o "$out")"
done
for src in wildcard_matching.c; do
    stem="$(basename "$src" .c)"
    out="target/${stem}_c"
    rm -f "$out"
    cmem_put --lang c --approach "$stem" --mode native --bytes "$(mem_peak clang -O3 "$src" -o "$out")"
done

echo
bench_emit
