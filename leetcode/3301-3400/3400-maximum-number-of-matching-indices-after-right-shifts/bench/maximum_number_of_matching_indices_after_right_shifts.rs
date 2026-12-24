// LeetCode #3400 bench -- Rust: the star arm (count offset
// votes: each equal pair (i, j) votes for shift
// (j - i) mod n, via a value-to-indices map) on 500 random
// array pairs from the LCG: length 2000..2500, values in
// 0..32767, so equal pairs are sparse (about n^2/32768 per
// case) and the work is building the index map. The
// checksum folds in each answer.

use std::collections::HashMap;

fn maximum_matching_indices(nums1: &[i64], nums2: &[i64]) -> i64 {
    let n = nums1.len() as i64;
    let mut pos: HashMap<i64, Vec<i64>> = HashMap::new();
    for (j, &v) in nums2.iter().enumerate() {
        pos.entry(v).or_default().push(j as i64);
    }
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for (i, &v) in nums1.iter().enumerate() {
        if let Some(list) = pos.get(&v) {
            for &j in list {
                let k = (j - i as i64 + n) % n;
                *counts.entry(k).or_insert(0) += 1;
            }
        }
    }
    counts.values().copied().max().unwrap_or(0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3400;
    let mut check: i64 = 0;
    for _ in 0..500 {
        let n = (2000 + next_random(&mut seed) % 501) as usize;
        let nums1: Vec<i64> = (0..n).map(|_| next_random(&mut seed)).collect();
        let nums2: Vec<i64> = (0..n).map(|_| next_random(&mut seed)).collect();
        check = (check * 131 + maximum_matching_indices(&nums1, &nums2)) % 1000000007;
    }
    println!("500 random cases: checksum {}", check);
}
