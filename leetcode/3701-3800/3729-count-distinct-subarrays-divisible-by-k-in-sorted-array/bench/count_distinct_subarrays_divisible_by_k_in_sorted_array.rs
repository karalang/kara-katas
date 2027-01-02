// Bench for LeetCode #3729: the star arm on
// 20000 cases generated in the loop, each a
// non-descending array of length 64 (first
// value 1..5, each later value up by 0..2,
// so equal-value runs are common) with k in
// 1..16 drawn after the array, from the LCG
// seeded 3729 (state = (state * 1103515245
// + 12345) % 2147483648, draw = state /
// 65536), continuing across cases. Each
// case runs prefix-remainder frequencies
// plus the run correction; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) = ((check *
// 131 + ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "20000 cases:
// checksum N".
//
use std::collections::HashMap;

fn num_good_subarrays(nums: &[i64], k: i64)
        -> i64 {
    let mut counts: HashMap<i64, i64> =
        HashMap::new();
    counts.insert(0, 1);
    let mut rem: i64 = 0;
    let mut ans: i64 = 0;
    for &x in nums {
        rem = (rem + x % k) % k;
        ans += counts.get(&rem).copied()
            .unwrap_or(0);
        *counts.entry(rem).or_insert(0) += 1;
    }
    let mut i: usize = 0;
    while i < nums.len() {
        let mut j = i + 1;
        while j < nums.len()
                && nums[j] == nums[i] {
            j += 1;
        }
        let m = (j - i) as i64;
        for h in 1..=m {
            if (h % k) * (nums[i] % k) % k == 0 {
                ans -= m - h;
            }
        }
        i = j;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn gen_nums(n: i64, seed: &mut i64)
        -> Vec<i64> {
    let mut nums: Vec<i64> = Vec::new();
    let mut v = 1 + next_random(seed) % 5;
    nums.push(v);
    for _t in 1..n {
        v += next_random(seed) % 3;
        nums.push(v);
    }
    nums
}

fn main() {
    let mut seed: i64 = 3729;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let nums = gen_nums(64, &mut seed);
        let k = 1 + next_random(&mut seed) % 16;
        check = ((check * 131
            + num_good_subarrays(&nums, k))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("20000 cases: checksum {}",
        check);
}
