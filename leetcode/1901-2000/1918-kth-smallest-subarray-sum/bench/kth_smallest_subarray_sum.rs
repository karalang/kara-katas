// LeetCode #1918 bench -- Rust: the star arm (binary search on the
// answer, sliding-window count) on 50 rounds of 20000 numbers of 1
// to 100 from the LCG, k = 200000.
fn count_leq(nums: &[i64], limit: i64) -> i64 {
    let mut left = 0usize;
    let mut sum: i64 = 0;
    let mut count: i64 = 0;
    for right in 0..nums.len() {
        sum += nums[right];
        while sum > limit {
            sum -= nums[left];
            left += 1;
        }
        count += (right - left + 1) as i64;
    }
    count
}

fn kth_smallest_subarray_sum(nums: &[i64], k: i64) -> i64 {
    let mut lo: i64 = 1;
    let mut hi: i64 = nums.iter().sum();
    while lo < hi {
        let mid = (lo + hi) / 2;
        if count_leq(nums, mid) >= k {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn main() {
    let mut seed: i64 = 1918;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let nums: Vec<i64> = (0..20000)
            .map(|_| {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                1 + (seed / 65536) % 100
            })
            .collect();
        let got = kth_smallest_subarray_sum(&nums, 200000);
        check = (check * 131 + got) % 1000000007;
    }
    println!("50 rounds of 20000 numbers, k=200000: checksum {}", check);
}
