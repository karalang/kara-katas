// LeetCode #2962: Count Subarrays Where Max Element Appears at Least K
// Times -- Rust mirror of maxk.kara (★): a sliding window over the
// whole array's maximum.

fn count_subarrays(nums: &[i64], k: i64) -> i64 {
    let top = nums.iter().copied().max().unwrap_or(0);
    let (mut seen, mut left, mut count) = (0i64, 0usize, 0i64);
    for right in 0..nums.len() {
        if nums[right] == top {
            seen += 1;
        }
        while seen >= k {
            if nums[left] == top {
                seen -= 1;
            }
            left += 1;
        }
        count += left as i64;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (2000i64, 5i64);
    let mut seed = 2962i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..1000).map(|_| 1 + next_random(&mut seed) % 50).collect();
        let k = 1 + next_random(&mut seed) % 20;
        cases.push((nums, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, k) in cases.iter() {
            check = (check * 31 + count_subarrays(nums, *k) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}");
}
