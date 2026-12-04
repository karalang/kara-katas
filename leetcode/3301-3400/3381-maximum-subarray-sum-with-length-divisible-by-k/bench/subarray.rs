// LeetCode #3381 -- the bench in Rust, the ★ arm: a subarray is the
// difference of two prefix sums, and its length divides by k exactly when
// the two prefixes leave the same remainder by k; walking the prefix sums,
// each takes away the least prefix sum seen before at its remainder, kept
// one per remainder in a `Vec<Option<i64>>`.

fn max_subarray_sum(nums: &Vec<i64>, k: i64) -> i64 {
    let mut least: Vec<Option<i64>> = vec![None; k as usize];
    least[0] = Some(0);
    let mut prefix: i64 = 0;
    let mut best = i64::MIN;
    for (i, &x) in nums.iter().enumerate() {
        prefix += x;
        let r = ((i as i64 + 1) % k) as usize;
        if let Some(low) = least[r] {
            best = best.max(prefix - low);
        }
        least[r] = Some(least[r].map_or(prefix, |low| low.min(prefix)));
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

// a value from -top to top, three draws since a draw is less than 32768
fn value(seed: &mut i64, top: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    let c = next_random(seed);
    ((a * 32768 + b) * 32768 + c) % (2 * top + 1) - top
}

fn main() {
    // 2 * 10^5 values from -10^9 to 10^9, the constraints' most, drawn
    // once; then 130 rounds, the r-th setting one value anew and answering
    // with k = 1 + 7919 r % 1000
    let mut seed: i64 = 3381;
    let n: i64 = 200000;
    let mut nums: Vec<i64> = (0..n).map(|_| value(&mut seed, 1000000000)).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..130i64 {
        nums[(r * 104729 % n) as usize] = value(&mut seed, 1000000000);
        let got = max_subarray_sum(&nums, 1 + 7919 * r % 1000);
        total += got;
        check = (check * 31 + got % 1000000007 + 1000000007) % 1000000007;
    }
    println!("130 rounds over 200000 values: sum {}, checksum {}", total, check);
}
