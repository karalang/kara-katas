// LeetCode #2597: The Number of Beautiful Subsets -- the ★ arm in Rust,
// benched: the same grouping in ordered maps (BTreeMap) and the same
// workload as beautiful.kara.

use std::collections::BTreeMap;

fn beautiful_subsets(nums: &[i64], k: i64) -> i64 {
    let mut groups: BTreeMap<i64, BTreeMap<i64, i64>> = BTreeMap::new();
    for &x in nums {
        *groups.entry(x % k).or_default().entry(x).or_insert(0) += 1;
    }
    let mut product = 1;
    for group in groups.values() {
        let mut left = 1;
        let mut taken = 0;
        let mut last = -1;
        for (&value, &copies) in group {
            let ways = (1i64 << copies) - 1;
            let (new_left, new_taken) = if last >= 0 && value - last == k {
                (left + taken, left * ways)
            } else {
                (left + taken, (left + taken) * ways)
            };
            left = new_left;
            taken = new_taken;
            last = value;
        }
        product *= left + taken;
    }
    product - 1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2597;
    let mut nums: Vec<i64> = (0..18).map(|_| next_random(&mut seed) % 30 + 1).collect();
    let mut check: i64 = 0;
    for pass in 0..2000000i64 {
        let i = (next_random(&mut seed) % 18) as usize;
        nums[i] = next_random(&mut seed) % 30 + 1;
        let k = next_random(&mut seed) % 5 + 1;
        check = (check * 31 + beautiful_subsets(&nums, k) + pass) % 1000000007;
    }
    println!("2000000 passes over 18 numbers: checksum {}", check);
}
