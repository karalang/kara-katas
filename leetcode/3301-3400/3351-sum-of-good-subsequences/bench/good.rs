// LeetCode #3351 -- the bench in Rust, the ★ arm: count and total of the
// good subsequences ending in each value, a value `v` at index `v + 1`;
// `x` adds `c = count[x - 1] + count[x + 1] + 1` of them, summing to
// `total[x - 1] + total[x + 1] + x * c`.

const MOD: i64 = 1000000007;

fn sum_of_good_subsequences(nums: &Vec<i64>) -> i64 {
    let top = *nums.iter().max().unwrap() as usize;
    let mut count = vec![0i64; top + 3];
    let mut total = vec![0i64; top + 3];
    for &x in nums {
        let at = x as usize + 1;
        let c = (count[at - 1] + count[at + 1] + 1) % MOD;
        let s = (total[at - 1] + total[at + 1] + x * c) % MOD;
        count[at] = (count[at] + c) % MOD;
        total[at] = (total[at] + s) % MOD;
    }
    total.iter().fold(0, |sum, t| (sum + t) % MOD)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 60 arrays of 100000 values, the constraints' most, all drawn before
    // any is answered: walks that step up or down by 1 and stay in 0 to
    // 10^5, from a start drawn up to 10^5
    let mut seed: i64 = 3351;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..60 {
        let mut nums: Vec<i64> = vec![next_random(&mut seed) * 3 % 100001];
        for i in 1..100000 {
            let step = if next_random(&mut seed) % 2 == 0 { 1 } else { -1 };
            nums.push(0.max(100000.min(nums[i - 1] + step)));
        }
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for nums in &arrays {
        let s = sum_of_good_subsequences(nums);
        total += s;
        check = (check * 31 + s) % 1000000007;
    }
    println!("{} arrays of 100000 values: sum {}, checksum {}", arrays.len(), total, check);
}
