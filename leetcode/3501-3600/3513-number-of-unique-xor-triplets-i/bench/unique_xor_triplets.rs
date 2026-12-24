// LeetCode #3513 bench -- Rust: the star arm
// (the closed form in n alone: n for n <= 2,
// else 1 << (n.ilog2() + 1), the smallest
// power of two above n) on 200000 cases whose
// lengths n are drawn from 1..=100000 from the
// LCG (seed 3513; each length combining two
// LCG outputs, since one output spans only
// 0..32767). The permutation 1..=n is implied
// by n and no array is constructed, so the
// bench measures the closed form over n
// values plus generation and the checksum
// fold, which are comparable shares.
// Generation is inside the timed region. The
// checksum folds in each answer.

fn unique_xor_triplets(n: i64) -> i64 {
    if n <= 2 {
        return n;
    }
    1 << (n.ilog2() + 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn next_n(seed: &mut i64) -> i64 {
    1 + (next_random(seed) * 32768 + next_random(seed)) % 100000
}

fn main() {
    let mut seed: i64 = 3513;
    let mut check: i64 = 0;
    for _case in 0..200000 {
        let got = unique_xor_triplets(next_n(&mut seed));
        check = (check * 131 + got) % 1000000007;
    }
    println!("200000 random cases: checksum {}", check);
}
