// LeetCode #3396 bench -- Rust: the star arm (scan from
// the right with a set of seen values; the first repeat met,
// at index i, gives i / 3 + 1 operations) on 10000 random
// arrays from the LCG: 1000..1500 values in 0..32767, so the
// first repeat from the right turns up after a few hundred
// inserts and most of each array is never scanned. The
// checksum folds in each answer. 

use std::collections::HashSet;

fn minimum_operations(nums: &[i64]) -> i64 {
    let mut seen: HashSet<i64> = HashSet::new();
    for i in (0..nums.len()).rev() {
        if seen.contains(&nums[i]) {
            return (i / 3 + 1) as i64;
        }
        seen.insert(nums[i]);
    }
    0
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3396;
    let mut check: i64 = 0;
    for _ in 0..10000 {
        let n = (1000 + next_random(&mut seed) % 501) as usize;
        let nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed)).collect();
        check = (check * 131 + minimum_operations(&nums)) % 1000000007;
    }
    println!("10000 random cases: checksum {}", check);
}
