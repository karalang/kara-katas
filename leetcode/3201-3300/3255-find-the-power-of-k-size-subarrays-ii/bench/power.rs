// LeetCode #3255 -- a sliding count of the neighbour pairs inside the
// window that step up by exactly one; the window has a power, its last
// value, when all k - 1 of its pairs do. Each step of the window adds
// the pair at its right end and drops the pair at its left. O(n)

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn results_array(nums: &[i64], k: i64) -> Vec<i64> {
    let n = nums.len();
    let k = k as usize;
    let step = |j: usize| -> i64 { if nums[j] == nums[j - 1] + 1 { 1 } else { 0 } };
    // the pairs (j - 1, j) for j in 1 .. k, the first window's
    let mut good: i64 = (1..k).map(step).sum();
    let mut results: Vec<i64> = vec![if good == k as i64 - 1 { nums[k - 1] } else { -1 }];
    for end in k..n {
        good += step(end);
        good -= step(end - k + 1);
        results.push(if good == k as i64 - 1 { nums[end] } else { -1 });
    }
    results
}

fn random_runs(n: usize, seed: &mut i64) -> Vec<i64> {
    // n values from 1 to 100000 in runs: each value one more than the
    // last three times in four, and otherwise drawn afresh
    let mut nums: Vec<i64> = vec![1 + next_random(seed) % 100000];
    while nums.len() < n {
        let last = nums[nums.len() - 1];
        if next_random(seed) % 4 != 0 && last < 100000 {
            nums.push(last + 1);
        } else {
            nums.push(1 + next_random(seed) % 100000);
        }
    }
    nums
}

fn main() {
    // 64 arrays of 100000 values in runs, the constraints' most, each with
    // k from 1 to 8, all drawn before any is answered
    let mut seed = 3255;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..64 {
        let nums = random_runs(100000, &mut seed);
        cases.push((nums, 1 + next_random(&mut seed) % 8));
    }
    let mut powered = 0i64;
    let mut check = 0i64;
    for (nums, k) in &cases {
        for r in results_array(nums, *k) {
            if r >= 0 {
                powered += 1;
            }
            check = (check * 31 + r + 2) % 1000000007;
        }
    }
    println!("64 arrays of 100000 values: {} windows with a power, checksum {}", powered, check);
}
