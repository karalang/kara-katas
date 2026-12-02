// LeetCode #2554 bench, Rust: the ★ arm (the smallest allowed integers
// taken while the sum stays within maxSum, the banned values in a
// HashSet) over 200 cases with n = 10000, 5 passes.

use std::collections::HashSet;

fn max_count(banned: &[i64], n: i64, max_sum: i64) -> i64 {
    let barred: HashSet<i64> = banned.iter().copied().collect();
    let mut sum = 0;
    let mut count = 0;
    for i in 1..=n {
        if barred.contains(&i) {
            continue;
        }
        if sum + i > max_sum {
            break;
        }
        sum += i;
        count += 1;
    }
    count
}

fn main() {
    let mut seed: i64 = 2554;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let cases: Vec<Vec<i64>> = (0..200).map(|_| (0..5000).map(|_| next_random() % 10000 + 1).collect()).collect();
    let n = cases.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..5 {
        let start = check % n;
        let max_sum = 1000000 + pass * 10000000;
        for i in 0..n {
            let a = max_count(&cases[((start + i) % n) as usize], 10000, max_sum);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    println!("5 passes over 200 cases with n = 10000: checksum {check}");
}
