// LeetCode #3107 bench -- the ★ arm's mirror: sorted, the median at n / 2
// rises to k with every value above it still below k, or falls to k
// with every value below it still above k.

fn min_operations_to_make_median_k(nums: &[i64], k: i64) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let middle = sorted.len() / 2;
    let mut ops = 0;
    if sorted[middle] < k {
        let mut i = middle;
        while i < sorted.len() && sorted[i] < k {
            ops += k - sorted[i];
            i += 1;
        }
    } else {
        let mut i = middle as i64;
        while i >= 0 && sorted[i as usize] > k {
            ops += sorted[i as usize] - k;
            i -= 1;
        }
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size) = (20, 200000);
    let mut seed = 3107;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size)
            .map(|_| {
                let high = next_random(&mut seed);
                let low = next_random(&mut seed);
                1 + (high * 32768 + low) % 1000000000
            })
            .collect();
        cases.push(nums);
    }
    let mut check = 0;
    for (r, nums) in cases.iter().enumerate() {
        // k a tenth of the way up, at the middle, and nine tenths up
        let r = r as i64;
        for k in [100000000 + r, 500000000 + r, 900000000 + r] {
            check = (check * 31 + min_operations_to_make_median_k(nums, k)) % 1000000007;
        }
    }
    println!("{} arrays of {} values, 3 targets each: checksum {}", count, size, check);
}
