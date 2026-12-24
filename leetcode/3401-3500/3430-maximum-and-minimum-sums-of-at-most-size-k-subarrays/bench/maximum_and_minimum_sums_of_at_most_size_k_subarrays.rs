// LeetCode #3430 bench -- Rust: the star arm
// (monotonic-stack contribution counting with the
// length cap counted by inclusion-exclusion) on 12
// arrays from the LCG, each 50000 values in
// -1000..1000 with k = 1000. The checksum folds in
// each answer (Euclidean remainder, since answers
// can be negative). Generation is inside the timed
// region.

fn tri(t: i64) -> i64 {
    if t < 0 {
        0
    } else {
        (t + 1) * (t + 2) / 2
    }
}

fn count_pairs(left: i64, right: i64, k: i64) -> i64 {
    let cap = k - 1;
    tri(cap) - tri(cap - left) - tri(cap - right) + tri(cap - left - right)
}

fn contribution(nums: &[i64], k: i64, is_min: bool) -> i64 {
    let n = nums.len();
    let mut prev_bound: Vec<i64> = vec![-1; n];
    let mut next_bound: Vec<i64> = vec![n as i64; n];
    let mut stack: Vec<usize> = Vec::new();
    for i in 0..n {
        while let Some(&top) = stack.last() {
            let pop = if is_min {
                nums[top] >= nums[i]
            } else {
                nums[top] <= nums[i]
            };
            if !pop {
                break;
            }
            stack.pop();
        }
        if let Some(&top) = stack.last() {
            prev_bound[i] = top as i64;
        }
        stack.push(i);
    }
    stack.clear();
    for i in (0..n).rev() {
        while let Some(&top) = stack.last() {
            let pop = if is_min {
                nums[top] > nums[i]
            } else {
                nums[top] < nums[i]
            };
            if !pop {
                break;
            }
            stack.pop();
        }
        if let Some(&top) = stack.last() {
            next_bound[i] = top as i64;
        }
        stack.push(i);
    }
    let mut ans: i64 = 0;
    for i in 0..n {
        ans += nums[i] * count_pairs(i as i64 - prev_bound[i], next_bound[i] - i as i64, k);
    }
    ans
}

fn min_max_subarray_sum(nums: &[i64], k: i64) -> i64 {
    if k <= 0 || nums.is_empty() {
        return 0;
    }
    let kk = k.min(nums.len() as i64);
    contribution(nums, kk, true) + contribution(nums, kk, false)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3430;
    let mut check: i64 = 0;
    for _q in 0..12 {
        let mut nums: Vec<i64> = Vec::new();
        for _v in 0..50000 {
            nums.push(next_random(&mut seed) % 2001 - 1000);
        }
        let got = min_max_subarray_sum(&nums, 1000);
        check = (check * 131 + got).rem_euclid(1000000007);
    }
    println!("12 queries: checksum {}", check);
}
