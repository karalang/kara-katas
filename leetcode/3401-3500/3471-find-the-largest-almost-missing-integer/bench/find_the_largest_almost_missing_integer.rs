// LeetCode #3471 bench -- Rust: the star arm (k = 1
// largest occurring once via a HashMap, k = n the
// maximum, otherwise the larger unique endpoint) on
// 100 random arrays of n = 100000 from the LCG, values
// in 0..50, scaled far beyond the n <= 50 constraint
// so the work is measurable. k cycles 1, n, n / 2 by
// case index so all three branches run; at this n and
// value range every value repeats, so the k = 1 and
// middle answers saturate at -1 and k = n at 50, but
// each branch still scans the whole array. The
// checksum folds in each answer + 1.

use std::collections::HashMap;

fn largest_integer(nums: &[i64], k: i64) -> i64 {
    let n = nums.len() as i64;
    if k == 1 {
        let mut counts: HashMap<i64, i64> = HashMap::new();
        for &x in nums {
            *counts.entry(x).or_insert(0) += 1;
        }
        let mut ans = -1;
        for (&x, &c) in &counts {
            if c == 1 {
                ans = ans.max(x);
            }
        }
        return ans;
    }
    if k == n {
        return nums.iter().max().copied().unwrap_or(-1);
    }
    let endpoint = |i: usize| {
        if nums.iter().filter(|&&x| x == nums[i]).count() == 1 {
            nums[i]
        } else {
            -1
        }
    };
    endpoint(0).max(endpoint(nums.len() - 1))
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3471;
    let mut check: i64 = 0;
    for c in 0..100 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums.push(next_random(&mut seed) % 51);
        }
        let k = if c % 3 == 0 {
            1
        } else if c % 3 == 1 {
            100000
        } else {
            50000
        };
        check = (check * 131 + largest_integer(&nums, k) + 1) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
