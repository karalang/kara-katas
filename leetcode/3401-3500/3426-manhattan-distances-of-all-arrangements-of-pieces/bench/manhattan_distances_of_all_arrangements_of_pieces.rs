// LeetCode #3426 bench -- Rust: the star arm (closed
// form with factorial and inverse-factorial tables
// rebuilt up to mn on every call) on 200 queries from
// the LCG, each with m in 100..1000, n = 100000 / m so
// mn is just under the 100000 constraint, and k in
// 2..mn. The checksum folds in each answer. Generation
// is inside the timed region.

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

fn distance_sum(m: i64, n: i64, k: i64) -> i64 {
    if k < 2 || k > m * n {
        return 0;
    }
    let cells = m * n;
    let mut fact = vec![1i64; (cells + 1) as usize];
    for i in 1..cells + 1 {
        fact[i as usize] = fact[(i - 1) as usize] * i % MOD;
    }
    let mut inv_fact = vec![1i64; (cells + 1) as usize];
    inv_fact[cells as usize] = pow_mod(fact[cells as usize], MOD - 2);
    for i in (1..cells + 1).rev() {
        inv_fact[(i - 1) as usize] = inv_fact[i as usize] * i % MOD;
    }
    let comb = fact[(cells - 2) as usize] * inv_fact[(k - 2) as usize] % MOD
        * inv_fact[(cells - k) as usize]
        % MOD;
    let row_tri = (m + 1) * m * (m - 1) / 6;
    let col_tri = (n + 1) * n * (n - 1) / 6;
    let pair = (n % MOD) * (n % MOD) % MOD * (row_tri % MOD) % MOD
        + (m % MOD) * (m % MOD) % MOD * (col_tri % MOD) % MOD;
    comb * (pair % MOD) % MOD
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3426;
    let mut check: i64 = 0;
    for _q in 0..200 {
        let m = 100 + next_random(&mut seed) % 901;
        let n = 100000 / m;
        let k = 2 + next_random(&mut seed) % (m * n - 1);
        let got = distance_sum(m, n, k);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
