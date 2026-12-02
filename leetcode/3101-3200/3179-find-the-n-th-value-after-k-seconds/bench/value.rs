// Mirror of value.kara's bench (the ★ arm).

const MOD: i64 = 1000000007;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn value_after_k_seconds(n: usize, k: i64) -> i64 {
    let mut a: Vec<i64> = vec![1; n];
    for _ in 0..k {
        for i in 1..n {
            a[i] = (a[i] + a[i - 1]) % MOD;
        }
    }
    a[n - 1]
}

fn main() {
    let mut seed: i64 = 3179;
    let mut pairs: Vec<(i64, i64)> = Vec::new();
    for _ in 0..48 {
        let n = 900 + next_random(&mut seed) % 101;
        let k = 900 + next_random(&mut seed) % 101;
        pairs.push((n, k));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for &(n, k) in pairs.iter() {
        let value = value_after_k_seconds(n as usize, k);
        total = (total + value) % MOD;
        check = (check * 31 + value) % MOD;
    }
    println!("48 pairs of n and k from 900 to 1000: value sum {}, checksum {}", total, check);
}
