// LeetCode #3355 -- the bench in Rust, the ★ arm: a difference array of
// the ranges, its running sum the reach of each place, and every place
// needing at least its value.

fn is_zero_array(nums: &Vec<i64>, queries: &Vec<Vec<i64>>) -> bool {
    let n = nums.len();
    let mut delta = vec![0i64; n + 1];
    for q in queries {
        delta[q[0] as usize] += 1;
        delta[q[1] as usize + 1] -= 1;
    }
    let mut reach = 0;
    for i in 0..n {
        reach += delta[i];
        if reach < nums[i] {
            return false;
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 10^5 random ranges over 10^5 places, the constraints' most, drawn
    // once, and each value its place's reach; then 400 rounds, each setting
    // one place to its reach plus 0 or 1 by turns and answering again
    let mut seed: i64 = 3355;
    let n: i64 = 100000;
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _ in 0..n {
        let a = next_random(&mut seed) % n;
        let b = next_random(&mut seed) % n;
        queries.push(vec![a.min(b), a.max(b)]);
    }
    let mut delta = vec![0i64; n as usize + 1];
    for q in &queries {
        delta[q[0] as usize] += 1;
        delta[q[1] as usize + 1] -= 1;
    }
    let mut exact: Vec<i64> = Vec::new();
    let mut reach = 0;
    for i in 0..n as usize {
        reach += delta[i];
        exact.push(reach);
    }
    let mut nums = exact.clone();
    let mut trues = 0;
    let mut check: i64 = 0;
    for r in 0..400i64 {
        let at = (r * 7919 % n) as usize;
        nums[at] = exact[at] + r % 2;
        let got = if is_zero_array(&nums, &queries) { 1 } else { 0 };
        nums[at] = exact[at];
        trues += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("400 rounds over 100000 ranges: {} true, checksum {}", trues, check);
}
