// LeetCode #3405 bench -- Rust: the star arm (factorial
// and inverse-factorial tables precomputed up to n on
// every call, then C(n - 1, k) * m * (m - 1) ^
// (n - k - 1) mod 1e9 + 7) on 200 queries from the LCG,
// each at n = 100000 with m in 1..100000 and k in
// 0..99999, so every call rebuilds both 100001-entry
// tables. The checksum folds in each answer.

const MOD: i64 = 1000000007;

fn pow_mod(base: i64, exp: i64) -> i64 {
    let mut result = 1;
    let mut b = base % MOD;
    let mut e = exp;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    result
}

fn count_good_arrays(n: i64, m: i64, k: i64) -> i64 {
    let size = (n + 1) as usize;
    let mut fact = vec![1i64; size];
    for i in 1..size {
        fact[i] = fact[i - 1] * i as i64 % MOD;
    }
    let mut inv_fact = vec![1i64; size];
    inv_fact[n as usize] = pow_mod(fact[n as usize], MOD - 2);
    for i in (1..size).rev() {
        inv_fact[i - 1] = inv_fact[i] * i as i64 % MOD;
    }
    let comb = fact[(n - 1) as usize] * inv_fact[k as usize] % MOD
        * inv_fact[(n - 1 - k) as usize]
        % MOD;
    comb * (m % MOD) % MOD * pow_mod(m - 1, n - k - 1) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3405;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let m = 1 + next_random(&mut seed) % 100000;
        let k = next_random(&mut seed) % 100000;
        check = (check * 131 + count_good_arrays(100000, m, k)) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
