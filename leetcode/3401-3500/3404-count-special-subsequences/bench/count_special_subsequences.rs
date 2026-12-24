// LeetCode #3404 bench -- Rust: the star arm (sweep r,
// HashMap from reduced ratio nums[p] / nums[q] to
// left-pair counts, probe with nums[s] / nums[r]) on 10
// random arrays from the LCG: length 1000, values in
// 1..10, so reduced ratios repeat constantly and most
// probes hit. The checksum folds in each answer.
// Generation is inside the timed region for every
// implementation.

use std::collections::HashMap;

fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 { a } else { gcd(b, a % b) }
}

fn reduced(a: i64, b: i64) -> (i64, i64) {
    let g = gcd(a, b);
    (a / g, b / g)
}

fn number_of_subsequences(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut ratios: HashMap<(i64, i64), i64> = HashMap::new();
    let mut ans: i64 = 0;
    for r in 0..n {
        if r >= 4 {
            let q = r - 2;
            for p in 0..q - 1 {
                *ratios.entry(reduced(nums[p], nums[q])).or_insert(0) += 1;
            }
        }
        for s in r + 2..n {
            ans += ratios.get(&reduced(nums[s], nums[r])).copied().unwrap_or(0);
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3404;
    let mut check: i64 = 0;
    for _ in 0..10 {
        let nums: Vec<i64> = (0..1000).map(|_| 1 + next_random(&mut seed) % 10).collect();
        check = (check * 131 + number_of_subsequences(&nums)) % 1000000007;
    }
    println!("10 random cases: checksum {}", check);
}
