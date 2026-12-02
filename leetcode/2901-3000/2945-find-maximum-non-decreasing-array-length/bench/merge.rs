// LeetCode #2945: Find Maximum Non-decreasing Array Length -- Rust mirror
// of merge.kara (★): prefix sums, the candidate piece ends kept in a
// `VecDeque` with rising reach, the front advanced while the next fits.
use std::collections::VecDeque;

fn find_maximum_length(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut pre = vec![0i64; n + 1];
    for i in 0..n {
        pre[i + 1] = pre[i] + nums[i];
    }
    let mut count = vec![0i64; n + 1];
    let mut reach = vec![0i64; n + 1];
    let mut candidates: VecDeque<usize> = VecDeque::new();
    candidates.push_back(0);
    for i in 1..n + 1 {
        while candidates.len() > 1 && reach[candidates[1]] <= pre[i] {
            candidates.pop_front();
        }
        let j = candidates[0];
        count[i] = count[j] + 1;
        reach[i] = 2 * pre[i] - pre[j];
        while candidates.back().is_some_and(|&b| reach[b] >= reach[i]) {
            candidates.pop_back();
        }
        candidates.push_back(i);
    }
    count[n]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 50;
    let rounds = 4;
    let mut seed = 2945;
    let cases: Vec<Vec<i64>> = (0..count).map(|_| (0..100000).map(|_| 1 + next_random(&mut seed) % 100000).collect()).collect();
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + find_maximum_length(nums) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 100000 numbers, {rounds} rounds: checksum {check}");
}
