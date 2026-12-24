// LeetCode #1983 bench -- Rust: the star arm (prefix difference, first occurrence in a map) on
// 100 rounds of 50000-element biased binary pairs from the LCG:
// each step's difference is +1 twice as often as -1, so the prefix
// difference drifts and visits O(n) distinct values -- a fair-coin
// pair would keep it within O(sqrt(n)) values and the map would
// stay tiny, measuring hits on a handful of keys instead of
// first-occurrence inserts and probes over a growing map.

use std::collections::HashMap;

fn widest_pair_equal_range_sum(nums1: &[i64], nums2: &[i64]) -> i64 {
    let mut first: HashMap<i64, i64> = HashMap::new();
    first.insert(0, -1);
    let mut diff: i64 = 0;
    let mut best: i64 = 0;
    for i in 0..nums1.len() {
        diff += nums1[i] - nums2[i];
        match first.get(&diff) {
            Some(&j) => {
                if i as i64 - j > best {
                    best = i as i64 - j;
                }
            }
            None => {
                first.insert(diff, i as i64);
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn bench_case(seed: &mut i64, n: i64) -> (Vec<i64>, Vec<i64>) {
    let mut nums1: Vec<i64> = Vec::new();
    let mut nums2: Vec<i64> = Vec::new();
    for _ in 0..n {
        if next_random(seed) % 3 == 0 {
            nums1.push(0);
            nums2.push(1);
        } else {
            nums1.push(1);
            nums2.push(0);
        }
    }
    (nums1, nums2)
}

fn main() {
    let mut seed: i64 = 1983;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let (nums1, nums2) = bench_case(&mut seed, 50000);
        let got = widest_pair_equal_range_sum(&nums1, &nums2);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 rounds of 50000 biased pairs: checksum {}", check);
}
