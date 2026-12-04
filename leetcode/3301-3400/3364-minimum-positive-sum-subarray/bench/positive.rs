// LeetCode #3364 -- the bench in Rust, the ★ arm: prefix sums, so every
// subarray's sum is one difference; each start tried with each length
// from l to r that fits, and the least sum above 0 kept.

fn minimum_sum_subarray(nums: &Vec<i64>, l: usize, r: usize) -> i64 {
    let n = nums.len();
    let mut prefix: Vec<i64> = vec![0; n + 1];
    for i in 0..n {
        prefix[i + 1] = prefix[i] + nums[i];
    }
    let mut best: i64 = -1;
    for i in 0..n {
        for length in l..r + 1 {
            if i + length > n {
                break;
            }
            let sum = prefix[i + length] - prefix[i];
            if sum > 0 && (best == -1 || sum < best) {
                best = sum;
            }
        }
    }
    best
}

// ---- the bench ---------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100 values from -1000 to 1000, the constraints' most, drawn once;
    // then 10000 rounds, the k-th setting one value and answering with l =
    // 1 + k % 20 and r = 100 - k % 30
    let mut seed: i64 = 3364;
    let n: usize = 100;
    let mut nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 2001 - 1000).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for k in 0..10000usize {
        nums[k * 37 % n] = (k * 7919 % 2001) as i64 - 1000;
        let got = minimum_sum_subarray(&nums, 1 + k % 20, n - k % 30);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("10000 rounds over 100 values: sum {}, checksum {}", total, check);
}
