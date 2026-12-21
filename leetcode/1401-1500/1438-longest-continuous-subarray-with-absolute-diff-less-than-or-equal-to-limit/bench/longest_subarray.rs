// LeetCode #1438 bench -- Rust: the ★ arm (two monotonic deques of
// indices) on 200 windows of 100000 numbers at limit 500, each window's
// place in a pool of 200000 drawn numbers from 1 to 1000 taken from the
// checksum so far.

use std::collections::VecDeque;

fn longest_subarray(nums: &[i32], limit: i32) -> i64 {
    let mut inc: VecDeque<usize> = VecDeque::new();
    let mut dec: VecDeque<usize> = VecDeque::new();
    let mut left = 0usize;
    let mut best = 0i64;
    for right in 0..nums.len() {
        while inc.back().map_or(false, |&j| nums[j] >= nums[right]) {
            inc.pop_back();
        }
        inc.push_back(right);
        while dec.back().map_or(false, |&j| nums[j] <= nums[right]) {
            dec.pop_back();
        }
        dec.push_back(right);
        while nums[dec[0]] - nums[inc[0]] > limit {
            if dec[0] == left {
                dec.pop_front();
            }
            if inc[0] == left {
                inc.pop_front();
            }
            left += 1;
        }
        best = best.max((right - left + 1) as i64);
    }
    best
}

fn main() {
    let mut seed: i64 = 1438;
    let pool: Vec<i32> = (0..200000)
        .map(|_| {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            (seed % 1000 + 1) as i32
        })
        .collect();
    let mut check: i64 = 0;
    for r in 0..200i64 {
        let at = ((check + r * 7919) % 100001) as usize;
        check = (check * 131 + longest_subarray(&pool[at..at + 100000], 500)) % 1000000007;
    }
    println!("200 windows of 100000 numbers: checksum {}", check);
}
