// LeetCode #1848: Minimum Distance to the Target Element -- the bench in
// Rust: the ★ arm over 2 * 10^6 calls on one list of 1000 numbers from 1
// to 100, built once, each call's target and start drawn from the checksum
// so far. Each call is handed a slice of the list, not a copy.

fn get_min_distance(nums: &[i64], target: i64, start: i64) -> i64 {
    let n = nums.len() as i64;
    let mut d = 0;
    loop {
        if start - d >= 0 && nums[(start - d) as usize] == target {
            return d;
        }
        if start + d < n && nums[(start + d) as usize] == target {
            return d;
        }
        d += 1;
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1848;
    let nums: Vec<i64> = (0..1000).map(|_| 1 + next_random(&mut seed) % 100).collect();
    let mut check: i64 = 0;
    for call in 0..2000000i64 {
        let target = nums[((check * 7 + call) % 1000) as usize];
        let start = (check + call * 13) % 1000;
        check = (check * 31 + get_min_distance(&nums, target, start)) % 1000000007;
    }
    println!("2000000 calls: checksum {}", check);
}
