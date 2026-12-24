// LeetCode #2524 bench -- Rust: the star arm (sliding window,
// frequency map, cached incremental powers) on 20 random
// cases from the LCG: 1..32768 elements each, k 1..1024
// (capped at n), values 1..64 so frequencies run high and
// the power cache is exercised.

use std::collections::HashMap;

const MOD: i64 = 1000000007;

fn pow_cached(cache: &mut HashMap<(i64, i64), i64>, x: i64, f: i64) -> i64 {
    if f == 0 {
        return 1;
    }
    if let Some(&v) = cache.get(&(x, f)) {
        return v;
    }
    let v = pow_cached(cache, x, f - 1) * (x % MOD) % MOD;
    cache.insert((x, f), v);
    v
}

fn contribution(cache: &mut HashMap<(i64, i64), i64>, x: i64, f: i64) -> i64 {
    if f == 0 {
        0
    } else {
        pow_cached(cache, x, f)
    }
}

fn bump(
    freq: &mut HashMap<i64, i64>,
    cache: &mut HashMap<(i64, i64), i64>,
    score: i64,
    x: i64,
    delta: i64,
) -> i64 {
    let old = *freq.get(&x).unwrap_or(&0);
    let new = old + delta;
    freq.insert(x, new);
    let before = contribution(cache, x, old);
    let after = contribution(cache, x, new);
    let mut s = score - before + after;
    if s < 0 {
        s += MOD;
    }
    if s >= MOD {
        s -= MOD;
    }
    s
}

fn max_frequency_score(nums: &[i64], k: i64) -> i64 {
    let n = nums.len() as i64;
    if k <= 0 || k > n {
        return 0;
    }
    let mut freq: HashMap<i64, i64> = HashMap::new();
    let mut cache: HashMap<(i64, i64), i64> = HashMap::new();
    let mut score = 0;
    for i in 0..k {
        score = bump(&mut freq, &mut cache, score, nums[i as usize], 1);
    }
    let mut ans = score;
    for i in k..n {
        let leaving = nums[(i - k) as usize];
        let entering = nums[i as usize];
        if leaving != entering {
            score = bump(&mut freq, &mut cache, score, leaving, -1);
            score = bump(&mut freq, &mut cache, score, entering, 1);
        }
        if score > ans {
            ans = score;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2524;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let n = 1 + next_random(&mut seed) % 32768;
        let mut k = 1 + next_random(&mut seed) % 1024;
        if k > n {
            k = n;
        }
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed) % 64);
        }
        let got = max_frequency_score(&nums, k);
        check = (check * 131 + got) % 1000000007;
    }
    println!("20 random cases: checksum {}", check);
}
