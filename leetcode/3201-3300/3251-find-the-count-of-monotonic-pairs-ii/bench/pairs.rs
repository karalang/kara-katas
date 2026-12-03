// LeetCode #3251 -- one row of counts by the value of arr1[i], updated
// in place. arr1 may not fall and arr2 may not rise, which together say
// arr1[i - 1] <= arr1[i] - rise for rise the larger of nums[i] -
// nums[i - 1] and 0. The row is first turned into its running sums,
// then each entry takes the sum `rise` places back, walking down so
// that every sum read is still unwritten. O(n m) for m the largest
// value, and no second row

const MOD: i64 = 1000000007;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn count_of_pairs(nums: &[i64]) -> i64 {
    let m = *nums.iter().max().unwrap() as usize;
    let mut dp: Vec<i64> = (0..=m).map(|j| if j as i64 <= nums[0] { 1 } else { 0 }).collect();
    for i in 1..nums.len() {
        for j in 1..=m {
            dp[j] = (dp[j] + dp[j - 1]) % MOD;
        }
        let rise = (nums[i] - nums[i - 1]).max(0);
        for j in (0..=m).rev() {
            let jj = j as i64;
            dp[j] = if jj > nums[i] || jj < rise { 0 } else { dp[(jj - rise) as usize] };
        }
    }
    dp.iter().fold(0, |total, ways| (total + ways) % MOD)
}

fn main() {
    // 16 arrays of 2000 values from 1 to 1000, the constraints' most,
    // each starting at 1000 and falling by one at random about every 3
    // steps, never below 1, so that no count is 0; all drawn before any
    // is counted
    let mut seed = 3251;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..16 {
        let mut nums: Vec<i64> = vec![1000];
        while nums.len() < 2000 {
            let last = nums[nums.len() - 1];
            nums.push((last - if next_random(&mut seed) % 3 == 0 { 1 } else { 0 }).max(1));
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
    println!("16 arrays of 2000 values: ways sum {}, checksum {}", total, check);
}
