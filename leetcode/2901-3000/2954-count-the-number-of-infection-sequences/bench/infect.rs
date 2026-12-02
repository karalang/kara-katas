// LeetCode #2954: Count the Number of Infection Sequences -- Rust mirror
// of infect.kara (★): (healthy)! over each gap's size!, times
// 2^(size - 1) for each gap with sick on both sides, factorials tabled
// once.
const P: i64 = 1000000007;

fn power(base: i64, exp: i64) -> i64 {
    let (mut result, mut b, mut e) = (1i64, base % P, exp);
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % P;
        }
        b = b * b % P;
        e /= 2;
    }
    result
}

fn number_of_sequence(n: i64, sick: &[i64]) -> i64 {
    let nu = n as usize;
    let mut fact = vec![1i64; nu + 1];
    for i in 1..=nu {
        fact[i] = fact[i - 1] * i as i64 % P;
    }
    let mut inv_fact = vec![1i64; nu + 1];
    inv_fact[nu] = power(fact[nu], P - 2);
    for i in (1..=nu).rev() {
        inv_fact[i - 1] = inv_fact[i] * i as i64 % P;
    }
    let m = sick.len();
    let mut ways = fact[nu - m];
    ways = ways * inv_fact[sick[0] as usize] % P;
    ways = ways * inv_fact[(n - 1 - sick[m - 1]) as usize] % P;
    for t in 1..m {
        let gap = sick[t] - sick[t - 1] - 1;
        if gap > 0 {
            ways = ways * inv_fact[gap as usize] % P * power(2, gap - 1) % P;
        }
    }
    ways
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (50, 2i64, 100000i64);
    let mut seed = 2954i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let mut sick: Vec<i64> = (0..n).filter(|_| next_random(&mut seed) % 50 == 0).collect();
        if sick.is_empty() {
            sick.push(0);
        }
        cases.push(sick);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for sick in &cases {
            check = (check * 31 + number_of_sequence(n, sick) + round) % 1000000007;
        }
    }
    println!("{count} rows of {n} children, {rounds} rounds: checksum {check}");
}
