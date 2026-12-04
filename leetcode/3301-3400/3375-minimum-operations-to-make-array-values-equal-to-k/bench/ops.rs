// LeetCode #3375 -- the bench in Rust, the ★ arm: a value below k means it
// cannot be done; otherwise every distinct value above k takes one
// operation, so the answer is how many there are, counted in a `HashSet`.
use std::collections::HashSet;

fn min_operations(nums: &Vec<i64>, k: i64) -> i64 {
    if nums.iter().any(|&x| x < k) {
        return -1;
    }
    let above: HashSet<i64> = nums.iter().cloned().filter(|&x| x > k).collect();
    above.len() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100 values from 51 to 100, the constraints' most, drawn once; then
    // 1000000 rounds, the r-th setting one value anew from 51 to 100 and
    // answering with k = 1 + r % 50, or 50 more than that half the time,
    // when most rounds answer -1
    let mut seed: i64 = 3375;
    let mut nums: Vec<i64> = (0..100).map(|_| 51 + next_random(&mut seed) % 50).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..1000000i64 {
        nums[(r % 100) as usize] = 51 + next_random(&mut seed) % 50;
        let k = 1 + r % 50 + (next_random(&mut seed) % 2) * 50;
        let got = min_operations(&nums, k);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("1000000 rounds over 100 values: sum {}, checksum {}", total, check);
}
