// LeetCode #3134 -- the ★ arm in Rust: binary search on the median, each
// step a sliding window over a HashMap of counts.
use std::collections::HashMap;

fn at_most(nums: &[i64], k: usize) -> i64 {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    let mut count = 0i64;
    let mut start = 0usize;
    for (end, &v) in nums.iter().enumerate() {
        *counts.entry(v).or_insert(0) += 1;
        while counts.len() > k {
            let gone = nums[start];
            let left = counts[&gone] - 1;
            if left == 0 {
                counts.remove(&gone);
            } else {
                counts.insert(gone, left);
            }
            start += 1;
        }
        count += (end - start + 1) as i64;
    }
    count
}

fn median_of_uniqueness_array(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let place = (n * (n + 1) / 2 - 1) / 2;
    let (mut low, mut high) = (1i64, n);
    while low < high {
        let mid = (low + high) / 2;
        if at_most(nums, mid as usize) > place {
            high = mid;
        } else {
            low = mid + 1;
        }
    }
    low
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let tops = [10i64, 30, 100, 300, 1000, 3000, 10000, 30000, 100000, 100000];
    let n = 100000;
    let mut seed = 3134i64;
    let arrays: Vec<Vec<i64>> = tops
        .iter()
        .map(|&top| {
            (0..n)
                .map(|_| {
                    let a = next_random(&mut seed);
                    let b = next_random(&mut seed);
                    1 + (a * 32768 + b) % top
                })
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for nums in arrays.iter() {
        check = (check * 31 + median_of_uniqueness_array(nums)) % 1000000007;
    }
    println!("10 arrays of {n} values: checksum {check}");
}
