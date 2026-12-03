// LeetCode #3250 -- dp[j] counts the ways to fill the pair up to i with
// arr1[i] = j. arr1 never falls, so arr1[i - 1] <= j; arr2 never
// rises, so nums[i - 1] - arr1[i - 1] >= nums[i] - j, that is arr1[i -
// 1] <= j - nums[i] + nums[i - 1]. Both bounds make each new dp[j] a
// prefix sum of the last row, taken from a running total. O(n m) for m
// the largest value

const MOD: i64 = 1000000007;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn count_of_pairs(nums: &[i64]) -> i64 {
    let m = *nums.iter().max().unwrap() as usize;
    // the first value: arr1[0] anything from 0 to nums[0]
    let mut dp: Vec<i64> = (0..=m).map(|j| if j as i64 <= nums[0] { 1 } else { 0 }).collect();
    for i in 1..nums.len() {
        let mut prefix: Vec<i64> = vec![0; m + 2];
        for j in 0..=m {
            prefix[j + 1] = (prefix[j] + dp[j]) % MOD;
        }
        let rise = (nums[i] - nums[i - 1]).max(0);
        for j in 0..=m {
            let jj = j as i64;
            // arr1[i - 1] runs from 0 to j - rise, and j may not pass nums[i]
            dp[j] = if jj > nums[i] || jj < rise { 0 } else { prefix[(jj - rise + 1) as usize] };
        }
    }
    dp.iter().fold(0, |total, ways| (total + ways) % MOD)
}

fn main() {
    // 300 arrays of 2000 values from 1 to 50, the constraints' most, each
    // starting at 50 and falling by one at random about every 50 steps,
    // never below 1, so that no array is without pairs; all drawn before
    // any is counted
    let mut seed = 3250;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..300 {
        let mut nums: Vec<i64> = vec![50];
        while nums.len() < 2000 {
            let last = nums[nums.len() - 1];
            nums.push((last - if next_random(&mut seed) % 50 == 0 { 1 } else { 0 }).max(1));
        }
        arrays.push(nums);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for nums in &arrays {
        let ways = count_of_pairs(nums);
        total = (total + ways) % 1000000007;
        check = (check * 31 + ways) % 1000000007;
    }
    println!("300 arrays of 2000 values: ways sum {}, checksum {}", total, check);
}
