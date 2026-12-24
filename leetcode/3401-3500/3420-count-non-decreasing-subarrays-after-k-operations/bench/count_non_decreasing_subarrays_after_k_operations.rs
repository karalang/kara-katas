// LeetCode #3420 bench -- Rust: the star arm
// (right-to-left sliding window over monotonic
// blocks) on 20 arrays from the LCG, each 100000
// long (the constraint maximum) with values in
// 0..999 and k = 5000. The checksum folds in each
// answer. Generation is inside the timed region.
use std::collections::VecDeque;

fn count_non_decreasing_subarrays_after_k_operations(nums: &[i64], k: i64) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let n = nums.len();
    let mut blocks: VecDeque<(i64, i64)> = VecDeque::new();
    let mut cost: i64 = 0;
    let mut r = n as i64 - 1;
    let mut ans: i64 = 0;
    for l in (0..n).rev() {
        let x = nums[l];
        let mut merged: i64 = 1;
        while let Some(&(value, count)) = blocks.front() {
            if value > x {
                break;
            }
            cost += (x - value) * count;
            merged += count;
            blocks.pop_front();
        }
        blocks.push_front((x, merged));
        while cost > k && r >= l as i64 {
            let (value, count) = *blocks.back().unwrap();
            cost -= value - nums[r as usize];
            if count == 1 {
                blocks.pop_back();
            } else {
                *blocks.back_mut().unwrap() = (value, count - 1);
            }
            r -= 1;
        }
        if r >= l as i64 {
            ans += r - l as i64 + 1;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3420;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums.push(next_random(&mut seed) % 1000);
        }
        let got = count_non_decreasing_subarrays_after_k_operations(&nums, 5000);
        check = (check * 131 + got) % 1000000007;
    }
    println!("20 queries: checksum {}", check);
}
