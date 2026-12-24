// LeetCode #1999 bench -- Rust: the star arm (breadth-first
// search over the candidate values, seeded with the distinct
// nonzero digits in ascending order, children appended in
// ascending digit order within the 2147483647 cap) on 20000
// random cases from the LCG: k in 1..1000, both digits in 0..9.
// The checksum folds in got + 1, so a -1 answer contributes 0.
use std::collections::VecDeque;

fn smallest_greater_multiple_two_digits(k: i64, digit1: i64, digit2: i64) -> i64 {
    let lo = digit1.min(digit2);
    let hi = digit1.max(digit2);
    let mut digits: Vec<i64> = vec![lo];
    if hi != lo {
        digits.push(hi);
    }
    let mut queue: VecDeque<i64> = VecDeque::new();
    for &d in &digits {
        if d != 0 {
            queue.push_back(d);
        }
    }
    while let Some(v) = queue.pop_front() {
        if v > k && v % k == 0 {
            return v;
        }
        for &d in &digits {
            let next = v * 10 + d;
            if next <= 2147483647 {
                queue.push_back(next);
            }
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1999;
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let k = 1 + next_random(&mut seed) % 1000;
        let d1 = next_random(&mut seed) % 10;
        let d2 = next_random(&mut seed) % 10;
        let got = smallest_greater_multiple_two_digits(k, d1, d2);
        check = (check * 131 + got + 1) % 1000000007;
    }
    println!("20000 random cases: checksum {}", check);
}
