// LeetCode #2958: Length of Longest Subarray With at Most K Frequency --
// Rust mirror of good.kara (★): a sliding window with a `HashMap` of
// counts, the left end moving in while the newest number is over k.
use std::collections::HashMap;

fn max_subarray_length(nums: &[i64], k: i64) -> i64 {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    let (mut left, mut best) = (0usize, 0i64);
    for right in 0..nums.len() {
        let x = nums[right];
        *counts.entry(x).or_insert(0) += 1;
        while counts[&x] > k {
            *counts.get_mut(&nums[left]).unwrap() -= 1;
            left += 1;
        }
        best = best.max((right - left + 1) as i64);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (60, 3i64);
    let mut seed = 2958i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 1000).collect();
        let k = 1 + next_random(&mut seed) % 5;
        cases.push((nums, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, k) in &cases {
            check = (check * 31 + max_subarray_length(nums, *k) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 100000 numbers, {rounds} rounds: checksum {check}");
}
