// LeetCode #3556 bench -- Rust: the
// star arm (enumerate substrings by
// growing the value, odd trial
// division, HashSet of distinct
// primes, sum the three largest) on
// 10000 digit strings of length 10
// generated in the loop from the LCG
// (seed 3556), each digit uniform in
// 0..9. Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 + got
// % 1000000007 + 1) % 1000000007.

use std::collections::HashSet;

fn is_prime_trial(x: i64) -> bool {
    if x < 2 {
        return false;
    }
    if x % 2 == 0 {
        return x == 2;
    }
    let mut d: i64 = 3;
    while d * d <= x {
        if x % d == 0 {
            return false;
        }
        d += 2;
    }
    true
}

fn sum_of_largest_primes(s: &str) -> i64 {
    let digits: Vec<i64> = s
        .chars()
        .map(|ch| ch.to_digit(10).unwrap_or(0) as i64)
        .collect();
    let mut primes: HashSet<i64> = HashSet::new();
    for i in 0..digits.len() {
        let mut value: i64 = 0;
        for j in i..digits.len() {
            value = value * 10 + digits[j];
            if is_prime_trial(value) {
                primes.insert(value);
            }
        }
    }
    let mut sorted: Vec<i64> =
        primes.into_iter().collect();
    sorted.sort();
    sorted.iter().rev().take(3).sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3556;
    let mut check: i64 = 0;
    for _case in 0..10000 {
        let mut s = String::new();
        for _i in 0..10 {
            let d = next_random(&mut seed) % 10;
            s.push((b'0' + d as u8) as char);
        }
        let got = sum_of_largest_primes(&s);
        check = (check * 131
            + got % 1000000007 + 1)
            % 1000000007;
    }
    println!("10000 cases: checksum {}", check);
}
