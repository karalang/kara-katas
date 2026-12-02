// LeetCode #3046 -- the bench twin of split.kara in Rust.
use std::collections::HashMap;

fn is_possible_to_split(nums: &[i64]) -> bool {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for &x in nums {
        *counts.entry(x).or_insert(0) += 1;
    }
    counts.values().all(|&c| c <= 2)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (20000, 100, 10);
    let mut seed = 3046;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size).map(|_| 1 + next_random(&mut seed) % 100).collect();
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            let split = if is_possible_to_split(nums) { 2 } else { 1 };
            check = (check * 31 + split + round) % 1000000007;
        }
    }
    println!("{} arrays of {} numbers, {} rounds: checksum {}", count, size, rounds, check);
}
