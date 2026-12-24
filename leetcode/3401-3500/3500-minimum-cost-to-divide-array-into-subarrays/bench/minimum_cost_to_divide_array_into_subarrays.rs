// LeetCode #3500 bench -- Rust: the star arm
// (regrouped DP as a monotone convex hull trick,
// O(n) per case) on 2000 random cases of length
// 1000 (the constraint maximum) with k, nums and
// cost values in 1..=1000 from the LCG (seed
// 3500; k drawn first, then nums, then cost).
// Generation is inside the timed region. The
// checksum folds in each answer.

use std::collections::VecDeque;

fn eval_line(line: (i64, i64), x: i64) -> i64 {
    line.0 * x + line.1
}

fn redundant(l1: (i64, i64), l2: (i64, i64), l3: (i64, i64)) -> bool {
    (l2.1 - l1.1) as i128 * (l2.0 - l3.0) as i128
        >= (l3.1 - l2.1) as i128 * (l1.0 - l2.0) as i128
}

fn minimum_cost(nums: &[i64], cost: &[i64], k: i64) -> i64 {
    let n = nums.len();
    let mut pref = vec![0i64; n + 1];
    for i in 0..n {
        pref[i + 1] = pref[i] + nums[i];
    }
    let mut suffix = vec![0i64; n + 1];
    for i in (0..n).rev() {
        suffix[i] = suffix[i + 1] + cost[i];
    }
    let mut hull: VecDeque<(i64, i64)> = VecDeque::new();
    let mut dp = 0i64;
    for j in 1..=n {
        let i = j - 1;
        let line = (suffix[i], dp + (k - pref[i]) * suffix[i]);
        while hull.len() >= 2
            && redundant(hull[hull.len() - 2], hull[hull.len() - 1], line)
        {
            hull.pop_back();
        }
        hull.push_back(line);
        while hull.len() >= 2
            && eval_line(hull[0], pref[j]) >= eval_line(hull[1], pref[j])
        {
            hull.pop_front();
        }
        dp = eval_line(hull[0], pref[j]);
    }
    dp
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3500;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        let k = 1 + next_random(&mut seed) % 1000;
        let nums: Vec<i64> = (0..1000)
            .map(|_| 1 + next_random(&mut seed) % 1000)
            .collect();
        let cost: Vec<i64> = (0..1000)
            .map(|_| 1 + next_random(&mut seed) % 1000)
            .collect();
        check = (check * 131 + minimum_cost(&nums, &cost, k)) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
