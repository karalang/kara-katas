// LeetCode #3002: Maximum Size of a Set After Removals -- the bench twin
// of removals.kara: each side keeps as many of its own values as fit,
// the values both hold fill the rest, and the set never passes n.
use std::collections::HashSet;

fn maximum_set_size(nums1: &[i64], nums2: &[i64]) -> i64 {
    let n = nums1.len() as i64;
    let s1: HashSet<i64> = nums1.iter().cloned().collect();
    let s2: HashSet<i64> = nums2.iter().cloned().collect();
    let common = s1.iter().filter(|x| s2.contains(x)).count() as i64;
    let only1 = (s1.len() as i64 - common).min(n / 2);
    let only2 = (s2.len() as i64 - common).min(n / 2);
    (only1 + only2 + common).min(n)
}

static mut SEED: i64 = 3002;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (50, 50i64);
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for c in 0..count {
        let top = if c % 2 == 0 { 10000 } else { 1000000000 };
        let nums1: Vec<i64> = (0..20000).map(|_| 1 + (next_random() * 32768 + next_random()) % top).collect();
        let nums2: Vec<i64> = (0..20000).map(|_| 1 + (next_random() * 32768 + next_random()) % top).collect();
        cases.push((nums1, nums2));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums1, nums2) in &cases {
            check = (check * 31 + maximum_set_size(nums1, nums2) + round) % 1000000007;
        }
    }
    println!("{} pairs of 20000 numbers, {} rounds: checksum {}", count, rounds, check);
}
