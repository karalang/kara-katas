// LeetCode #2539 bench -- Rust: the star arm (count by
// letter frequency, factorials and inverse factorials) on
// 200 random cases from the LCG: 1..10000 letters each
// (the constraint maximum), drawn from the first 1..4
// letters so frequencies run into the thousands and the
// factorial tables and k sweep are exercised.

const MOD: i64 = 1000000007;

fn powmod(base: i64, exp: i64) -> i64 {
    let mut b = base % MOD;
    let mut e = exp;
    let mut result = 1;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    result
}

fn count_good_subsequences(s: &str) -> i64 {
    let mut counts = [0i64; 26];
    for b in s.bytes() {
        counts[(b - b'a') as usize] += 1;
    }
    let max_freq = *counts.iter().max().unwrap_or(&0);
    if max_freq == 0 {
        return 0;
    }
    let mut fact: Vec<i64> = vec![1];
    for i in 1..(max_freq + 1) {
        fact.push(fact[(i - 1) as usize] * i % MOD);
    }
    let mut inv_fact: Vec<i64> = vec![0; (max_freq + 1) as usize];
    inv_fact[max_freq as usize] = powmod(fact[max_freq as usize], MOD - 2);
    let mut i = max_freq;
    while i > 0 {
        inv_fact[(i - 1) as usize] = inv_fact[i as usize] * i % MOD;
        i -= 1;
    }
    let mut ans = 0;
    for k in 1..(max_freq + 1) {
        let mut prod = 1;
        for &cnt in counts.iter() {
            if cnt >= k {
                let comb = fact[cnt as usize] * inv_fact[k as usize] % MOD
                    * inv_fact[(cnt - k) as usize]
                    % MOD;
                prod = prod * (1 + comb) % MOD;
            }
        }
        ans = (ans + prod - 1 + MOD) % MOD;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2539;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let n = 1 + next_random(&mut seed) % 10000;
        let letters = 1 + next_random(&mut seed) % 4;
        let mut s = String::new();
        for _ in 0..n {
            s.push((b'a' + (next_random(&mut seed) % letters) as u8) as char);
        }
        let got = count_good_subsequences(&s);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
