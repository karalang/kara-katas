// Bench for LeetCode #3578: the star arm on
// 40 cases of n = 50000 with k = 50,
// generated in the loop from the LCG (seed
// 3578, continuing across cases): each
// value is 1 + draw % 100, so values lie in
// 1..100 and the sliding window stays wide
// against k = 50. Generation is inside the
// timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + got % 1000000007) %
// 1000000007 and prints "40 cases: checksum
// N".

use std::collections::VecDeque;

fn count_partitions(nums: &[i64], k: i64) -> i64 {
    let n = nums.len();
    let mut pref: Vec<i64> = vec![1];
    let mut minq: VecDeque<usize> = VecDeque::new();
    let mut maxq: VecDeque<usize> = VecDeque::new();
    let mut left: usize = 0;
    let mut dp: i64 = 0;
    for i in 0..n {
        while let Some(&b) = minq.back() {
            if nums[b] >= nums[i] {
                minq.pop_back();
            } else {
                break;
            }
        }
        minq.push_back(i);
        while let Some(&b) = maxq.back() {
            if nums[b] <= nums[i] {
                maxq.pop_back();
            } else {
                break;
            }
        }
        maxq.push_back(i);
        while nums[*maxq.front().unwrap()]
                - nums[*minq.front().unwrap()] > k {
            if *minq.front().unwrap() == left {
                minq.pop_front();
            }
            if *maxq.front().unwrap() == left {
                maxq.pop_front();
            }
            left += 1;
        }
        dp = pref[i];
        if left > 0 {
            dp -= pref[left - 1];
        }
        dp %= 1000000007;
        if dp < 0 {
            dp += 1000000007;
        }
        pref.push((pref[i] + dp) % 1000000007);
    }
    dp
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3578;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..50000 {
            nums.push(1 + next_random(&mut seed) % 100);
        }
        let got = count_partitions(&nums, 50);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("40 cases: checksum {}", check);
}
