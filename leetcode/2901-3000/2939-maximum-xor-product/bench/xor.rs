// LeetCode #2939 bench -- mirror of xor.kara: shared low bits set in both
// factors, each differing bit, highest first, given to the factor
// smaller on the bits above.
const MOD: i64 = 1000000007;

fn maximum_xor_product(a: i64, b: i64, n: i64) -> i64 {
    let mut x = 0;
    for i in (0..n).rev() {
        let bit = 1i64 << i;
        let above_a = (a ^ x) >> (i + 1);
        let above_b = (b ^ x) >> (i + 1);
        if a & bit == b & bit {
            if a & bit == 0 {
                x |= bit;
            }
        } else if above_a <= above_b {
            if a & bit == 0 {
                x |= bit;
            }
        } else if b & bit == 0 {
            x |= bit;
        }
    }
    ((a ^ x) % MOD) * ((b ^ x) % MOD) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_below(seed: &mut i64, bits: i64) -> i64 {
    let mut x = 0;
    for _ in 0..4 {
        x = x * 32768 + next_random(seed);
    }
    x % (1i64 << bits)
}

fn main() {
    let count = 100000;
    let rounds = 5;
    let mut seed = 2939;
    let mut cases: Vec<(i64, i64, i64)> = Vec::new();
    for _ in 0..count {
        let a = random_below(&mut seed, 50);
        let b = random_below(&mut seed, 50);
        let n = 40 + next_random(&mut seed) % 11;
        cases.push((a, b, n));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for &(a, b, n) in cases.iter() {
            check = (check * 31 + maximum_xor_product(a, b, n) + round) % MOD;
        }
    }
    println!("{} triples, {} rounds: checksum {}", count, rounds, check);
}
