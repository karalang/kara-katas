// LeetCode #2956: Find Common Elements Between Two Arrays -- Rust mirror
// of common.kara (★): each array made a set, and the other's numbers
// counted by membership.
use std::collections::HashSet;

fn find_intersection_values(nums1: &[i64], nums2: &[i64]) -> [i64; 2] {
    let in1: HashSet<i64> = nums1.iter().cloned().collect();
    let in2: HashSet<i64> = nums2.iter().cloned().collect();
    [
        nums1.iter().filter(|x| in2.contains(x)).count() as i64,
        nums2.iter().filter(|x| in1.contains(x)).count() as i64,
    ]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (100000, 2i64);
    let mut seed = 2956i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let a: Vec<i64> = (0..100).map(|_| 1 + next_random(&mut seed) % 100).collect();
        let b: Vec<i64> = (0..100).map(|_| 1 + next_random(&mut seed) % 100).collect();
        cases.push((a, b));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (a, b) in &cases {
            let found = find_intersection_values(a, b);
            check = ((check * 31 + found[0]) * 31 + found[1] + round) % 1000000007;
        }
    }
    println!("{count} pairs of 100 numbers, {rounds} rounds: checksum {check}");
}
