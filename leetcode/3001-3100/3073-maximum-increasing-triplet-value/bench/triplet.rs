// LeetCode #3073 -- the bench twin of triplet.kara in Rust: a `BTreeSet`,
// the predecessor by `range(..v).next_back()`.
use std::collections::BTreeSet;

fn maximum_triplet_value(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut largest_after = vec![i64::MIN; n];
    for j in (0..n - 1).rev() {
        largest_after[j] = largest_after[j + 1].max(nums[j + 1]);
    }
    let mut seen: BTreeSet<i64> = BTreeSet::new();
    seen.insert(nums[0]);
    let mut best = i64::MIN;
    for j in 1..n - 1 {
        let v = nums[j];
        if largest_after[j] > v {
            if let Some(&first) = seen.range(..v).next_back() {
                best = best.max(first - v + largest_after[j]);
            }
        }
        seen.insert(v);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (100, 10000, 2i64);
    let mut seed = 3073;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push(
            (0..size)
                .map(|_| {
                    let hi = next_random(&mut seed);
                    1 + (hi * 32768 + next_random(&mut seed)) % 1000000000
                })
                .collect(),
        );
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + maximum_triplet_value(nums) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, size, rounds, check);
}
