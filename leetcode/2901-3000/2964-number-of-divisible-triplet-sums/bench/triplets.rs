// LeetCode #2964: Number of Divisible Triplet Sums -- Rust mirror of
// triplets.kara (★): the middle index fixed in turn, the remainders
// before it counted in a `HashMap`, and each k after it looking up the
// remainder an i needs.
use std::collections::HashMap;

fn divisible_triplet_count(nums: &[i64], d: i64) -> i64 {
    let n = nums.len();
    let mut before: HashMap<i64, i64> = HashMap::new();
    let mut count = 0;
    for j in 0..n {
        for k in j + 1..n {
            let need = (d - (nums[j] + nums[k]) % d) % d;
            count += before.get(&need).copied().unwrap_or(0);
        }
        *before.entry(nums[j] % d).or_insert(0) += 1;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (20i64, 3i64);
    let mut seed = 2964i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..1000)
            .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000)
            .collect();
        let d = 1 + next_random(&mut seed) % 100;
        cases.push((nums, d));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, d) in cases.iter() {
            check = (check * 31 + divisible_triplet_count(nums, *d) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}");
}
