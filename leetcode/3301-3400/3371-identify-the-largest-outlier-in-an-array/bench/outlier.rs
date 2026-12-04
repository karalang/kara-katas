// LeetCode #3371 -- the bench in Rust, the ★ arm: the values counted in a
// `HashMap`, each tried as the outlier, which works when the rest is twice
// another value; the largest that works kept.
use std::collections::HashMap;

fn get_largest_outlier(nums: &Vec<i64>) -> i64 {
    let total: i64 = nums.iter().sum();
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for &x in nums.iter() {
        *counts.entry(x).or_insert(0) += 1;
    }
    let mut best: Option<i64> = None;
    for &x in nums.iter() {
        let rest = total - x;
        if rest % 2 != 0 {
            continue;
        }
        let half = rest / 2;
        let need = if half == x { 2 } else { 1 };
        if *counts.get(&half).unwrap_or(&0) >= need && best.map_or(true, |b| x > b) {
            best = Some(x);
        }
    }
    best.unwrap()
}

// ---- the bench ---------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

// n - 2 special values in pairs v and -v, one left over when odd, their
// sum, and an outlier, all from -top to top, shuffled
fn planted(seed: &mut i64, n: usize, top: i64) -> (Vec<i64>, i64) {
    let mut values: Vec<i64> = Vec::new();
    for _ in 0..(n - 2) / 2 {
        let v = next_random(seed) % (2 * top + 1) - top;
        values.push(v);
        values.push(-v);
    }
    if (n - 2) % 2 == 1 {
        values.push(next_random(seed) % (2 * top + 1) - top);
    }
    let sum: i64 = values.iter().sum();
    values.push(sum);
    let outlier = next_random(seed) % (2 * top + 1) - top;
    values.push(outlier);
    for i in (1..n).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        values.swap(i, j);
    }
    (values, outlier)
}

fn main() {
    // 10^5 values from -1000 to 1000, the constraints' most, with an
    // outlier planted, drawn once; then 240 rounds, the r-th swapping two
    // places and answering again
    let mut seed: i64 = 3371;
    let n: usize = 100000;
    let (mut nums, _) = planted(&mut seed, n, 1000);
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..240usize {
        nums.swap(r * 7919 % n, r * 104729 % n);
        let got = get_largest_outlier(&nums);
        total += got;
        check = (check * 31 + got + 1000) % 1000000007;
    }
    println!("240 rounds over 100000 values: sum {}, checksum {}", total, check);
}
