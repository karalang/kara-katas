// LeetCode #3410 bench -- Rust: the star arm (one
// prefix sweep with an adjusted minimum prefix,
// `modified_min` the minimum over seen negative values
// of count * x plus the smallest adjusted prefix) on
// 40 queries from the LCG, each of length 100000 (the
// constraint maximum) with values in -100..100, so about
// half the elements are negative candidates whose
// per-value state is updated. The checksum folds in
// each answer.

use std::collections::HashMap;

fn max_subarray_sum(nums: &[i64]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let mut ans = *nums.iter().max().unwrap();
    let mut prefix = 0i64;
    let mut min_prefix = 0i64;
    let mut modified_min = 0i64;
    let mut seen: HashMap<i64, (i64, i64)> = HashMap::new();
    for &num in nums {
        prefix += num;
        ans = ans.max(prefix - modified_min);
        if num < 0 {
            let (count, stored) = seen.get(&num).copied().unwrap_or((0, 0));
            let count = count + 1;
            let stored = stored.min(min_prefix) + num;
            modified_min = modified_min.min(count * num).min(stored);
            seen.insert(num, (count, stored));
        }
        min_prefix = min_prefix.min(prefix);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3410;
    let mut check: i64 = 0;
    for _ in 0..40 {
        let nums: Vec<i64> = (0..100000)
            .map(|_| -100 + next_random(&mut seed) % 201)
            .collect();
        check = (check * 131 + max_subarray_sum(&nums)).rem_euclid(1000000007);
    }
    println!("40 queries: checksum {}", check);
}
