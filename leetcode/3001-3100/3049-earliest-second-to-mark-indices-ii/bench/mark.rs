// LeetCode #3049 -- the bench twin of mark.kara in Rust.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn can_mark_by(nums: &[i64], change_indices: &[i64], first: &[i64], s: usize) -> bool {
    let mut zeroed: BinaryHeap<Reverse<i64>> = BinaryHeap::new();
    let mut free = 0;
    for t in (0..s).rev() {
        let i = (change_indices[t] - 1) as usize;
        if nums[i] > 1 && first[i] == t as i64 {
            zeroed.push(Reverse(nums[i]));
            if free > 0 {
                free -= 1;
            } else {
                zeroed.pop();
                free += 1;
            }
        } else {
            free += 1;
        }
    }
    let saved: i64 = zeroed.iter().map(|r| r.0).sum();
    let cost = nums.iter().sum::<i64>() + nums.len() as i64 - saved + zeroed.len() as i64;
    cost <= s as i64
}

fn earliest_second_to_mark_indices(nums: &[i64], change_indices: &[i64]) -> i64 {
    let mut first: Vec<i64> = vec![-1; nums.len()];
    for t in 0..change_indices.len() {
        let i = (change_indices[t] - 1) as usize;
        if first[i] < 0 {
            first[i] = t as i64;
        }
    }
    let mut lo = 1;
    let mut hi = change_indices.len() + 1;
    while lo < hi {
        let mid = (lo + hi) / 2;
        if can_mark_by(nums, change_indices, &first, mid) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    if lo > change_indices.len() { -1 } else { lo as i64 }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, m, rounds) = (200, 1000, 5000, 5);
    let mut seed = 3049;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) * 30000 + next_random(&mut seed)).collect();
        let change_indices: Vec<i64> = (0..m).map(|_| 1 + next_random(&mut seed) % n).collect();
        cases.push((nums, change_indices));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, change_indices) in cases.iter() {
            check = (check * 31 + earliest_second_to_mark_indices(nums, change_indices) + 1 + round) % 1000000007;
        }
    }
    println!("{} cases of {} indices and {} seconds, {} rounds: checksum {}", count, n, m, rounds, check);
}
