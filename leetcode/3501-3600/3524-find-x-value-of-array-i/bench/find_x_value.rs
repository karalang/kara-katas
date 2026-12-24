// LeetCode #3524 bench -- Rust: the star
// arm (remainder DP over subarrays
// ending at the current position) on
// 100 arrays of length 100000 (the
// constraint maximum) with k = 5 and
// values in 1..=20 from the LCG (seed
// 3524). Generation is inside the timed
// region. The checksum folds in each
// array's answer entries, in remainder
// order.

fn find_x_value(nums: &[i64], k: i64) -> Vec<i64> {
    let ku = k as usize;
    let mut dp = vec![0i64; ku];
    let mut ndp = vec![0i64; ku];
    let mut result = vec![0i64; ku];
    for &x in nums {
        let v = x % k;
        for r in 0..ku {
            ndp[r] = 0;
        }
        ndp[v as usize] += 1;
        for r in 0..ku {
            ndp[((r as i64 * v) % k) as usize] += dp[r];
        }
        for r in 0..ku {
            result[r] += ndp[r];
        }
        std::mem::swap(&mut dp, &mut ndp);
    }
    result
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3524;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let nums: Vec<i64> = (0..100000)
            .map(|_| 1 + next_random(&mut seed) % 20)
            .collect();
        let ans = find_x_value(&nums, 5);
        for x in ans.iter() {
            check = (check * 131 + *x) % 1000000007;
        }
    }
    println!("100 arrays: checksum {}", check);
}
